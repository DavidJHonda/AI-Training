const {chromium}=require('playwright'), assert=require('node:assert/strict'), {pathToFileURL}=require('url'),fs=require('fs'),path=require('path');
(async()=>{
const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
try{
for(const [root,width] of [[path.resolve(__dirname,'../../../..'),1366],[fs.readFileSync(path.join(__dirname,'build-path'),'utf8').trim()+'/course-dist',390]]){
 const p=await b.newPage({viewport:{width,height:870}});p.setDefaultTimeout(8000);
 const err=[];p.on('pageerror',e=>err.push(e.message));
 await p.route(/^https?:/,r=>new URL(r.request().url()).hostname==='cdnjs.cloudflare.com'?r.continue():r.abort());
 await p.addInitScript(()=>localStorage.setItem('llm-user-name','Preview'));
 await p.goto(pathToFileURL(root+'/index.html').href);
 const l=s=>p.locator(s);
 await l('select[aria-label="Choose a course section"]').selectOption('openerworkwith',{force:true});
 await l('select[aria-label^="Choose a lesson"]').selectOption('aitips',{force:true});
 const v=l('.read-along video');
 await p.waitForFunction(()=>document.querySelector('.read-along video')?.currentSrc.includes('beyond-the-first-answer.mp4?v=20261224-b8dd9c6f'));
 await l('.ra-panel summary').click();await l('.ra-line').first().waitFor();
 await v.evaluate(x=>{x.muted=true;x.textTracks[0].mode='showing'});
 await p.waitForFunction(()=>document.querySelector('.read-along video').textTracks[0].cues?.length===59);
 const words=x=>x.replace(/\s+/g,' ').trim();
 assert.equal(words((await l('.ra-line').allTextContents()).join(' ')),words(await v.evaluate(x=>Array.from(x.textTracks[0].cues,c=>c.text).join(' '))));assert.match(await l('.ra-line').first().textContent(),/Most people assume/);
 assert.match(await l('.ra-credit').innerText(),/NotebookLM/);assert.match(await l('.ra-note').first().innerText(),/lawn mower/);
 assert.match(await l('.lesson-video-heading').first().innerText(),/3:21/);
 await l('.ra-line').filter({hasText:'What’s my next question'}).click();
 await p.waitForFunction(()=>{let v=document.querySelector('.read-along video');return !v.paused && v.currentTime>194 && v.textTracks[0].activeCues?.[0]?.text.includes('What’s my next question') && document.querySelector('.ra-line[aria-current=true]')?.textContent.includes('What’s my next question')});
 assert.ok(Math.abs(await v.evaluate(x=>x.duration)-201.0)<.05);
 await v.evaluate(x=>{x.currentTime=200.0});await p.waitForFunction(()=>document.querySelector('.read-along video').ended);
 assert.equal(await v.evaluate(x=>x.textTracks[0].activeCues.length),0);
 assert.deepEqual(err,[]);console.log('Passed',width);await p.close();
}
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
