const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('fs'), path=require('path'),{pathToFileURL}=require('url');
const {spawn}=require('child_process'),base='http://127.0.0.1:18947';
const server=spawn('python3',['scripts/serve-site.py','--built','--port','18947'],{stdio:'ignore'});
const clean=s=>s.replace(/\s+/g,' ').trim();
async function exercise(browser,width,local){
 const p=await browser.newPage({viewport:{width,height:864},hasTouch:width<500,isMobile:width<500});
 const errors=[];p.on('pageerror',e=>errors.push(e.message));
 p.setDefaultTimeout(12000);
 await p.route(/^https?:/,r=>[base,'https://cdnjs.cloudflare.com','https://fonts.googleapis.com','https://fonts.gstatic.com'].includes(new URL(r.request().url()).origin)?r.continue():r.abort());
 await p.addInitScript(()=>localStorage.setItem('llm-user-name','Preview'));
 await p.goto(local?pathToFileURL(path.resolve('index.html')).href:base+'/course',{waitUntil:'domcontentloaded'});
 const ids=['whydeeper','questionsvaluable','evaluating','flattery','unexpected'];
 const groups=['welcome','openerworkwith','openerworkwith','openerprotect','openerrealworld'];
 const labels=['Start Smarter','Work With AI','Work With AI','Avoid Traps','Navigate the Future'];
 const movie=p.locator('.read-along video'),rows=p.locator('.ra-line');
 let total=0;
 for(const [j,id] of ids.entries()){
  if(j===0||groups[j]!==groups[j-1]) await p.locator('select[aria-label="Choose a course section"]').selectOption(groups[j],{force:true});
  await p.locator('select[aria-label="Choose a lesson in '+labels[j]+'"]').selectOption(id,{force:true});
  const video=await p.evaluate(id=>LESSON_VIDEOS[id],id);
  await p.waitForFunction(src=>document.querySelector('.read-along source')?.getAttribute('src')===src,video.src);
  assert.match(video.src, /[?]v=20261222cut2$/);
  assert.match(await p.locator('.ra-credit').innerText(),/OpenAI Codex.*NotebookLM/);
  await movie.evaluate(v=>{v.muted=true;v.textTracks[0].mode='showing'});
  await p.locator('details.ra-panel summary').press('Enter');
  await rows.first().waitFor();
  await p.waitForFunction(()=>{const v=document.querySelector('.read-along video');return v.readyState>=1 && v.textTracks[0].cues?.length});
  const {d,c,src,track}=await movie.evaluate(v=>({d:Math.round(v.duration),c:Array.from(v.textTracks[0].cues,t=>t.text),src:v.currentSrc,track:v.querySelector('track').src}));
  assert(src.endsWith(video.src));if(!local)assert(track.endsWith(video.src.replace('.mp4','.en.vtt')));
  assert.equal(await p.locator('.lesson-video-heading span').innerText(),Math.floor(d/60)+':'+String(d%60).padStart(2,'0'));
  assert.equal(clean((await rows.allTextContents()).join(' ')),clean(c.join(' ')));
  const nrows=await rows.count();assert(nrows>0&&nrows<=c.length);total+=c.length;
  const k=await rows.evaluateAll((rs,j)=>rs.findIndex(r=>r.innerText.includes(['In July 2025','So what separates','To evaluate an AI','Ask AI to improve','Houston officials'][j])),j);assert(k>=0,id);
  await rows.nth(k).press('Enter');
  await p.waitForFunction(k=>{const v=document.querySelector('.read-along video');return !v.paused&&!v.seeking&&v.textTracks[0].activeCues?.length&&document.querySelectorAll('.ra-line')[k].ariaCurrent==='true'},k);
  assert(await p.locator('.ra-note').first().innerText().then(t=>t.includes(video.visuals)));
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1));
  if(j===4)await p.screenshot({path:__dirname+'/course-'+width+'.png'});
  await movie.evaluate(v=>{v.currentTime=v.duration-.53;return v.play()});
  await p.waitForFunction(()=>{const v=document.querySelector('.read-along video');return v.ended&&!v.error&&!v.textTracks[0].activeCues.length});
  if(!local&&width===1366) {
   const data=await movie.evaluate(v=>{const c=document.createElement('canvas');c.width=320;c.height=180;c.getContext('2d').drawImage(v,0,0,320,180);return c.toDataURL().split(',')[1]});
   fs.writeFileSync(__dirname+'/close'+j+'.png',Buffer.from(data,'base64'));
  }
  console.log(width,id,video.duration,c.length);
 }
 assert.equal(total,260);assert.deepEqual(errors,[]);
 console.log('PASS',width,local?'file':'built',total);await p.close();
}
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
 try {await Promise.all([exercise(b,1366,false),exercise(b,390,false),exercise(b,320,true)])}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.kill());
