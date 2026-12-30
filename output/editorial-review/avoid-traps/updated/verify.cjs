// Isolated profiles. The user's local review choices are never opened.
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('path'),fs=require('fs');
const base='http://127.0.0.1:18974/output/editorial-review/';
const scratch=path.resolve(__dirname,'../../../../tmp/avoid-update');
const raw=fs.readFileSync(path.resolve(__dirname,'../../index.html'),'utf8').split('cuts}=')[1].split('\n')[0];
const records=JSON.parse(raw.slice(0,-1)).films.filter(d=>d.trapsReview);
assert.equal(records.length,7);
const spoken=i=>records.find(d=>d.i===i).vtt.replace(/\s+/g,' ');
assert.match(spoken(27),/When AI makes a mistake,/);
assert.doesNotMatch(spoken(27),/language model|hallucinat/i);
assert.match(spoken(27),/swimming in water/);
assert.match(spoken(27),/Your goal is to spot them before you get pulled in/);
assert.match(spoken(28),/Why does AI hallucinate[?].*three reasons.*18% can fit.*no evidence.*verify the fact.*Click the link.*don’t use it as a fact/i);
assert.doesNotMatch(spoken(28),/check the math|this infographic/i);
assert.match(spoken(29),/only one[.].*websites written by science teachers.*narrow slice.*That is training bias.*two ways.*shows up too often.*gets left out entirely.*first clue.*ten highly successful entrepreneurs.*all ten in tech.*only one industry.*three moves.*exceptions.*outside tech.*remove the famous.*Bias in the data can shape the answer/i);
assert.doesNotMatch(spoken(29),/more evidence to know why/i);
assert.match(spoken(30),/Here are four tips for working with long documents.*Tip 1. Name the section.*Tip 2. Ask one thing.*Tip 3. Share what matters.*Tip 4. Ask for the quote.*The document trap goes beyond basketball[.].*Uploaded doesn.t mean fully read.*Check the original before you rely on the answer/i);
assert.doesNotMatch(spoken(30),/Step [1-4]|four moves|ask for the rule and any exceptions/i);
assert.match(spoken(31),/How much should you trust AI.*Michigan or Indiana.*Which one would you trust.*Trust trap is giving.*why .*trust AI.*two reasons.*First, AI sounds.*Second, your brain/i);
assert.doesNotMatch(spoken(31),/trust it when|this graphic|on the left side/i);
const flow32=spoken(32).replace(/\d+:\d+:\d+\.\d+ --> \d+:\d+:\d+\.\d+ /g,'');
assert.match(flow32,/concrete example.*American Dream.*Great start.*strong foundation.*useful feedback.*sycophancy.*performance art.*Why does AI lean so heavily toward flattery[?] Human reviewers read and compare different AI-generated answers.*earned human approval[.] Here are three concrete ways to fight the Flattery Trap.*Move one.*Move two.*Move three.*quote evidence.*asking it to approve of you/i);
assert.doesNotMatch(flow32,/at the top|on the (left|right)|one possible thesis|first, reviewers|after you.ve worked hard|human nature|critical questions|this graphic|default programming|blindly applaud|clearer job|objective standard/i);
assert.doesNotMatch(spoken(33),/on the (left|right)/i);
assert.match(spoken(33),/So when can AI help, and when do you need a person[?]/);
assert.match(spoken(33),/Let’s look at three different situations[.]/);
assert.match(spoken(33),/discusses suicide.*black box[.].*If someone may be in danger, get help now[.].*First, leave the chat.*988.*911.*Second, do it now.*Third, tell anyway.*Safety always outranks secrecy.*next move.*bring in someone who can act[.]/i);
assert.equal(spoken(33).split('get help now.').length,2);
assert.doesNotMatch(records.find(d=>d.i===33).revised,/pending/);
assert.ok(!records.some(d=>d.i===34), 'Fake Trap is retired');
async function check(browser,width){
 const page=await browser.newPage({viewport:{width,height:860},hasTouch:width===390,isMobile:width===390});
 const issues=[];page.on('pageerror',e=>{issues.push(e.message);console.error(e.message)});
 page.setDefaultTimeout(10000);
 await page.addInitScript(saved=>{
  if(!localStorage.getItem('bsttt.localReview.24ca5019')) localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify(saved));
 },Object.fromEntries(records.map(d=>[d.i,{text:'Earlier note '+d.i,[d.previousReviewKey]:true}])));
 await page.goto(base+'index.html?lesson=27&revision=traps&at=11');
 const v=page.locator('#player');
 await page.waitForFunction(()=>document.querySelector('#player').currentTime===11);
 await page.click('#showAll');
 const remaining=records.filter(d=>d.spaceReview).length;
 assert.equal((await page.innerText('#overview')).includes('Avoid Traps review · '+remaining+' videos'),remaining>0);
 await page.click('#close');
 for(const d of records.filter(d=>!process.argv[2]||d.i===Number(process.argv[2]))){
  await page.selectOption('#pick',String(d.i));
  await page.waitForFunction(hash=>{const v=document.querySelector('#player');return v.currentSrc.includes('/avoid-traps/updated/')&&v.currentSrc.endsWith(hash)&&v.readyState>=2},d.layoutVersion);
  console.log(width,d.title);
  if(d.pageClose&&d.spaceReview){
   await page.locator('#updates img').evaluate(img=>img.decode());
   assert.equal(await page.getAttribute('#updates img','alt'),d.closeCopy);
  }
  assert.equal(await page.isVisible('#warning'),d.i>=33);
  assert.match(await page.innerText('#sourceLabel'),d.spaceReview?/Avoid Traps review/:d.queued?/Shipped locally/:/Published cut/);
  for(const rel of [d.previous,d.installedReview,'transcripts/'+d.i+'.txt']){
   const res=await page.request.get(new URL(rel,base).href,{headers:{Range:'bytes=0-32'}});
   assert.ok(res.ok(),rel+' '+res.status());await res.dispose();
  }
  assert.equal(await page.inputValue('#personal'),'Earlier note '+d.i);
  assert.equal(await page.isChecked('#done'),false);
  assert.match(await page.innerText('#updates'),d.spaceReview?/What changed in this cut/i:d.queued?/Queued for batch deployment/i:/Published and verified/i);
  assert.ok((await page.getAttribute('#direct','href')).includes('/avoid-traps/updated/'));
  assert.equal(await page.locator('#spoken .line').count(),d.vtt.split('-->').length-1);
  await v.evaluate(v=>{v.muted=true;v.textTracks[0].mode='showing'});
  await page.waitForFunction(n=>document.querySelector('#player').textTracks[0].cues?.length===n,d.vtt.split('-->').length-1);
  const jumps=page.locator('#updates > .jumps .jump');assert.equal(await jumps.count(),d.jumps.length);
  for(const [index,[t]] of d.jumps.entries()){
   await jumps.nth(index).evaluate(el=>el.click());
   await page.waitForFunction(t=>{const v=document.querySelector('#player');return !v.seeking&&v.readyState>=2&&Math.abs(v.currentTime-t)<.05},t);
  }
  for(const t of d.proofTimes){
   await v.evaluate((v,t)=>{v.currentTime=t-.23;return v.play()},t);
   await page.waitForFunction(t=>document.querySelector('#player').currentTime>=t,t);
   await v.evaluate(v=>v.pause());
   await page.waitForTimeout(260);
   assert.equal(await v.evaluate(v=>v.classList.contains('caption-room')),true);
   await v.screenshot({path:path.join(scratch,d.i+'-'+t+'-'+width+'.jpg'),quality:94});
  }
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
  if(width===390){
   await v.evaluate(v=>v.textTracks[0].mode='hidden');
   await page.waitForFunction(()=>!document.querySelector('#player').classList.contains('caption-room'));
   const dim=await v.boundingBox();assert.ok(dim.height-dim.width*9/16>53);
   if(d.i===32)await v.screenshot({path:path.join(scratch,'mobile-off.jpg'),quality:94});
  }
  await page.locator('#read summary').click();
  await page.locator('#spoken .line').nth(1).click();
  await page.waitForFunction(()=>!document.querySelector('#player').paused);
  await v.evaluate(v=>v.pause());
  await page.locator('#read summary').click();
  await page.check('#done');
 }
 await page.reload();
 for(const d of records.filter(d=>!process.argv[2]||d.i===Number(process.argv[2]))){
   await page.selectOption('#pick',String(d.i));assert.equal(await page.isChecked('#done'),true);
   assert.equal(await page.inputValue('#personal'),'Earlier note '+d.i);
 }
 await page.goto(base+'avoid-traps-updated-visuals.html');
 const images=records.reduce((count,d)=>count+2*d.proofTimes.length+(d.pageClose?2:0),0);
 await page.waitForFunction(n=>document.images.length===n&&[...document.images].every(img=>img.naturalWidth),images);
 assert.equal(await page.locator('section').count(),records.length);
 await page.locator('#lesson-27 .pair a:nth-child(2)').first().click();
 await page.waitForFunction(t=>Math.abs(document.querySelector('#player')?.currentTime-t)<.02,records[0].proofTimes[0]);
 assert.deepEqual(issues,[]);console.log('Passed',width);await page.close();
}
(async()=>{const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});try{await Promise.all([390,1366].map(w=>check(browser,w)))}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
