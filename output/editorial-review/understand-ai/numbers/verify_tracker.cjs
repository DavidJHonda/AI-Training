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
   if(!localStorage.getItem(k))localStorage.setItem(k,JSON.stringify({19:{learningLoopDone:true,numberReviewDone:true,slimFooterDone:true,text:'Saved note'},20:{tokensOverviewDone:true,text:'Tokens note'},22:{contextNarrationDone:true,contextStoryDone:true,numberReviewDone:true,text:'Cat example'},25:{answersStepsDone:true,text:'Answers note'},26:{varyHoldsDone:true,text:'Preserved feedback'}}));
  });
  const open=()=>page.goto(base+'index.html?lesson=19&at=24');
  await open();
  await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-24)<.1);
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
   const installed=proofs.some(p=>p.id===i);
   assert.match(await page.textContent('#sourceLabel'),installed?/Shipped locally/:i===26?/Numbering review/:i===22?/Story review/:i===19?/New animation/:/Numbering review/);
   assert.match(await page.textContent('#updates'),installed?/Queued for batch deployment/:i===26?/Sampling and Temperature/:i===22?/From the cat example/:i===19?/Pacing and the final example/:/Numbered teaching points/);
   assert.match(await page.textContent('#updates'),/Earlier scene shortcuts/);
   assert.ok((await page.getAttribute('#direct','href')).includes('/understand-ai/numbers/'));
   assert.equal(await page.locator('#spoken .line').count(),rec.cues);
   const v=page.locator('#player');
   await v.evaluate(el=>el.textTracks[0].mode='showing');
   await page.waitForFunction(n=>document.querySelector('video').textTracks[0].cues?.length===n,rec.cues);
   assert.ok(Math.abs(await v.evaluate(el=>el.duration)-rec.seconds)<.08);
   const jumps=page.locator('#updates > .jumps .jump');
   if(i===19){
    assert.equal(await jumps.count(),16);
    assert.match(await page.textContent('#duration'),/2:58/);
    assert.match(await page.textContent('#spoken'),/front of the rim/);
    assert.doesNotMatch(await page.textContent('#spoken'),/before training starts|Across all three phases/);
    assert.doesNotMatch(await page.textContent('#updates'),/Set up the system/);
   }
   if(i===20){
    assert.match(await page.textContent('#duration'),/2:50/);
    assert.doesNotMatch(await page.textContent('#spoken'),/Tokenization turns text/);
    assert.match(await page.textContent('#updates'),/When You Hit Send/);
    assert.equal(await page.locator('#spoken .line').filter({hasText:'When the AI replies'}).getAttribute('data-from'),'149.527');
    assert.equal(await page.inputValue('#personal'),'Tokens note');
    assert.match(await page.textContent('#updates'),/When AI Responds/);
    assert.equal(await jumps.count(),9);
   }
   if(i===22){
    assert.equal(await page.inputValue('#personal'),'Cat example');
    assert.match(await page.textContent('#duration'),/3:27/);
    assert.match(await page.textContent('#updates'),/A running summary/);
    assert.equal(Math.round(1000 * await page.locator('#spoken .line').filter({hasText:'In 2017'}).getAttribute('data-from')),84940);
    assert.equal(await jumps.count(),23);
    assert.match(await page.textContent('#updates'),/only “dog bites man”/);
    assert.match(await page.textContent('#spoken'),/Let’s return to our examples/);
    assert.doesNotMatch(await page.textContent('#spoken'),/Context solves two problems|Let’s apply this/);
   }
   if(i===26){
    assert.match(await page.textContent('#duration'),/3:04/);
    assert.equal(await jumps.count(),12);
    assert.equal(await page.inputValue('#personal'),'Preserved feedback');
    for (const label of ['1 · Sampling','Two different jobs','2 · Temperature']) assert.ok((await jumps.allTextContents()).some(s=>s.includes(label)));
    const starts=await page.locator('#spoken .line').evaluateAll(lines=>lines.map(l=>Math.round(Number(l.dataset.from)*1000)));
    assert.equal(starts[4],18660);
    assert.equal(starts[8],36482);
   }
   if(i===25)assert.equal(await page.inputValue('#personal'),'Answers note');
   assert.ok(await jumps.count()>=4);
   assert.ok(await v.evaluate(el=>el.classList.contains('caption-room')));
   const checkTime={17:65,19:157.64,20:155,22:193.4,25:24,26:128}[i];
   await page.setViewportSize({width:390,height:900});
   await v.evaluate((el,t)=>{el.currentTime=t},checkTime);
   await page.waitForFunction(()=>{const v=document.querySelector('video');return !v.seeking&&v.readyState>=2&&v.textTracks[0].activeCues?.length});
   await v.screenshot({path:'tmp/understand-numbers/phone-'+i+'.jpg'});
   await page.setViewportSize({width:1380,height:900});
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
   if(i===19)await page.locator('#done').check();
  }
  for(const i of [18,21,23,24]){
   await page.selectOption('#pick',String(i));
   assert.ok(!(await page.getAttribute('#player','src')).includes('/numbers/'));
  }
  await open();
  assert.ok(await page.isChecked('#done'));
  assert.equal(await page.inputValue('#personal'),'Saved note');
  assert.ok(await page.evaluate(()=>JSON.parse(localStorage.getItem('bsttt.localReview.24ca5019'))[19].slimFooterDone));
  await page.click('#showAll');
  assert.match(await page.textContent('#overview'),/one primary numbering sequence/);
  assert.doesNotMatch(await page.textContent('#overview'),/awaits fresh narration/);
  assert.match(await page.textContent('#overview'),/Understand AI · Six shipped locally/);
  await page.goto(base+'index.html?lesson=17&at=55');
  await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-55)<.1);
  assert.match(await page.getAttribute('#player','src'),/numbers\/understand-ai-opener/);
  await page.goto(base+'understand-numbers-visuals.html');
  assert.equal(await page.locator('section').count(),6);
  await page.evaluate(async()=>Promise.all([...document.images].map(im=>{im.loading='eager';return im.decode()})));
  console.log(await page.locator('img').count(),'comparison frames opened');
  assert.deepEqual(errors,[]);
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
