// Build a Google-hosted test copy. No web app deployment, email, trigger or
// migration code is included. Only a blank, explicitly named test book may run.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const fixture = require('./course-sheet-fixture.cjs');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root,'google-apps-script.gs'),'utf8');
const test = fs.readFileSync(path.join(__dirname,'course-surge-dialog.gs'),'utf8');
function section(start, end) {
  const from = source.indexOf(start), until = end ? source.indexOf(end,from) : source.length;
  assert(from >= 0 && until > from);
  return source.slice(from,until);
}
const code = [
  test,
  section('var COMPLETIONS_SHEET_NAME', 'function doGet('),
  section('function feedbackSheet_(', '// Contact messages'),
  section('function recordEnrollment_(', '// Historical migration only'),
  section('function enrollmentNickname_(', '// Historical migration only'),
  section('function recordReview_(', 'function textResponse_(')
].join('\n');
assert.doesNotMatch(code,/MailApp|ScriptApp|openById|openByUrl|UrlFetchApp|function doPost|function migrate/);

// Exercise the exact output without a Google account before writing it.
const f=fixture();
const html={setWidth(){return this;},setHeight(){return this;}};
f.server.HtmlService={createHtmlOutput:()=>html};
f.server.SpreadsheetApp.getUi=()=>({showModalDialog(){}});
f.book.getName=()=>'Course Users';
f.book.getId=()=>'test-only';
vm.runInContext(code,f.server);
assert.throws(()=>f.server.runCourseSurgeTest(),/blank/);
f.book.getName=()=>'Course Surge Test';
f.server.runCourseSurgeTest();
assert.throws(()=>f.server.runCourseSurgeTest(),/blank/);
for(let n=0;n<32;n++) f.server.syntheticSubmission(n);
assert.match(f.server.verifySyntheticRows(),/^PASS/);
assert.deepEqual(f.sent,[]);
const folder=path.join(root,'tmp');
fs.mkdirSync(folder,{recursive:true});
fs.writeFileSync(path.join(folder,'CourseSurgeTest.gs'),code);
console.log('PASS: isolated Google test script generated and checked in tmp/CourseSurgeTest.gs');
