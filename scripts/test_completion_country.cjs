const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const root = path.join(__dirname, '..');
const backend = fs.readFileSync(path.join(root, 'google-apps-script.gs'), 'utf8');
const frontend = fs.readFileSync(path.join(root, 'index.html'), 'utf8');

// Sheets stores the apostrophe escape but returns the literal text to readers.
function sheetLiteral(value) { return typeof value === 'string' ? value.replace(/^'(?=[=+\-@])/, '') : value; }
class Sheet {
  constructor(name, rows = []) { this.name = name; this.rows = rows.map(row => row.slice()); this.columns = Math.max(8, ...this.rows.map(row => row.length)); }
  appendRow(row) { this.rows.push(Array.from(row)); this.columns = Math.max(this.columns, row.length); }
  setFrozenRows() {}
  setName(name) { this.name = name; return this; }
  getLastRow() { return this.rows.length; }
  getLastColumn() { return Math.max(0, ...this.rows.map(row => row.length)); }
  getMaxColumns() { return this.columns; }
  insertColumnAfter(column) { this.rows.forEach(row => row.splice(column, 0, '')); this.columns++; }
  deleteColumns(column, count) { this.rows.forEach(row => row.splice(column - 1, count)); this.columns -= count; }
  copyTo(spreadsheet) { const copy = new Sheet(this.name + ' copy', this.rows); spreadsheet.sheets.push(copy); return copy; }
  getRange(row, column, height = 1, width = 1) {
    return {
      getValues: () => Array.from({length: height}, (_, i) => Array.from({length: width}, (_, j) => sheetLiteral(this.rows[row - 1 + i]?.[column - 1 + j] ?? ''))),
      setValues: values => values.forEach((valuesRow, i) => valuesRow.forEach((value, j) => {
        this.rows[row - 1 + i] ||= [];
        this.rows[row - 1 + i][column - 1 + j] = value;
      })),
      createTextFinder: value => ({
        matchEntireCell() { return this; },
        matchCase() { return this; },
        findNext: () => {
          const offset = this.rows.slice(row - 1, row - 1 + height).findIndex(r => sheetLiteral(r[column - 1]) === value);
          return offset < 0 ? null : {getRow: () => row + offset};
        }
      })
    };
  }
}

const oldHeaders = ['Completed At', 'Student ID', 'First Name', 'Last Name', 'City', 'State', 'Final Score', 'Completion ID', 'Course Version'];
const targetHeaders = ['Completed At', 'Student ID', 'First Name', 'Last Name', 'Country', 'Final Score', 'Completion ID', 'Course Version'];
function fixture(completionRows) {
  const enrollment = new Sheet('Enrollment', [['Timestamp', 'First Name', 'Student ID', 'Country']]);
  const completion = completionRows === null ? null : new Sheet('Course Completions', completionRows);
  const sheets = completion ? [enrollment, completion] : [enrollment];
  const emails = [];
  let locked = false;
  const spreadsheet = {
    sheets,
    getSheets() { return this.sheets; },
    getSheetByName(name) { return this.sheets.find(sheet => sheet.name === name) || null; },
    insertSheet(name) { const sheet = new Sheet(name); this.sheets.push(sheet); return sheet; }
  };
  const server = {
    console: {error() {}, log() {}},
    SpreadsheetApp: {getActiveSpreadsheet: () => spreadsheet, flush() { assert(locked); }},
    MailApp: {sendEmail: (...args) => { assert(!locked); emails.push(args); }},
    ContentService: {MimeType: {TEXT: 'text'}, createTextOutput: text => ({setMimeType: () => text})},
    LockService: {getScriptLock: () => ({waitLock() { assert(!locked); locked = true; }, releaseLock() { locked = false; }})}
  };
  vm.createContext(server);
  vm.runInContext(backend, server);
  return {
    spreadsheet, emails, status: () => server.doGet({parameter:{action:"privacy_status"}}),
    sheet: () => spreadsheet.getSheetByName('Course Completions'),
    post: data => server.doPost({postData: {contents: JSON.stringify(data)}}),
    migrate: () => server.migrateCompletionSheet()
  };
}

const base = {eventType:'course_completed',completionPayloadVersion:3,completionId:'student:v1',studentId:'student',firstName:'Alex',country:'United States',score:88,courseVersion:'v1'};

// A new installation starts directly in the compact layout.
let f = fixture(null);
assert.equal(f.post(base), 'completion-ok');
assert.deepEqual(f.sheet().rows[0], targetHeaders);
assert.deepEqual(f.sheet().rows[1].slice(1), ['student','Alex','','United States',88,'student:v1','v1']);
assert.equal(f.status(), 'privacy-ready');
assert.match(f.emails[0][2], /First name: Alex\nCountry: United States\nFinal score: 88%\nCompleted: ./);
assert.doesNotMatch(f.emails[0].join(' '), /student|Taylor/i);
const submittedAt = f.sheet().rows[1][0];
assert.equal(f.post(base), 'completion-ok');
assert.equal(f.sheet().rows.length, 2);
assert.equal(f.emails.length, 1);

// An existing but empty tab is initialized rather than rejected as malformed.
let empty = fixture([]);
assert.equal(empty.migrate(), 'Initialized the empty Course Completions sheet.');
assert.deepEqual(empty.sheet().rows[0], targetHeaders);

// Existing completions are immutable, including historical names and scores.
const beforeRetry = JSON.stringify(f.sheet().rows);
assert.equal(f.post({...base, firstName:'Changed', lastName:'Secret', country:'Canada', score:99}), 'completion-ok');
assert.equal(JSON.stringify(f.sheet().rows), beforeRetry);
assert.equal(f.emails.length, 1);

const previous = [submittedAt, 'student', 'Old', 'Surname', 'Canada', 88, 'student:v1', 'v1'];
const older = fixture([targetHeaders,previous]);
assert.equal(older.post(base), 'completion-ok');
assert.deepEqual(older.sheet().rows, [targetHeaders,previous]);
assert.equal(older.emails.length, 0);

// Old tabs sent a certificate name instead of the enrollment nickname.
const stale = fixture(null);
stale.spreadsheet.sheets[0].appendRow([new Date(), 'Nick', 'student', 'Canada']);
assert.equal(stale.post({...base, completionPayloadVersion:2, firstName:'Certificate', lastName:'Secret'}), 'completion-ok');
assert.deepEqual(stale.sheet().rows[1].slice(2,4), ['Nick','']);
assert.doesNotMatch(JSON.stringify(stale.emails), /Certificate|Secret|student/i);

// Validation occurs before a row is appended.
for (const invalid of [{...base,completionId:'low',score:79},{...base,completionId:'bad-country',country:'Atlantis'},{...base,completionId:'no-first',firstName:''}]) {
  const before = JSON.stringify(f.sheet().rows);
  assert.equal(f.post(invalid), 'error');
  assert.equal(JSON.stringify(f.sheet().rows), before);
}

// Existing City/State rows remain readable during the deploy-before-migrate window.
const historicalDate = new Date('2026-08-01T12:00:00Z');
const historical = [historicalDate,'old-student','Old','Name','Dallas','Texas',84,'old:v1','v1'];
f = fixture([oldHeaders, historical]);
assert.equal(f.post({...base,completionId:'old:v1'}), 'completion-ok');
assert.deepEqual(f.sheet().rows, [oldHeaders, historical]);
assert.equal(f.post(base), 'completion-ok');
assert.deepEqual(f.sheet().rows[0], oldHeaders.concat('Country'));
assert.deepEqual(f.sheet().rows[1].slice(0,historical.length), historical);
assert.deepEqual(f.sheet().rows[2].slice(1), ['student','Alex','','','',88,'student:v1','v1','United States']);
assert.equal(f.post(base), 'completion-ok');
assert.equal(f.sheet().rows.length,3);

// Exercise the separate historical migration only on its original layout in memory.
f = fixture([oldHeaders, historical]);
const beforeMigration = f.sheet().rows.map(row => row.slice());
const message = f.migrate();
assert(message.startsWith('Course Completions cleaned up. Historical data is preserved in Course Completions backup '));
assert.equal(f.spreadsheet.sheets.length, 3);
const backup = f.spreadsheet.sheets[2];
assert.deepEqual(backup.rows, beforeMigration);
assert(backup.name.startsWith('Course Completions backup '));
assert.deepEqual(f.sheet().rows[0], targetHeaders);
assert.deepEqual(f.sheet().rows[1], [historicalDate,'old-student','Old','Name','',84,'old:v1','v1']);
assert.equal(f.sheet().rows.length, 2);
const cleanRows = JSON.stringify(f.sheet().rows);
assert.equal(f.migrate(), 'Course Completions is already clean. No columns removed.');
assert.equal(f.spreadsheet.sheets.length, 3);
assert.equal(JSON.stringify(f.sheet().rows), cleanRows);

// A failed backup leaves the live sheet exactly as it was.
f = fixture([oldHeaders, historical]);
f.sheet().copyTo = () => { throw new Error('Backup unavailable'); };
const beforeFailure = JSON.stringify(f.sheet().rows);
assert.throws(() => f.migrate(), /Backup unavailable/);
assert.equal(JSON.stringify(f.sheet().rows), beforeFailure);

// Malformed headers fail safely before any write.
f = fixture([oldHeaders.map(header => header === 'Completion ID' ? 'Certificate ID' : header), historical]);
const beforeInvalidLayout = JSON.stringify(f.sheet().rows);
assert.equal(f.post(base), 'error');
assert.equal(JSON.stringify(f.sheet().rows), beforeInvalidLayout);
assert.throws(() => f.migrate(), /supported layout/);

// The oldest layout keeps its original columns without adding Last Name.
const veryOldHeaders = ['Completed At','Student ID','First Name','City','State','Final Score','Completion ID','Course Version'];
const veryOld = [historicalDate,'old-student','Old','Dallas','Texas',84,'old:v1','v1'];
f = fixture([veryOldHeaders,veryOld]);
assert.equal(f.post(base),'completion-ok');
assert.deepEqual(f.sheet().rows[0], veryOldHeaders.concat('Country'));
assert.deepEqual(f.sheet().rows[1].slice(0,veryOld.length), veryOld);
assert.deepEqual(f.sheet().rows[2].slice(1), ['student','Alex','','',88,'student:v1','v1','United States']);

// Never replay a stored certificate field, including a name embedded in the old key.
(async () => {
  const completionClient = frontend.slice(
    frontend.indexOf('const SIGNUP_ENDPOINT'),
    frontend.indexOf('function getOrCreateReviewId')
  );
  const storage = new Map();
  const requests = [];
  const client = {
    localStorage: {
      getItem: key => storage.has(key) ? storage.get(key) : null,
      setItem: (key, value) => storage.set(key, String(value)),
      removeItem: key => storage.delete(key)
    },
    crypto: {randomUUID: () => 'generated-id'},
    fetch: (_url, options) => new Promise(resolve => {
      requests.push({payload: JSON.parse(options.body), resolve});
    }),
    console
  };
  vm.createContext(client);
  vm.runInContext(completionClient, client);
  storage.set('llm-user-name', 'Nickname');
  storage.set('llm-student-profile', JSON.stringify({
    studentId: 'student', firstName: 'Alex', lastName: 'Taylor', country: 'Canada'
  }));
  storage.set('llm-completion-pending', JSON.stringify({
    eventType: 'course_completed', completionId: 'student:bstt-course-v1',
    reportKey: 'student:bstt-course-v1:alex taylor:v2', studentId: 'student', firstName: 'Alex',
    lastName: 'Taylor', score: 88
  }));
  client.retryPendingCompletionReport();
  assert.equal(requests.length, 1);
  client.reportCourseCompletion(88);
  const queued = JSON.parse(storage.get('llm-completion-pending'));
  assert.deepEqual(requests[0].payload, queued);
  assert.equal(queued.completionPayloadVersion, 3);
  assert.equal(queued.firstName, 'Nickname');
  assert.equal(queued.country, 'Canada');
  assert.doesNotMatch(JSON.stringify(queued), /alex|taylor|lastName|reportKey/i);
  requests[0].resolve({text: async () => 'completion-ok'});
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(storage.has('llm-completion-pending'), false);
  assert.equal(storage.get('llm-completion-reported'), queued.completionId);
  client.reportCourseCompletion(100);
  storage.set('llm-completion-reported', queued.completionId + ':alex taylor:v2');
  client.reportCourseCompletion(100);
  assert.equal(requests.length, 1);
  console.log('PASS: completion privacy, historical rows, layouts, backup migration, scores and sanitized retries');
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});

for (const value of ['=1+1', '+SUM(1,1)', '-1+1', '@SUM(1,1)']) {
  const safe = fixture(null);
  const payload = {...base, firstName:value, lastName:value, studentId:value, completionId:value, courseVersion:value};
  assert.equal(safe.post(payload), 'completion-ok');
  assert.equal(safe.sheet().rows[1][3], "");
  for (const column of [1,2,6,7]) assert.equal(safe.sheet().rows[1][column], "'" + value);
  assert.equal(safe.post(payload), 'completion-ok');
  assert.equal(safe.sheet().rows.length, 2, 'Escaped IDs still deduplicate');
  assert.equal(safe.emails.length, 1, 'Identical literal names do not trigger update emails');
  assert.equal(safe.post({...payload,firstName:'=2+2'}), 'completion-ok');
  assert.equal(safe.sheet().rows[1][2], "'" + value, 'Duplicate writes leave names unchanged');
}
console.log('PASS: completion text is formula-safe on insert, with retry deduplication');
