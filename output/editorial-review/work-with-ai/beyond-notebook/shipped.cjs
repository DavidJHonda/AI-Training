const {chromium}=require('playwright'),url=require('url'),path=require('path'),assert=require('node:assert/strict'),fs=require('fs');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});try{
 const p=await b.newPage({viewport:{width:1366,height:900}});p.setDefaultTimeout(5500);
 const errors=[];p.on('pageerror',e=>{console.error(e.message);errors.push(e.message)});
 const local=n=>'http://127.0.0.1:18974/output/editorial-review/'+n;
 await p.goto(local('index.html')+'?lesson=15&revision=notebook');
 const l=q=>p.locator(q);
 assert.equal(await l('#pick').inputValue(),'15');
 assert.equal(await l('#pick option').count(),53);
 await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({15:{text:'Previous feedback',reviewCutDone:true,workReviewDone:true,beyondOriginalDone:true,beyondClosingDone:true,evaluationBridgeDone:true,evaluationStagesDone:true,evaluationNumberedDone:true,homeBaseVisualDone:true}})));
 await p.reload();
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.equal(await l('#done').isChecked(),false);
 await l('#done').check();await p.reload();
 assert.equal(await l('#done').isChecked(),true);
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[15].reviewCutDone));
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
 assert.equal(f.captions,59);
 assert.match(await l('#spoken').textContent(),/Most people assume/);
 assert.ok(await v.evaluate(x=>Array.from(x.textTracks[0].cues).some(c=>Math.abs(c.startTime-68.876)<.02&&c.text.includes('Which sounds most interesting'))));
 assert.doesNotMatch(await l('#spoken').textContent(),/complete with a visual equation|look at the later round|formula is|clearly contrast|next level/i);
 assert.match(await l('#spoken').textContent(),/And fourth, iterate with AI/);
 assert.match(await l('#spoken').textContent(),/What’s my next question/);
 const t=195.7;
 await v.evaluate((x,t)=>{x.currentTime=t;},t);
 await p.waitForFunction(()=>{let v=document.querySelector('video');return v.readyState>=2&&!v.seeking});
 if(w===375){await p.mouse.move(0,0);await v.evaluate(x=>{x.controls=false});await p.waitForTimeout(190);await p.screenshot({clip:await v.boundingBox(),path:path.join(__dirname,'play'+f.id+'.png')})}
 if(w===375)for(const t of [33.5,35,109.6,112.6,150.55,152.8,156.2,159.1,186.6,187.66,190.4,196.3]){
 await v.evaluate((x,t)=>{x.currentTime=t},t);
 await p.waitForFunction(()=>{let v=document.querySelector('video');return v.readyState>=2&&!v.seeking});
 await p.waitForTimeout(150);
 await v.screenshot({path:path.join(__dirname,'check'+Math.round(t)+'.png')});
 }
 await v.evaluate(async x=>{await x.play();x.pause()});
 const previous=await l('#updates a').nth(1).getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',previous)));
 assert.ok(previous.includes('work-with-ai/beyond-closing/published.mp4'));
 assert.ok((await v.evaluate(x=>x.currentSrc)).includes('work-with-ai/beyond-notebook/'));
 assert.equal(await l('#updates .edit-entry').count(),f.edits.length);
 assert.equal(await l('#updates .jump').count(),20);
 assert.ok((await l('#updates a').nth(2).getAttribute('href')).includes('beyond-closing/beyond-the-first-answer.mp4'));
 for (const [at,name] of [[29.3,'Four moves transition'],[34.3,'1 · Thought partner'],[108.7,'End of the example'],[111.4,'3 · Find a place to start'],[148.6,'4 · Iterate with AI'],[155.55,'Definition to early round'],[185.5,'Hear the closing in context'],[188.15,'NotebookLM ending']]){
  await l('#updates .jump').filter({hasText:new RegExp(name+"$")}).click();
  assert.ok(Math.abs(await v.evaluate(x=>x.currentTime)-at)<.1);
 }
 await l('#updates .jump').nth(4).click();
 assert.ok(Math.abs(await v.evaluate(x=>x.currentTime )-46.15)<.6);
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[15].workReviewDone));
 assert.equal(await l('#feedback [data-note*="-narration-"]').count(),0);
 }
 assert.match(await l('#sourceLabel').innerText(),/Shipped locally/);
 assert.match(await l('#updates a').first().getAttribute('href'), /beyond-the-first-answer.mp4$/); await l('#pick').selectOption('14');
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
