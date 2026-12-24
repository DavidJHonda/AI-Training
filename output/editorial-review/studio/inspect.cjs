const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),url=require('url');
const file=url.pathToFileURL(path.resolve(__dirname,'../index.html')).href;
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
 try{
 const p=await b.newPage({viewport:{width:1370,height:910}});p.setDefaultTimeout(6200);
 const errors=[];p.on('pageerror',e=>{errors.push(e.message);console.log(e.message)});
 await p.goto(file);
 await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({'20':{text:'Original viewing note',done:true},'12':{text:'Personal WAI note',reviewCutDone:true},suggestions:{'plan-skills-48':{accepted:true,text:'Saved instruction for Maya'}}})));
 await p.reload();
 const l=q=>p.locator(q),pick=i=>l('#pick').selectOption(String(i));
 const end=Number(process.argv[2]);assert.equal(await l('#pick option').count(),53);
 let total=0,changes=0,rec=[];
 for(let i=1;i<=end;i++){
  await pick(i);await p.waitForFunction(()=>document.querySelector('video').readyState>=1&&document.querySelector('video').textTracks[0]?.cues?.length>0);
  if(i===20){assert.equal(await l('#personal').inputValue(),'Original viewing note');assert.equal(await l('#done').isChecked(),false)}
  if(i===12){assert.equal(await l('#personal').inputValue(),'Personal WAI note');assert.equal(await l('#done').isChecked(),true)}
  if(i===48){assert.ok((await l('#prior').textContent()).includes('Saved instruction for Maya'))}
  const result=await l('video').evaluate(v=>[v.currentSrc,v.duration,v.textTracks[0].cues.length]);
  const plain=url.fileURLToPath(await l('#readfile').evaluate(a=>a.href));
  assert.ok(fs.existsSync(plain)&&plain.endsWith(String(i).padStart(2,'0')+'.txt'),plain);
  const lines=l('#spoken button');assert.equal(await lines.count(),result[2]);total+=result[2];
  assert.equal(await l('#updates:visible').count(),1);
  const f=url.fileURLToPath(result[0]);assert.ok(fs.existsSync(f)&&f.includes('editorial-review/'));
  const vt=fs.readFileSync(f.slice(0,-4)+'.en.vtt','utf8');
  assert.equal(vt.split('-->').length-1,result[2]);
  if(i>=17){
   const r=JSON.parse(fs.readFileSync(__dirname+'/qa'+i+'.json','utf8'));
   assert.ok(Math.abs(r.seconds-result[1])<.05);
  }
  const compare=await l('#updates a').first().getAttribute('href');
  assert.ok(fs.existsSync(path.resolve(__dirname,'..',compare)),compare);
  assert.equal(await l('#updates .timing').count(),1);
  if(await l('#feedback [data-kind=recommended]').count())rec.push(i);
  await l('#updates .timing summary').click();
  for(const jump of await l('#updates .timing .listen').all()){
   const t=(await jump.innerText()).split(':').reduce((v,n)=>v*60+Number(n),0);
   assert.ok(t<result[1]);await jump.click();await p.waitForFunction(t=>Math.abs(document.querySelector('video').currentTime-Math.max(0,t-1.5))<1.1,t);
   changes++;
  }
  await l('#updates .timing summary').click();
  const buttons=l('#updates .jump,#feedback .cue');
  for(const button of await buttons.all()){
   const m=(await button.innerText()).match(/(\d+):(\d+)/);assert(m);const t=Number(m[1])*60+Number(m[2]);assert(t<result[1],i+' cue '+t);
   await button.click();await p.waitForFunction(t=>Math.abs(document.querySelector('video').currentTime-t)<1.15,t)
  }
  await l('#read summary').click();await lines.nth(Math.floor(result[2]/2)).click();
  await p.waitForFunction(()=>!document.querySelector('video').paused&&document.querySelector('#spoken [aria-current=true]'));
  await l('video').evaluate(v=>v.pause());
  if([8,35,49,52,53].includes(i)){
   await l('#follow').uncheck();
   await l('#spoken').evaluate(el=>el.scrollTop=0);
   await l('video').evaluate(v=>v.currentTime=v.textTracks[0].cues[v.textTracks[0].cues.length-3].startTime+.25);
   await p.waitForFunction(()=>Number(document.querySelector('#spoken [aria-current=true]')?.dataset.from)>document.querySelector('video').duration*.6);
   assert.equal(await l('#spoken').evaluate(el=>el.scrollTop),0);
   await l('#follow').check();assert.ok(await l('#spoken').evaluate(el=>el.scrollTop)>20);
  }
  await l('#read summary').click();
  if(i%5===0)console.log(i,result[1],total);
 }
 console.log('Edit links',changes,'Recommended',rec);assert.deepEqual(rec,[20,30,34,43,46,47,53]);
 await l('#personal').fill('A note for the new cut');await l('#done').check();
 await p.reload();await pick(end);assert(await l('#done').isChecked());assert.equal(await l('#personal').inputValue(),'A note for the new cut');
 await l('#export').click();const d=p.waitForEvent('download');await l('#download').click();
 assert(fs.readFileSync(await(await d).path(),'utf8').includes('A note for the new cut'));
 await l('#showAll').click();assert.ok((await l('#overview').innerText()).includes('Recommended changes still open'));assert.equal(await l('.sheet-links a').count(),7);
 const links=await l('.sheet-links a').evaluateAll(a=>a.map(x=>x.href));await l('#close').click();
 for(const link of links){
  let sheet=await b.newPage();await sheet.goto(link);
  assert(await sheet.evaluate(()=>Array.from(document.images).every(im=>im.naturalWidth>0)));
  let refs=await sheet.locator('a').evaluateAll(a=>a.map(x=>x.href));
  for(const r of refs)assert(fs.existsSync(url.fileURLToPath(r)),r);
  await sheet.close();
 }
 await p.setViewportSize({width:375,height:810});await l('#read summary').click();
 for(let i=1;i<=end;i++){await pick(i);assert(await p.evaluate(()=>document.body.scrollWidth<=innerWidth),i+' mobile width');}
 assert.deepEqual(errors,[]);console.log('PASS',end,total,'cues, scene links, transcripts, playback, notes, export, visual sheets and mobile width.');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
