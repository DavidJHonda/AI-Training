const {chromium}=require("playwright"), assert=require('node:assert/strict'),{spawn}=require('node:child_process'),fs=require('node:fs');
const port=18932,origin='http://127.0.0.1:'+port;
(async()=>{
 const server=spawn("python3",["scripts/serve-site.py","--port",String(port),"--built"],{stdio:"ignore"});
 let browser;
 try {
  browser=await chromium.launch({channel:'chrome',headless:true});
  const p=await browser.newPage({viewport:{width:1240,height:920}});
  p.setDefaultTimeout(12000);
  await p.route('**/*',route=>{
    const u=new URL(route.request().url());
    return u.origin===origin||u.hostname==='cdnjs.cloudflare.com' ? route.continue():route.abort();
  });
  p.on('pageerror',x=>console.log(x.message.slice(0,160)));
  p.on('requestfailed',r=>{if(r.url().includes('cdnjs'))console.log(r.url(),r.failure())});
  await p.addInitScript(()=>{
   localStorage.setItem('llm-user-name','Preview');
   localStorage.setItem('llm-explorer-progress',JSON.stringify({activeSection:'llms',visited:['welcome','llms'],completed:[],testYourselfQuiz:null}));
  });
  await p.goto(origin+'/course',{waitUntil:'domcontentloaded'});
  const v=p.locator('video[aria-label="What Is AI?"]');
  await v.waitFor(); await v.evaluate(v=>v.scrollIntoView({block:'center',behavior:'instant'}));
  const body=await p.locator('body').innerText();
  assert(body.includes("2:24")); assert(body.includes("We animated this lesson with OpenAI Codex and used narration from NotebookLM."));
  const media=await v.evaluate(async v=>{
    const t=v.querySelector('track'); t.track.mode='showing'; v.muted=true;await v.play();
    return {url:v.currentSrc,track:t.src,duration:v.duration,width:v.videoWidth,height:v.videoHeight};
  });
  console.log(media);
  assert(media.url.endsWith('/what-is-ai/what-is-ai.mp4?v=20261221animated2'));
  assert.equal(media.url.replace('.mp4','.en.vtt'),media.track);assert.equal(media.height,720);assert(Math.abs(media.duration-143.5)<.03);
  await p.waitForFunction(()=>{const v=document.querySelector('video[aria-label="What Is AI?"]');return v.currentTime>.25&&v.querySelector('track').track.cues?.length===56});
  await v.evaluate(v=>v.pause());
  const transcript=p.locator('.video-transcript').first();
  await transcript.locator('summary').click();
  await transcript.getByText(/What can it help you do/).waitFor();
  const lines=await transcript.locator('p').allTextContents();
  assert(lines[1].includes('Industrial Revolution') && lines[1].includes('Berlin Wall'));
  const speech=lines.slice(2).join(' ').replace(/\s+/g,' ');
  const vtt=fs.readFileSync('output/what-is-ai-animated-v2/What-Is-AI-v2-720p.en.vtt','utf8').trim().split(/\n\n/).slice(1).map(s=>s.split('\n').slice(1).join(' ')).join(' ');
  assert.equal(speech,vtt);console.log('Transcript matches, visual description and 56 cues loaded');
  await v.evaluate(v=>v.scrollIntoView({block:'center',behavior:'instant'}));
  for(const [time,expected] of [[22.8,''],[25.8,'AI is software'],[138.5,'What can it help you do?'],[141,'']]){
   const caption=await v.evaluate(async(v,t)=>{
    await new Promise(resolve=>{v.addEventListener('seeked',resolve,{once:true});v.currentTime=t});
    return Array.from(v.querySelector('track').track.activeCues,c=>c.text).join(' ');
   },time);
   if(expected) assert(caption.includes(expected)); else assert.equal(caption,'');
   console.log(time,caption || 'no cue');
   if(time===141||time===22.8)await v.screenshot({path:__dirname+'/installed-'+time+'.jpg'});
  }
  await v.evaluate(v=>v.play());
  await p.waitForFunction(()=>document.querySelector('video[aria-label="What Is AI?"]').ended);
  console.log('Local player reached the end.');
 }finally{if(browser)await browser.close();server.kill()}
})().catch(e=>{console.error(e);process.exitCode=1})
