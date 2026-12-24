const pw=require('playwright'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),url=require('url');
const folder=path.resolve(__dirname,'../..'),file=url.pathToFileURL(path.join(folder,'index-work-check.html')).href;
(async()=>{
 const b=await pw.chromium.launch({channel:'chrome',headless:true});
 try{
 const p=await b.newPage({viewport:{width:1390,height:900}});p.setDefaultTimeout(4100);
 const errors=[];p.on('pageerror',err=>{console.log(err.message);errors.push(err.message)});
 await p.goto(file);await p.waitForSelector('#feedback .note');
 const l=s=>p.locator(s),click=s=>l(s).click(),pick=i=>l('#pick').selectOption(String(i));
 assert.equal(await l('#pick option').count(),53);
 const fit=async()=>assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
 const duration=JSON.parse(fs.readFileSync(__dirname+'/../checks/manifest.json','utf8'));
 for(let i=8;i<=16;i++){
  await pick(i);
  await p.waitForFunction(()=>document.querySelector('video').readyState>=1);
  assert.equal(await l('#done').isChecked(),false);await fit();
  const media=await l('#player').evaluate(v=>[v.currentSrc,v.duration]);
  assert.ok(media[0].includes('work-with-ai/'+duration[i-8].name));assert.ok(Math.abs(media[1]-duration[i-8].seconds)<.06);
  await l('#player').evaluate(v=>{v.textTracks[0].mode='hidden'});
  await p.waitForFunction(()=>document.querySelector('video').textTracks[0].cues?.length>0);
  assert.equal(await l('#player').evaluate(v=>v.textTracks[0].cues.length),duration[i-8].captions);
  assert.equal(await l('[data-note^="plan-work"]').count(),0);
  const cues=l('#updates button,#feedback .cue');
  console.log(i,media[1],await l('#count').innerText(),await cues.count());
  for(let j=0;j<await cues.count();j++){
   const c=cues.nth(j),s=(await c.innerText()).match(/(\d+):(\d+)/);assert.ok(s);
   const t=Number(s[1])*60+Number(s[2]);
   await c.click();
   await p.waitForFunction(t=>{const v=document.querySelector('video');return !v.seeking&&Math.abs(v.currentTime-t)<1.1},t);
  }
  if(i==8||i==12||i==16){
   await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:__dirname+'/../checks/web'+i+'.jpg'});
  }
  await l('#player').evaluate(async v=>{v.muted=true; await v.play()});
  await p.waitForFunction(()=>!document.querySelector('video').paused);
  await l('#player').evaluate(v=>v.pause());
 }
 await pick(17);assert.equal(await l('#updates:visible').count(),0);assert.equal(await l('[data-note="plan-understand-17"] .accept').getAttribute('aria-pressed'),'true');
 await pick(16);assert.equal(await l('#updates a').count(),2);
  await click('#showAll');assert.equal(await l('.sheet-links a').count(),7);assert.equal(await l('#narrationIndex button').count(),88);
 const next=p.waitForEvent('popup');await l('.sheet-links a').nth(1).click();const sheet=await next;await sheet.waitForLoadState();
 const links=await sheet.locator('a').evaluateAll(a=>a.map(x=>x.href));assert.equal(links.length,27);
 links.forEach((href,j)=>{assert.ok(href.includes('work-with-ai/'+duration[Math.floor(j/3)].name+'#t='));assert.ok(fs.existsSync(url.fileURLToPath(new URL(href))))});
 assert.ok(await sheet.evaluate(()=>Array.from(document.images).every(im=>im.naturalWidth===960)));
 await sheet.close();await click('#close');
 await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({1:{text:'My earlier note',done:true},2:{text:'My Start Smarter review',reviewCutDone:true},8:{done:true,text:'My Work note'},suggestions:{'1-narration-88':{text:'My edited audio note',accepted:true},'plan-start-smarter':{text:'Prior section edit'},'1-Try a trim':{accepted:true,text:'Specific note I wrote'},'5-Try a trim':{removed:true},'plan-work-9':{accepted:true,text:'Earlier grade note'},'plan-work-with-ai':{accepted:true,text:'My original workshop note'},'15-narration-200':{accepted:true,text:'Past narration idea'}}})));
 await p.reload();await p.waitForSelector('#feedback .note');assert.equal(await l('#personal').inputValue(),'My earlier note');assert.ok(!await l('#done').isChecked());
 await click('#prior summary');assert.ok((await l('#prior').innerText()).includes('Prior section edit'));assert.ok((await l('#prior').innerText()).includes('My edited audio note'));
 await click('#done');await l('#personal').fill('My earlier note and another one');await p.reload();
 assert.ok(await l('#done').isChecked());await pick(5);assert.equal(await l('#feedback .undo').count(),1);
 await pick(2);assert.ok(await l('#done').isChecked());assert.equal(await l('#personal').inputValue(),'My Start Smarter review');
 await pick(8);assert.ok(!await l('#done').isChecked());assert.equal(await l('#personal').inputValue(),'My Work note');
 await click('#prior summary');assert.ok((await l('#prior').innerText()).includes('My original workshop note'));
 await click('#done');await l('#personal').fill('More workshop feedback');await p.reload();await pick(8);assert.ok(await l('#done').isChecked());
 await pick(9);await click('#prior summary');assert.ok((await l('#prior').innerText()).includes('Earlier grade note'));
 await pick(15);assert.equal(await l('[data-note="15-narration-200"] .accept').getAttribute('aria-pressed'),'true');
  await click('#export');const d=p.waitForEvent('download');await click('#download');const output=fs.readFileSync(await(await d).path(),'utf8');
 for(const v of ['My earlier note and another one','Specific note I wrote','My edited audio note','Prior section edit','Review cut ✓','AI Brain Break','My Start Smarter review','Past narration idea','My original workshop note','Earlier grade note','More workshop feedback'])assert.ok(output.includes(v),v);
 assert.ok(!output.includes('Tell seven relatable stories'));
 await p.setViewportSize({width:375,height:810});
 for(let i=1;i<=17;i++){await pick(i); await fit();if(i===12)await p.screenshot({path:__dirname+'/../checks/mobile.jpg'});}
 assert.deepEqual(errors,[]);console.log('Verified captions, playback, timestamps, saved choices, export, links and layout.');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
