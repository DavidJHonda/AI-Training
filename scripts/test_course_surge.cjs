// Only ever open a new synthetic workbook in an isolated directory. No network.
// npm install --prefix tmp/course-surge --ignore-scripts xlsx@0.18.5
// NODE_PATH=./tmp/course-surge/node_modules node scripts/test_course_surge.cjs
const {Worker,isMainThread,workerData} = require('node:worker_threads');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const XLSX = require('xlsx');
const fixture = require('./course-sheet-fixture.cjs');

const concurrency = 8, students = 48, copies = 2;
function load(file) {
  const data = XLSX.readFile(file,{cellDates:true});
  return data.SheetNames.map(name => ({name,rows:XLSX.utils.sheet_to_json(data.Sheets[name],{header:1,defval:''})}));
}
function save(file, sheets) {
  const data = XLSX.utils.book_new();
  for (const {name,rows} of sheets) XLSX.utils.book_append_sheet(data,XLSX.utils.aoa_to_sheet(rows),name);
  XLSX.writeFile(data,file);
}
function request(kind,i) {
  const studentId='synthetic-student-'+i, basic={studentId,firstName:'Sample',country:'Canada'};
  switch (kind) {
    case 0: return [{...basic,eventType:'enrollment',registrationVersion:2},'ok'];
    case 1: return [{...basic,eventType:'course_completed',completionId:studentId+'-v1',
      completionPayloadVersion:3,score:88,courseVersion:'v1'},'completion-ok'];
    case 2: return [{eventType:'lesson_feedback',reportId:'synthetic-report-'+i,clientId:'synthetic-client-'+i,
      lessonId:'resources',lessonTitle:'Resources',message:'Synthetic feedback '+i},'feedback-ok'];
    case 3: return [{...basic,eventType:'review',reviewId:studentId+'-review',courseVersion:'v1',usefulnessRating:4},'review-ok'];
  }
}
if (isMainThread) {
  const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(),'course-surge-')),'isolated.xlsx');
  save(file,[{name:'Registrations',rows:[['Timestamp','First Name','Student ID','Country']]}]);
  const buffer = new SharedArrayBuffer(3*Int32Array.BYTES_PER_ELEMENT);
  const state = new Int32Array(buffer);
  const workers = Array.from({length:concurrency},(_,i)=>new Promise((resolve,reject)=>{
    const worker = new Worker(__filename,{workerData:{file,buffer,i}});
    worker.once('error',reject);
    worker.once('exit',code=>code ? reject(Error('Worker failed')) : resolve());
  }));
  Promise.all(workers).then(()=>{
    assert(state[2]>0,'workers never contended for the lock');
    const sheets = load(file);
    assert.equal(sheets.length,4);
    for (const [name,column] of [['Registrations',2],['Course Completions',6],['Lesson Feedback',1],['Reviews',2]]) {
      const rows = sheets.find(s=>s.name===name).rows.slice(1);
      assert.equal(rows.length,students);
      const ids = new Set(rows.map(row=>row[column]));
      assert.equal(ids.size,students);
      for (let n=0;n<students;n++) {
        const id='synthetic-student-'+n;
        assert(ids.has({'Registrations':id,'Reviews':id+'-review','Course Completions':id+'-v1',
          'Lesson Feedback':'synthetic-report-'+n}[name]));
      }
    }
    console.log('PASS:',concurrency,'workers,',copies*students*4,'requests,',students,
      'unique rows per tab, no mail,',state[2],'lock waits. Local test workbook:',file);
  }).catch(error=>{console.error(error);process.exitCode=1;});
} else {
  const {file,buffer,i} = workerData;
  const state = new Int32Array(buffer);
  const f = fixture();
  const lock = {
    waitLock(timeout) {
      const deadline=Date.now()+timeout;
      while (Atomics.compareExchange(state,0,0,1)!==0) {
        Atomics.add(state,2,1);
        assert(Date.now()<deadline,'timed out');
        Atomics.wait(state,0,1,deadline-Date.now());
      }
      f.book.getSheets().length=0;
      for (const {name,rows} of load(file)) f.book.insertSheet(name).rows=rows;
    },
    releaseLock() { Atomics.store(state,0,0); Atomics.notify(state,0,1); }
  };
  f.server.LockService.getScriptLock=()=>lock;
  f.server.SpreadsheetApp.flush=()=>save(file,f.book.getSheets());
  f.server.console.error=console.error;
  if (Atomics.add(state,1,1)+1===concurrency) Atomics.notify(state,1);
  while (Atomics.load(state,1)<concurrency) {
    const started=Atomics.load(state,1);
    if (started<concurrency) assert.notEqual(Atomics.wait(state,1,started,15000),'timed-out');
  }
  for(let n=Math.floor(i/copies);n<students;n+=concurrency/copies) for(let j=0;j<4;j++) {
    const [payload,expected]=request((j+i)%4,n);
    assert.equal(f.post(payload),expected);
  }
  assert.equal(f.sent.length,0);
}
