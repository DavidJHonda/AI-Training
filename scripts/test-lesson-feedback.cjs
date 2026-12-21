const assert = require('node:assert/strict');
const {randomUUID} = require('node:crypto');
const fixture = require('./course-sheet-fixture.cjs');
const payload = () => ({
  eventType:'lesson_feedback', reportId:randomUUID(), clientId:randomUUID(),
  lessonId:'resources', lessonTitle:'Resources', message:'Broken example & a suggestion.', website:''
});
let f = fixture(), p = payload();
assert.equal(f.server.doGet({parameter:{action:'feedback_status'}}),'feedback-ready');
assert.equal(f.post(p),'feedback-ok');
const sheet = f.book.getSheetByName('Lesson Feedback');
assert.deepEqual(sheet.rows[1].slice(1,5),[p.reportId,p.lessonId,p.lessonTitle,p.message]);
assert(!JSON.stringify(sheet.rows).includes(p.clientId));
assert.equal(f.post(p),'feedback-ok');
assert.equal(f.post({...p,message:'Changed'}),'error');
for (const bad of [{message:''},{message:'x'.repeat(2501)},{website:'bot'},{lessonTitle:'bad\nheader'},{clientId:''},{lessonId:'../bad'}]) {
  assert.equal(f.post({...payload(),...bad}),'error');
}
assert.equal(sheet.rows.length,2);
const legacy = fixture();
legacy.props['lesson-feedback-sent:'+p.reportId] = JSON.stringify({hash:sheet.rows[1][5].slice('sha256-'.length)});
assert.equal(legacy.post(p),'feedback-ok');
assert.equal(legacy.post({...p,message:'Changed'}),'error');
assert.equal(legacy.book.getSheets().length,1);
const client = randomUUID();
for(let i=0;i<5;i++) assert.equal(f.post({...payload(),clientId:client}),'feedback-ok');
assert.equal(f.post({...payload(),clientId:client}),'error');
for(let i=0;i<60;i++) assert.equal(f.post(payload()),'feedback-ok');
assert.equal(f.post({...payload(),lessonTitle:'+example',message:'=1+1'}),'feedback-ok');
assert.deepEqual(sheet.rows.at(-1).slice(3,5),["'+example","'=1+1"]);
assert.equal(f.sent.length,0);
assert.deepEqual(f.props,{});
const append = sheet.appendRow;
sheet.appendRow = () => {throw Error('unavailable');};
p=payload();
assert.equal(f.post(p),'error');
sheet.appendRow = append;
assert.equal(f.post(p),'feedback-ok');
assert.equal(f.post(p),'feedback-ok');
assert.equal(sheet.rows.filter(row => row[1]===p.reportId).length,1);
sheet.rows[0][4]='Wrong column';
assert.equal(f.post(payload()),'error');
const dispatched=[];
for (const fn of ['recordEnrollment_', 'recordCompletion_', 'recordReview_']) f.server[fn]=()=>dispatched.push(fn);
assert.equal(f.post({}),'ok');
assert.equal(f.post({eventType:'course_completed'}),'completion-ok');
assert.equal(f.post({eventType:'review'}),'review-ok');
assert.equal(dispatched.length,3);
console.log('PASS: private feedback storage, no email quota, duplicate and legacy receipts, failed writes, rate limits, formula safety and routing');
