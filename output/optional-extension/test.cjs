const {chromium}=require('playwright'),url=require('url'),path=require('path'),assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
 try{
 for(const [w,h,label] of [[1320,915,'desktop'],[390,844,'mobile']]){
 const p=await browser.newPage({viewport:{width:w,height:h},deviceScaleFactor:1.25});
 p.setDefaultTimeout(6000);
 const errors=[];p.on('pageerror',e=>{console.log('ERROR',e.message);errors.push(e.message)});
 p.on('requestfailed',r=>r.failure()?.errorText!=='net::ERR_ABORTED'&&console.log('failed',r.url().slice(0,100),r.failure()?.errorText));
 await p.route('https://**',r=>['cdnjs.cloudflare.com','fonts.googleapis.com','fonts.gstatic.com'].includes(new URL(r.request().url()).hostname)?r.continue():r.abort());
 await p.goto(url.pathToFileURL(path.join(__dirname,'index.html')).href);
 const l=q=>p.locator(q), shot=name=>p.screenshot({path:path.join(__dirname,label+name+'.png')});
 await p.evaluate(async()=>{await document.fonts.ready;await new Promise(res=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(res))))});
 await p.waitForFunction(()=>document.querySelector('.more-toggle')?.getBoundingClientRect().bottom<innerHeight);
 await p.waitForTimeout(400);await shot('');
 const checkCompletion=async()=>{
   await p.waitForFunction(()=>document.querySelector('.lesson-header')?.innerText.toLowerCase().includes('understand ai'));
   const completed=await p.evaluate(()=>JSON.parse(previewMemory.getItem('llm-explorer-progress')).completed);
   assert.equal(completed.length,8);assert.ok(completed.includes('aitips')&&!completed.includes('choosemodel'));
   console.log(label,'8 of 8 completed');
 };
 assert.equal(await l('#more-help video').count(),0);
 await l('.lesson-navigation button').last().click();
 await checkCompletion();
 await p.reload();
 await p.waitForFunction(()=>document.querySelector('.more-toggle')?.getBoundingClientRect().bottom<innerHeight);
 await l('.more-toggle').click();
 const video=l('#more-help video');
 await p.waitForFunction(()=>document.querySelector('#more-help video')?.readyState>=1);
 assert.equal(Math.round(await video.evaluate(v=>v.duration)),167);
 await video.evaluate(v=>{v.currentTime=18});
 await p.waitForFunction(()=>document.querySelector('#more-help video').readyState>=2);
 await p.mouse.move(1,1);await shot('-open');
 await l('#more-help .ra-panel summary').click();
 await l('#more-help .ra-line').first().waitFor();
 console.log('transcript lines',await l('#more-help .ra-line').count());
 const words=require('fs').readFileSync(path.resolve(__dirname,'../editorial-review/work-with-ai/when-you-need-more.en.vtt'),'utf8').trim().split(/\r?\n\r?\n/).slice(1).map(b=>b.split(/\r?\n/).slice(1).join(' '));
 assert.equal((await l('#more-help .ra-line span').allTextContents()).join(' '),words.join(' '));
 await l('#more-help .ra-line').nth(7).click();
 await p.waitForFunction(()=>!document.querySelector('#more-help video').paused);
 await video.evaluate(v=>v.pause());
 await l('.more-practice summary').click();
 assert.equal(await l('.more-practice [id^=when-you-need-more-situation-]').count(),6);
 assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
 await l('.more-close').click();
 assert.equal(await l('#more-help video').count(),0);
 const next=l('.lesson-navigation button').last();console.log('Next',await next.innerText());
 await next.click();
 await p.waitForFunction(()=>document.querySelector('.lesson-header')?.innerText.toLowerCase().includes('understand ai'));
 await checkCompletion();
 console.log('Next OK',await l('.lesson-header').first().innerText().then(x=>x.slice(0,80)));
 await l('.lesson-navigation button').first().click();
 await l('#more-help').waitFor({state:'attached'});
 assert.equal(await l('.more-toggle').getAttribute('aria-expanded'),'false');
 assert.deepEqual(errors,[]);
 await p.close();
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
