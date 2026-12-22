const {chromium}=require('playwright'),assert=require('node:assert/strict'),{spawn}=require('node:child_process'),fs=require('node:fs')
const port=18957,origin='http://127.0.0.1:'+port
const cases=[
 ['aivscode','AI is Different','ai-is-different',3,'3:46',225.9,68,116,'robotic arm'],
 ['doesaithink','Does AI Think?','does-ai-think',2,'3:10',190.4,52,42,'rulebook'],
 ['whybother','Does School Matter?','does-school-matter',2,'3:08',187.7,53,43,'laptops']
]
;(async()=>{
const server=spawn('python3',['scripts/serve-site.py','--port',String(port),'--built'],{stdio:'ignore'})
let browser
try{
 browser=await chromium.launch({channel:'chrome',headless:true})
 for(const [key,title,slug,ver,dur,secs,count,scene,term] of cases){
  const path='course-assets/'+slug+'/'+slug
  const source='output/start-smarter-animated/'+slug+'/v'+ver+'/'+title.replace('?','').replaceAll(' ','-')+'-v'+ver+'-720p'
  for(const ext of ['.mp4','.en.vtt']){
   const approved=fs.readFileSync(source+ext)
   for(const prefix of ['','course-dist/'])assert(fs.readFileSync(prefix+path+ext).equals(approved))
  }
  const paragraph=fs.readFileSync(source+'.en.vtt','utf8').trim().split(/\n\n/).slice(1).map(s=>s.split('\n').slice(1).join(' ')).join(' ')
  const p=await browser.newPage({viewport:{width:1240,height:920}})
  p.setDefaultTimeout(11000)
  await p.route('**/*',r=>{const u=new URL(r.request().url());return u.origin===origin||u.hostname==='cdnjs.cloudflare.com'?r.continue():r.abort()})
  await p.addInitScript(key=>{
    localStorage.setItem('llm-user-name','Preview')
    localStorage.setItem('llm-explorer-progress',JSON.stringify({activeSection:key,visited:['welcome',key],completed:[],testYourselfQuiz:null}))
  },key)
  await p.goto(origin+'/course',{waitUntil:'domcontentloaded'})
  const v=p.locator('video[aria-label="'+title+'"]')
  await v.waitFor()
  const text=await p.locator('body').innerText()
  assert(text.includes(dur)&&text.includes('We animated this lesson with OpenAI Codex and used narration from NotebookLM.'))
  const media=await v.evaluate(async v=>{
    const t=v.querySelector('track');t.track.mode='showing';v.muted=true;await v.play()
    return [v.currentSrc,t.src,v.duration,v.videoWidth,v.videoHeight]
  })
  console.log(title,media)
  assert.equal(media[0],origin+'/'+path+'.mp4?v=20261221animated'+ver)
  assert.equal(media[1],media[0].replace('.mp4','.en.vtt'))
  assert(Math.abs(media[2]-secs)<0.03 && media[3]===1280 && media[4]===720)
  await p.waitForFunction(([title,count])=>{const v=document.querySelector('video[aria-label="'+title+'"]');return v.currentTime>.2&&v.querySelector('track').track.cues?.length===count},[title,count])
  await v.evaluate(v=>v.pause())
  const t=p.locator('.video-transcript').first()
  await t.locator('summary').click()
  await t.locator('p').nth(2).waitFor()
  const lines=await t.locator('p').allTextContents()
  assert(lines[1].includes(term))
  assert.equal(lines.slice(2).join(' ').replace(/\s+/g,' '),paragraph)
  await v.evaluate(v=>v.scrollIntoView({block:'center',behavior:'instant'}))
  for(const time of [scene,secs-4.5,secs-1.35]){
    const cap=await v.evaluate(async(v,time)=>{
      await new Promise(resolve=>{v.addEventListener('seeked',resolve,{once:true});v.currentTime=time})
      return [...v.querySelector('track').track.activeCues].map(q=>q.text).join(' ').replace(/\s+/g,' ')
    },time)
    console.log(time,cap||'silent outro')
    if(time===scene)assert(cap&&paragraph.includes(cap))
    else if(time<secs-3.3)assert(cap&&paragraph.endsWith(cap))
    else assert.equal(cap,'')
    if(time===scene||time>secs-3.3)await v.screenshot({path:__dirname+'/'+slug+(time===scene?'-course':'-outro')+'.jpg'})
  }
  await v.evaluate(v=>v.play())
  await p.waitForFunction(title=>document.querySelector('video[aria-label="'+title+'"]').ended,title)
  await p.close()
  console.log('PASS',title,count)
 }
}finally{if(browser)await browser.close();server.kill()}
})().catch(err=>{console.error(err);process.exitCode=1})
