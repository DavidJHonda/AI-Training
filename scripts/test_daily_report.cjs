process.env.TZ = 'America/Chicago';
const assert = require('node:assert/strict');
const fixture = require('./course-sheet-fixture.cjs');
const {book, server, triggers, sent, props} = fixture();
const asDate = iso => new Date(iso);
const status = server.doGet({parameter:{action:'report_status'}});
assert.equal(status,'daily-report-v1');
assert.equal(book.getSheets().length,1);
for (const [day,hours] of [['2026-03-08',23],['2026-11-01',25],['2025-12-31',24]]) {
  const period=server.reportPeriod_(new Date(Date.parse(day+'T12:00Z')+86400000));
  assert.equal(period.day,day);
  assert.equal(period.end-period.start,hours*3600000);
}
const period=server.reportPeriod_(asDate('2026-03-09T13:00Z'));
const old=asDate('2026-03-08T05:59:59Z'), start=asDate('2026-03-08T06:00Z');
const end=asDate('2026-03-09T04:59:59Z'), today=asDate('2026-03-09T05:00Z');
const enrollments=book.getSheets()[0];
enrollments.appendRow(['Date','First Name','Last Name','Email','City','State','Certificate?','Country']);
for (const [date,id,country] of [[end,'a','Mexico'],[old,'a','Canada'],[start,'b','Canada'],[end,'c','France'],[today,'d','Canada']]) {
  enrollments.appendRow([date,'Private','Surname','','','','student-'+id,country]);
}
const completions=book.insertSheet('Course Completions');
completions.appendRow(['Completed At','Student ID','First Name','Last Name','City','State','Final Score','Completion ID','Course Version']);
for (const [date,id,score] of [[old,'a',80],[start,'b',90],[end,'b',81],[end,'c',100],[today,'d',88]]) {
  completions.appendRow([date,'student-'+id,'Private','Surname','','',score,'completion-'+id,'v1']);
}
const reviews=book.insertSheet('Reviews');
reviews.appendRow(['Submitted At','Updated At','Review ID','Student ID','Course Version','Usefulness Rating','Improvement']);
reviews.appendRow([old,end,'review-1','student-a','v1',3,'Secret']);
reviews.appendRow([start,end,'review-2','student-b','v1',5,'Private']);
const snapshot = () => JSON.stringify(book.getSheets().slice(0,3).map(s => s.rows));
const original=snapshot();
server.installDailyCourseReport();
server.installDailyCourseReport();
assert.equal(triggers.length,1);
assert.equal(triggers[0].getHandlerFunction(),'sendDailyCourseReport');
assert.equal(sent.length,0);
const feedback=book.getSheetByName('Lesson Feedback');
feedback.appendRow([end,'report-id','resources','Secret','Private message','hash']);
const body=server.courseReport_(book,period);
const [daily,total]=body.split('All time');
assert.match(daily,/Registrations  2\nCourse completions  2\nAverage passing score  95.0%/);
assert.match(daily,/Countries represented  2\nTop countries  Canada \(1\), France \(1\)/);
assert.match(daily,/Course reviews  1\nAverage rating  5.00 \/ 5\nLesson feedback messages  1/);
assert.match(total,/Registrations  3\nCourse completions  3\nAverage passing score  90.0%/);
assert.match(total,/Course reviews  2\nAverage rating  4.00/);
assert.match(total,/#gid=3/);
assert.doesNotMatch(body,/Private|Surname|Secret|hash|student-|review-|completion-|report-id|Mexico/);
server.reportPeriod_=()=>period;
const send=server.MailApp.sendEmail;
server.MailApp.sendEmail=()=>{throw Error('quota');};
assert.throws(()=>server.sendDailyCourseReport(),/quota/);
assert.deepEqual(props,{});
server.MailApp.sendEmail=send;
server.sendDailyCourseReport();
server.sendDailyCourseReport();
assert.equal(sent.length,1);
assert.equal(sent[0][0],'besmarterthanthetool@gmail.com');
assert.match(sent[0][1],/2026-03-08/);
assert.equal(sent[0][2],body);
assert.equal(snapshot(),original);
const blank=fixture();
assert.match(blank.server.courseReport_(blank.book,period),/Registrations  0/);
assert.equal(blank.book.getSheets().length,1);
console.log('PASS: Central time, DST, daily and cumulative metrics, duplicates, private fields, unchanged historical rows, scheduling and mail retry');
