const {chromium}=require('playwright'),url=require('url'),path=require('path'),assert=require('node:assert/strict'),fs=require('fs');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});try{
 const p=await b.newPage({viewport:{width:1366,height:900}});p.setDefaultTimeout(5500);
 const errors=[];p.on('pageerror',e=>{console.error(e.message);errors.push(e.message)});
 const local=n=>url.pathToFileURL(path.resolve(__dirname,'../..',n)).href;
 await p.goto(local('index.html')+'?lesson=8');
 const l=q=>p.locator(q);
 assert.equal(await l('#pick').inputValue(),'8');
 assert.equal(await l('#pick option').count(),53);
 await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({8:{text:'Previous feedback',reviewCutDone:true}})));
 await p.reload();
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.equal(await l('#done').isChecked(),false);
 await l('#done').check();await p.reload();
 assert.equal(await l('#done').isChecked(),true);
 assert.equal(await l('#personal').inputValue(),'Previous feedback');
 assert.ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[8].reviewCutDone));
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
 if(!await l('#read').evaluate(x=>x.open))await l('#read summary').click();
 for(const [t,words] of [[50.25,'how you use the tool.'],[52,'The same goes for AI.'],[58.2,'Give it a clear goal up front.'],[60.35,'Check the answer before you use it.'],[62.4,'answer three specific questions.'],[56.5,'and get completely different results.']]){
  await v.evaluate((x,t)=>{x.currentTime=t},t);
  await p.waitForFunction(words=>{const v=document.querySelector('video');return v.readyState>=2&&!v.seeking&&v.textTracks[0].activeCues[0]?.text.includes(words)&&document.querySelector('#spoken [aria-current=true]')?.innerText.includes(words)},words);
 }
 await l('#read summary').click();await p.evaluate(()=>window.scrollTo(0,0));
 if(w===375){await p.mouse.move(0,0);await v.evaluate(x=>{x.controls=false});await p.waitForTimeout(190);await p.screenshot({clip:await v.boundingBox(),path:path.join(__dirname,'play'+f.id+'.png')})}
 await v.evaluate(async x=>{await x.play();x.pause()});
 assert.match(await l('#sourceLabel').innerText(),/Shipped locally/);
 const installed=await l('#updates a').filter({hasText:'Open installed video'}).getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',installed)));
 const previous=await l('#updates a').filter({hasText:'Compare with the previous video'}).getAttribute('href');
 assert.ok(fs.existsSync(path.resolve(__dirname,'../..',previous)));
 assert.ok(previous.includes('work-with-ai/opener-goal/'));
 assert.ok((await v.evaluate(x=>x.currentSrc)).includes('work-with-ai/opener-connection/'));
 assert.equal(await l('#updates .edit-entry').count(),2);
 assert.equal(await l('#feedback [data-note*="-narration-"]').count(),0);
 }
 console.log('Passed',w,manifest.length);
 }
 await p.goto(local('work-with-ai-visuals.html'));assert.equal(await l('section a').count(),24);
 assert.ok(await l('section img').evaluateAll(ns=>ns.every(n=>n.naturalWidth>0)));
 assert.deepEqual(errors,[]);
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
