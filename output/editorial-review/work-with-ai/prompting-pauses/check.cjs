const {chromium}=require('playwright'),url=require('url'),path=require('path'),assert=require('node:assert/strict'),fs=require('fs');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});try{
 const p=await b.newPage({viewport:{width:1366,height:900}});p.setDefaultTimeout(5500);
 const errors=[];p.on('pageerror',e=>{console.error(e.message);errors.push(e.message)});
 const local=n=>'http://127.0.0.1:18974/output/editorial-review/'+n;
 await p.goto(local('index.html')+'?lesson=12');
 const l=q=>p.locator(q);
 assert.equal(await l('#pick').inputValue(),'12');
 assert.equal(await l('#pick option').count(),53);
 await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({12:{text:'Previous feedback',reviewCutDone:true,workReviewDone:true,promptStyleDone:true}})));
 await p.reload();
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.equal(await l('#done').isChecked(),false);
 await l('#done').check();await p.reload();
 assert.equal(await l('#done').isChecked(),true);
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[12].reviewCutDone));
 const manifest=require('./manifest.json');
 for(const [w,h] of [[1366,900],[375,812]]){
 await p.setViewportSize({width:w,height:h});
 for(const f of manifest){
 await l('#pick').selectOption(String(f.id));
 await p.waitForFunction(name=>{const v=document.querySelector('#player');return v.currentSrc.endsWith(name)&&v.readyState>=1},f.name);
 assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
 const v=l('#player');assert.ok(Math.abs(await v.evaluate(x=>x.duration)-f.seconds)<.06);
 await v.evaluate(x=>{x.muted=true;x.textTracks[0].mode='showing';x.controls=true;});
 await p.waitForFunction(n=>document.querySelector('video').textTracks[0].cues?.length===n,f.captions);
 assert.equal(await l('#spoken .line').count(),f.captions);
 assert.equal(f.captions,50);
 const t=118.56;
 await v.evaluate((x,t)=>{x.currentTime=t;},t);
 await p.waitForFunction(()=>{let v=document.querySelector('video');return v.readyState>=2&&!v.seeking});
 if(w===375){await p.mouse.move(0,0);await v.evaluate(x=>{x.controls=false});await p.waitForTimeout(190);await p.screenshot({clip:await v.boundingBox(),path:path.join(__dirname,'play'+f.id+'.png')})}
 if(w===375)for(const t of [60.75,61.95,88.89,90.13,121.11,122.29]){
 await v.evaluate((x,t)=>{x.currentTime=t},t);
 await p.waitForFunction(()=>{let v=document.querySelector('video');return v.readyState>=2&&!v.seeking});
 await p.waitForTimeout(150);
 await v.screenshot({path:path.join(__dirname,'check'+Math.round(t)+'.png')});
 }
 await v.evaluate(async x=>{await x.play();x.pause()});
 const previous=await l('#updates a').first().getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',previous)));
 assert.ok(previous.includes('work-with-ai/prompting-original/published.mp4'));
 assert.ok((await v.evaluate(x=>x.currentSrc)).includes('work-with-ai/prompting-pauses/'));
 assert.equal(await l('#updates .edit-entry').count(),f.edits.length);
 assert.equal(await l('#updates .jump').count(),19);
 assert.ok((await l('#updates a').nth(1).getAttribute('href')).includes('prompting-original/prompting-matters.mp4'));
 for (const [at,name] of [[0,'Opening'],[57.6,'Pause after move 1'],[85.96,'Pause after move 2'],[117.61,'Pause after move 3'],[36.7,'Share your situation'],[61.23,'Give it the material'],[89.38,'Describe the answer'],[121.58,'One job at a time'],[150.14,'Thesis first']]){
  await l('#updates .jump').filter({hasText:new RegExp(name+"$")}).click();
  assert.ok(Math.abs(await v.evaluate(x=>x.currentTime)-at)<.1);
 }
 await l('#updates .jump').nth(4).click();
 assert.ok(Math.abs(await v.evaluate(x=>x.currentTime)-46.6)<.6);
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[12].workReviewDone));
 assert.equal(await l('#feedback [data-note*="-narration-"]').count(),0);
 }
 assert.match(await l('#sourceLabel').innerText(),/Review copy/);
 await l('#pick').selectOption('11');
 await p.waitForFunction(()=>document.querySelector('video').currentSrc.includes('questions-original/'));
 assert.match(await l('#sourceLabel').innerText(),/Shipped locally/);
 const href=await l('#updates a').filter({hasText:'Open installed video'}).getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',href)));
 assert.match(await l('#updates').innerText(),/Queued for batch deployment/);
 console.log('Passed',w,manifest.length);
 }
 await p.goto(local('work-with-ai-visuals.html'));assert.equal(await l('section a').count(),24);
 assert.ok(await l('section img').evaluateAll(ns=>ns.every(n=>n.naturalWidth>0)));
 assert.deepEqual(errors,[]);
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
