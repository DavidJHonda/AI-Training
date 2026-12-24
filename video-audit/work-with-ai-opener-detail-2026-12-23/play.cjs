const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('path'),url=require('url');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
 try{await Promise.all([['.',1366],['course-dist',390]].map(async ([dir,width])=>{
 const p=await b.newPage({viewport:{width,height:900},hasTouch:width===390});
 p.setDefaultTimeout(11000);
 const errors=[];p.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
 await p.route(/^https?:/,r=>new URL(r.request().url()).hostname==='cdnjs.cloudflare.com'?r.continue():r.abort());
 await p.addInitScript(()=>{localStorage.setItem('llm-user-name','Preview');localStorage.setItem('llm-explorer-progress',JSON.stringify({activeSection:'openerworkwith',visited:['openerworkwith'],completed:[]}))});
 await p.goto(url.pathToFileURL(path.resolve(dir,'index.html')).href);
 const l=q=>p.locator(q);
 await l('select[aria-label="Choose a course section"]').selectOption('openerworkwith',{force:true});
 await p.waitForFunction(()=>document.querySelector('.read-along source')?.getAttribute('src')===LESSON_VIDEOS.openerworkwith.src);
 await l('.ra-panel summary').click();
 const v=l('.read-along video');
 await v.evaluate(x=>{x.muted=true;x.textTracks[0].mode='showing'});
 await p.waitForFunction(()=>document.querySelector('.read-along video').textTracks[0].cues?.length===25&&document.querySelectorAll('.ra-line').length>0);
 const clean=s=>s.replace(/\s+/g,' ').trim();
 const words=await v.evaluate(x=>Array.from(x.textTracks[0].cues,c=>c.text).join(' '));
 assert.equal(clean((await l('.ra-line span').allTextContents()).join(' ')),clean(words));
 const info=await p.evaluate(()=>LESSON_VIDEOS.openerworkwith);
 assert.equal(info.duration,'1:27');assert.ok(info.src.endsWith('work-with-ai-opener.mp4?v=20261223work1'));
 assert.match(await l('.ra-credit').innerText(),/OpenAI Codex/);
 assert.match(await l('.ra-panel').innerText(),/Quiz me on mitosis/);
 await l('.ra-line').filter({hasText:'Two people can use the same AI system'}).click();
 await p.waitForFunction(()=>{const v=document.querySelector('.read-along video');return !v.paused&&v.currentTime>53.5&&v.currentTime<57.1&&v.textTracks[0].activeCues?.[0]?.text.includes('completely different results')&&document.querySelector('.ra-line[aria-current=true]')?.innerText.includes('completely different results')});
 assert(Math.abs(await v.evaluate(x=>x.duration)-86.667)<.05);
 await v.evaluate(x=>x.currentTime=81.25);
 await p.waitForFunction(()=>document.querySelector('.read-along video').textTracks[0].activeCues?.[0]?.text.includes('multiplies it'));
 await p.waitForFunction(()=>document.querySelector('.read-along video').ended);
 assert.equal(await v.evaluate(x=>x.textTracks[0].activeCues.length),0);
 await v.screenshot({path:path.join(__dirname,'end-'+width+'.png')});
 assert.deepEqual(errors,[]);console.log('PASS',dir,width,info.duration,info.src,'25 cues, credit, transcript seek, native captions, close');
 }))}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
