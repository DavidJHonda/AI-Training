const {chromium}=require("playwright"),assert=require("node:assert/strict"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']})
 try{for(const width of [1366,390,320]){
  const page=await browser.newPage({viewport:{width,height:844},isMobile:width<500,hasTouch:width<500})
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  page.setDefaultTimeout(7500)
  await page.goto(pathToFileURL('index.html').href)
  const video=page.locator('video'),toggle=page.locator('.open'),nav=page.locator('nav button')
  assert.equal(await nav.count(),10)
  assert(await video.evaluate(v=>v.paused))
  await video.evaluate(v=>{v.muted=true})
  await toggle.press('Enter')
  for(let i=0;i<10;i++){
   await nav.nth(i).click()
   await page.waitForFunction(i=>{
    const v=document.querySelector('video')
    return v.readyState>=2 && !v.paused && v.textTracks[0]?.cues?.length>0 && v.currentSrc.includes(films[i].src)
   },i)
   assert(await page.evaluate(i=>document.documentElement.scrollWidth<=innerWidth && Math.abs(films[i].duration-v.duration)<.05 &&
    v.textTracks[0].cues.length===cues.length && lines.children.length===cues.length &&
    document.querySelector('h2').innerText===films[i].name && document.querySelector('a').href===v.currentSrc,i))
   await video.evaluate(v=>{v.textTracks[0].mode='showing'})
   const line=page.locator('#lines button').nth(7)
   await line.press('Enter')
   await page.waitForFunction(()=>v.currentTime>=cues[7].start-.08&&v.currentTime<cues[7].end&&active?.b===lines.children[7]&&!v.paused&&v.textTracks[0].activeCues.length>0)
   if(i===4){
    await video.evaluate(v=>v.pause())
    await page.evaluate(()=>scrollTo(0,0))
    await page.screenshot({path:'work/preview-'+width+'.png'})
   }
  }
  await toggle.press('Space')
  assert.equal(await toggle.getAttribute('aria-expanded'),'false')
  await video.evaluate(v=>{v.pause();v.currentTime=20})
  await page.locator("nav button").first().click()
  await page.waitForFunction(()=>!v.paused&&v.readyState>=2)
  await video.evaluate(v=>{v.currentTime=v.duration-.35})
  await page.waitForFunction(()=>current===1 && !v.paused)
  assert.deepEqual(errors,[])
  await page.close()
  console.log('PASS',width,'10 videos, native CC, transcript, seek, sequential playback')
 }}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
