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
   if(!localStorage.getItem(k))localStorage.setItem(k,JSON.stringify({1:{slimFooterDone:true,text:'Saved note'},3:{numberReviewDone:true,playlistReviewDone:true,text:'Playlist note'},6:{numberReviewDone:true,launchHeadingDone:true,text:'Launch note'},7:{numberReviewDone:true,text:'Notebook note'}}));
  });
  const open=()=>page.goto(base+'index.html?lesson=1&revision=space&at=48');
  await open();
  await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-48)<.1);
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
   assert.match(await page.textContent('#sourceLabel'),/Shipped locally/);
   if(i===2){
    await page.goto(base+'index.html?lesson=2&at=67');
    await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-67)<.1);
    assert.match(await page.textContent('#updates'),/without the studio header/);
   }
   if(i===3){
    await page.goto(base+'index.html?lesson=3&at=132');
    await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-132)<.1);
    assert.equal(await page.inputValue('#personal'),'Playlist note');
    assert.equal(await page.isChecked('#done'),false);
    assert.match(await page.textContent('#updates'),/original note/);
    assert.match(await page.textContent('#updates'),/2:26\s+Reveal the note/);
   }
   if(i===6){
    await page.goto(base+'index.html?lesson=6&at=70.4');
    await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-70.4)<.1);
    assert.equal(await page.inputValue('#personal'),'Launch note');
    assert.equal(await page.isChecked('#done'),false);
    assert.match(await page.textContent('#updates'),/centered numbered heading/);
    assert.match(await page.textContent('#updates'),/1:10\s+Market research/);
   }
   if(i===7){
    await page.goto(base+'index.html?lesson=7&at=158');
    await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-158)<.1);
    assert.equal(await page.inputValue('#personal'),'Notebook note');
    assert.equal(await page.isChecked('#done'),false);
    assert.match(await page.textContent('#updates'),/2:38\s+Quiz prompt/);
    assert.match(await page.textContent('#updates'),/2:45\s+Trace it back/);
   }
   assert.equal(await page.locator('#spoken .line').count(),rec.cues);
   const v=page.locator('#player');
   await v.evaluate(el=>el.textTracks[0].mode='showing');
   await page.waitForFunction(n=>document.querySelector('video').textTracks[0].cues?.length===n,rec.cues);
   assert.ok(Math.abs(await v.evaluate(el=>el.duration)-rec.seconds)<.08);
   const jumps=page.locator('#updates > .jumps .jump');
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
   if(i===1)await page.locator('#done').check();
  }
  for(const i of [4,5]){
   await page.selectOption('#pick',String(i));
   assert.ok(!(await page.getAttribute('#player','src')).includes('/numbers/'));
  }
  await open();
  assert.ok(await page.isChecked('#done'));
  assert.equal(await page.inputValue('#personal'),'Saved note');
  assert.ok(await page.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[1].slimFooterDone));
  await page.click('#showAll');
  assert.match(await page.textContent('#overview'),/one primary numbering sequence/);
  assert.match(await page.textContent('#overview'),/Start Smarter · Review complete/);
  await page.goto(base+'start-numbers-visuals.html');
  assert.equal(await page.locator('section').count(),5);
  await page.evaluate(async()=>Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode()})));
  console.log(await page.locator('img').count(),'comparison frames opened');
  assert.deepEqual(errors,[]);
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
