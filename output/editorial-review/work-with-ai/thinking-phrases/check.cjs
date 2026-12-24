const {chromium}=require('playwright'),url=require('url'),path=require('path'),assert=require('node:assert/strict'),fs=require('fs');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});try{
 const p=await b.newPage({viewport:{width:1366,height:900}});p.setDefaultTimeout(5500);
 const errors=[];p.on('pageerror',e=>{console.error(e.message);errors.push(e.message)});
 const local=n=>'http://127.0.0.1:18974/output/editorial-review/'+n;
 await p.goto(local('index.html')+'?lesson=16&revision=phrases');
 const l=q=>p.locator(q);
 assert.equal(await l('#pick').inputValue(),'16');
 assert.equal(await l('#pick option').count(),53);
 await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({16:{text:'Previous feedback',reviewCutDone:true,thinkingResearchDone:true,workReviewDone:true,beyondOriginalDone:true,evaluationBridgeDone:true,evaluationStagesDone:true,evaluationNumberedDone:true,homeBaseVisualDone:true}})));
 await p.reload();
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.equal(await l('#done').isChecked(),false);
 await l('#done').check();await p.reload();
 assert.equal(await l('#done').isChecked(),true);
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[16].reviewCutDone));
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
 assert.equal(f.captions,46);
 assert.match(await l('#spoken').textContent(),/For many tasks/);
 assert.ok(await v.evaluate(x=>Array.from(x.textTracks[0].cues).some(c=>Math.abs(c.startTime-74.03)<.02&&c.text.includes('Research is useful'))));
 assert.doesNotMatch(await l('#spoken').textContent(),/think the way you do|task for Thinking|which model/i);
 assert.match(await l('#spoken').textContent(),/different schedules/);
 assert.match(await l('#spoken').textContent(),/Research helps you compare sources/);
 const t=137.9;
 await v.evaluate((x,t)=>{x.currentTime=t;},t);
 await p.waitForFunction(()=>{let v=document.querySelector('video');return v.readyState>=2&&!v.seeking});
 if(w===375){await p.mouse.move(0,0);await v.evaluate(x=>{x.controls=false});await p.waitForTimeout(190);await p.screenshot({clip:await v.boundingBox(),path:path.join(__dirname,'play'+f.id+'.png')})}
 if(w===375)for(const t of [57.7,59,60.5,64.5,94.1,98.2,99.9,102.2,104.4,105.3]){
 await v.evaluate((x,t)=>{x.currentTime=t},t);
 await p.waitForFunction(()=>{let v=document.querySelector('video');return v.readyState>=2&&!v.seeking});
 await p.waitForTimeout(150);
 await v.screenshot({path:path.join(__dirname,'check'+Math.round(t*10)+'.png')});
 }
 await v.evaluate(async x=>{await x.play();x.pause()});
 const previous=await l('#updates a').first().getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',previous)));
 assert.ok(previous.includes('course-assets/thinking-and-research/thinking-and-research.mp4'));
 assert.ok((await v.evaluate(x=>x.currentSrc)).includes('work-with-ai/thinking-phrases/'));
 assert.equal(await l('#updates .edit-entry').count(),f.edits.length);
 assert.equal(await l('#updates .jump').count(),17);
 assert.ok((await l('#updates a').nth(1).getAttribute('href')).includes('thinking-research/published.mp4'));
 for (const [at,name] of [[29.72,'Less Thinking'],[42.7,'More Thinking'],[65.07,'Check both editors'],[74.03,'Research'],[82.68,'Drive from Dallas'],[56.7,'Group project prompt'],[93.34,'College comparison prompt'],[122.67,'Open the sources'],[133.61,'Two takeaways']]){
  await l('#updates .jump').filter({hasText:new RegExp("  "+name+"$")}).click();
  assert.ok(Math.abs(await v.evaluate(x=>x.currentTime)-at)<.1);
 }
 await l('#updates .jump').nth(6).click();
 assert.ok(Math.abs(await v.evaluate(x=>x.currentTime )-29.72)<.6);
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[16].workReviewDone));
 assert.equal(await l('#feedback [data-note*="-narration-"]').count(),0);
 }
 assert.match(await l('#sourceLabel').innerText(),/Review copy/);
 await l('#pick').selectOption('14');
 await p.waitForFunction(()=>document.querySelector('video').currentSrc.includes('evaluation-dig-deeper/'));
 assert.match(await l('#sourceLabel').innerText(),/Shipped locally/);
 const href=await l('#updates a').filter({hasText:'Open installed video'}).getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',href)));
 assert.match(await l('#updates').innerText(),/Queued for batch deployment/);
 console.log('Passed',w,manifest.length);
 }
 await p.goto(local('work-with-ai-visuals.html'));assert.equal(await l('section a').count(),27);
 assert.ok(await l('section img').evaluateAll(ns=>ns.every(n=>n.naturalWidth>0)));
 assert.deepEqual(errors,[]);
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
