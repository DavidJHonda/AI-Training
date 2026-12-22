const {chromium}=require('playwright'),assert=require('assert')
;(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true})
try{
const page=await browser.newPage({viewport:{width:1280,height:840}})
page.on('pageerror',e=>console.error(e.message))
page.on('console',m=>{if(m.type()==='error')console.log(m.text())})
await page.goto(require('node:url').pathToFileURL(process.cwd()+'/index.html').href)
await page.waitForFunction(()=>v.readyState>=1)
await page.screenshot({path:'work/screen.jpg'})
await page.evaluate(()=>{v.muted=true;v.textTracks[0].mode='showing'})
for(let i=0;i<5;i++){
 await page.locator('nav button').nth(i).click()
 await page.waitForFunction(k=>current===k && !v.paused && v.currentTime>0 && Array.from(v.textTracks).some(t=>t.cues?.length===cues.length),i,{timeout:6000})
 console.log(await page.evaluate(()=>[v.currentSrc,v.duration,v.textTracks.length,v.textTracks[0].mode,cues.length]))
 await page.locator('summary').click()
 await page.locator('#lines button').nth(3).click()
 await page.waitForFunction(()=>Math.abs(v.currentTime-cues[3].start)<1)
 await page.locator('summary').click()
}
await page.setViewportSize({width:375,height:710})
assert(await page.evaluate(()=>document.body.scrollWidth<=innerWidth))
await page.locator('nav button').nth(0).click()
await page.waitForFunction(()=>v.readyState>=2)
await page.evaluate(()=>{v.currentTime=v.duration-.35})
await page.waitForFunction(()=>current===1&&!v.paused&&v.currentTime>0,null,{timeout:6000})
console.log('Next lesson OK')
}finally{await browser.close()}
})()
