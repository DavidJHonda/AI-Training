// Run in a fresh browser profile. No personal notes or real review marks are changed.
const assert=require('node:assert/strict');
const pw=require('playwright');
const base='http://127.0.0.1:18974/output/editorial-review/';
const proofs=require('./manifest.json');
(async()=>{
 const browser=await pw.chromium.launch({channel:'chrome',headless:true});
 try {
  const errors=[];
  const page=await browser.newPage({viewport:{width:1380,height:900}});
  page.on('pageerror',err=>errors.push(err.message));
  page.setDefaultTimeout(10000);
  await page.addInitScript(()=>{
   const k='bsttt.localReview.24ca5019';
   if(!localStorage.getItem(k))localStorage.setItem(k,JSON.stringify({8:{slimFooterDone:true,numberReviewDone:true,openerCardsDone:true,text:'Saved note'},12:{numberReviewDone:true,text:'Prompt note'}}));
  });
  const open=()=>page.goto(base+'index.html?lesson=8&revision=space&at=6');
  await open();
  await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-6)<.1);
  assert.equal(await page.inputValue('#personal'),'Saved note');
  assert.equal(await page.locator('#pick option').count(),53);
  for(const rec of proofs){
   const i=rec.id;
   await page.selectOption('#pick',String(i));
   await page.waitForFunction(hash=>{
    const v=document.querySelector('video');
    return v.currentSrc.includes('/numbers/')&&v.currentSrc.endsWith(hash)&&v.readyState>=2;
   },rec.sha256.slice(0,12));
   assert.equal(await page.isChecked('#done'),false);
   const installed=[8,9,10,11,12,13,14,15].includes(i);
   assert.match(await page.textContent('#sourceLabel'),installed?/Shipped locally/:/Numbering review/);
   assert.match(await page.textContent('#updates'),installed?/Queued for batch deployment/:/Numbered teaching points/);
   assert.match(await page.textContent('#updates'),/Earlier scene shortcuts/);
   assert.ok((await page.getAttribute('#direct','href')).includes('/work-with-ai/numbers/'));
   assert.equal(await page.locator('#spoken .line').count(),rec.cues);
   const v=page.locator('#player');
   await v.evaluate(el=>el.textTracks[0].mode='showing');
   await page.waitForFunction(n=>document.querySelector('video').textTracks[0].cues?.length===n,rec.cues);
   assert.ok(Math.abs(await v.evaluate(el=>el.duration)-rec.seconds)<.08);
   const jumps=page.locator('#updates > .jumps .jump');
   if(i===12){
    assert.equal(await page.inputValue('#personal'),'Prompt note');
    assert.match(await page.textContent('#updates'),/2:19[ ]+Cold War prompt/);
   }
   for(let j=0;j<await jumps.count();j++){
    const b=jumps.nth(j);
    const [m,s]=(await b.textContent()).split(' ')[0].split(':').map(Number);
    await b.evaluate(btn=>btn.click());
    await page.waitForFunction(t=>{
      const el=document.querySelector('video');
      return el.readyState>=2&&!el.seeking&&Math.floor(el.currentTime)===t;
    },m*60+s);
   }
   await v.evaluate(el=>{el.muted=true;return el.play()});
   await page.waitForFunction(()=>!document.querySelector('video').paused);
   await v.evaluate(el=>el.pause());
   assert.ok((await page.getAttribute('#updates a','href')).endsWith('#lesson-'+i));
   for(const width of [390,1380]){
    await page.setViewportSize({width,height:900});
    assert.ok(await page.evaluate(()=>document.body.scrollWidth<=window.innerWidth));
   }
   console.log(i,rec.cues,'cues,',await jumps.count(),'jumps, playback and layout OK');
   if(i===8)await page.locator('#done').check();
  }
  for(const i of [16]){
   await page.selectOption('#pick',String(i));
   assert.ok(!(await page.getAttribute('#player','src')).includes('/numbers/'));
  }
  await open();
  assert.ok(await page.isChecked('#done'));
  assert.equal(await page.inputValue('#personal'),'Saved note');
  assert.ok(await page.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[8].slimFooterDone));
  assert.match(await page.textContent('#updates'),/original question cards/);
  assert.ok(await page.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[8].numberReviewDone));
  assert.match(await page.textContent('#updates'),/C and A\+/);
  assert.ok(await page.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[8].openerCardsDone));
  await page.click('#showAll');
  assert.match(await page.textContent('#overview'),/one primary numbering sequence/);
  assert.match(await page.textContent('#overview'),/Work With AI · Review complete/);
  await page.goto(base+'work-numbers-visuals.html');
  assert.equal(await page.locator('section').count(),8);
  await page.evaluate(async()=>Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode()})));
  console.log(await page.locator('img').count(),'comparison frames opened');
  assert.deepEqual(errors,[]);
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
