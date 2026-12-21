// Isolated Apps Script services shared by report, feedback and contention tests.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const source = fs.readFileSync(path.join(__dirname, '..', 'google-apps-script.gs'), 'utf8');

function fixture() {
  const sheets = [], cache = {}, props = {}, sent = [], triggers = [];
  const book = {
    getSheets: () => sheets,
    getSheetByName: name => sheets.find(s => s.name === name),
    getUrl: () => 'https://example.test/test-sheet/edit',
    insertSheet(name, index = sheets.length) {
      assert.equal(index, sheets.length);
      const sheet = {
        name, rows: [], getSheetId: () => index,
        getLastRow() { return this.rows.length; },
        getLastColumn() { return Math.max(0, ...this.rows.map(row => row.length)); },
        setFrozenRows() {}, setColumnWidth() {},
        appendRow(row) { this.rows.push(Array.from(row)); },
        getRange(r,c,h=1,w=1) {
          const getValues = () => Array.from({length:h}, (_, i) =>
            Array.from({length:w}, (_, j) => this.rows[r-1+i]?.[c-1+j] ?? ''));
          return {
            setValues: values => values.forEach((row,j) => this.rows[r-1+j].splice(c-1,row.length,...row)),
            getValues, getValue: () => getValues()[0][0], setWrap() {},
            createTextFinder(value) {
              return {
                matchEntireCell(on) { assert(on); return this; },
                matchCase(on) { assert(on); return this; },
                findNext() {
                  const i = getValues().findIndex(([s]) => String(s).replace(/^'(?=[=+@-])/, '') === value);
                  return i < 0 ? null : {getRow: () => r + i};
                }
              };
            }
          };
        }
      };
      sheets.push(sheet);
      return sheet;
    }
  };
  book.insertSheet('Registrations');
  const lock = () => {
    let held = false;
    return {waitLock() { assert(!held); held=true; }, releaseLock() { assert(held); held=false; }};
  };
  const scriptLock = lock(), userLock = lock();
  const server = {
    Date, console: {log() {},error() {}},
    SpreadsheetApp: {getActiveSpreadsheet: () => book, flush() {}},
    LockService: {getScriptLock: () => scriptLock, getUserLock: () => userLock},
    ContentService: {MimeType:{TEXT:'text'}, createTextOutput: s => ({setMimeType: () => s})},
    PropertiesService: {getScriptProperties: () => ({
      getProperty:k => props[k], setProperty:(k,v) => { props[k] = v; }
    })},
    CacheService: {getScriptCache: () => ({get:k => cache[k],put:(k,v) => {cache[k]=v;}})},
    MailApp: {sendEmail: (...args) => sent.push(args)},
    Utilities: {
      DigestAlgorithm: {SHA_256:'sha256'},
      computeDigest: (_,s) => crypto.createHash('sha256').update(s).digest(),
      base64EncodeWebSafe: bytes => Buffer.from(bytes).toString('base64url'),
      formatDate: (date, timeZone) => new Intl.DateTimeFormat('sv-SE',{timeZone}).format(date),
      parseDate(day, zone) {
        assert.equal(zone, 'America/Chicago');
        // Tests run in Central time for parsing local date boundaries.
        return new Date(day+'T00:00:00');
      }
    },
    ScriptApp: {
      EventType: {CLOCK:'CLOCK'}, getProjectTriggers: () => triggers,
      newTrigger(handler) {
        return {
          getHandlerFunction: () => handler, getEventType: () => 'CLOCK',
          timeBased() {return this;}, atHour(h) {assert.equal(h,8);return this;},
          nearMinute(m) {assert.equal(m,0);return this;}, everyDays(d) {assert.equal(d,1);return this;},
          inTimezone(z) {assert.equal(z,'America/Chicago');return this;}, create() {triggers.push(this);}
        };
      }
    }
  };
  vm.runInNewContext(source,server);
  const post = data => server.doPost({postData:{contents:JSON.stringify(data)}});
  return {book, server, props, sent, triggers, post};
}
module.exports = fixture;
