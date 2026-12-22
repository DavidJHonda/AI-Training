const {chromium}=require('playwright'), assert=require('node:assert/strict'), fs=require('node:fs')
const base="http://127.0.0.1:18963"
;(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true})
 try{
 const p=await b.newPage({viewport:{width:1550,height:924},deviceScaleFactor:1.5})
 await p.route('**/*',r=>{
    let u=new URL(r.request().url())
    if (u.pathname==='/compare.html')return r.fulfill({contentType:'text/html',body:fs.readFileSync(__dirname+'/compare.html')})
    return u.origin===base||['cdnjs.cloudflare.com','fonts.gstatic.com','fonts.googleapis.com'].includes(u.hostname)?r.continue():r.abort()
 })
 await p.goto(base+'/compare.html',{waitUntil:'load'})
 await p.mouse.move(4,4)
 const frames=p.frames().slice(1)
 await Promise.all(frames.map(f=>f.waitForSelector('.ra-line[aria-current=true]')))
 await p.waitForTimeout(450)
 await p.evaluate(async()=>{
   const players=[...document.querySelectorAll("iframe")].map(f=>f.contentDocument.querySelector("video"))
   await Promise.all(players.map(async v=>{v.muted=true;v.currentTime=30.82;await v.play()}))
 })
 await p.waitForFunction(()=>[...document.querySelectorAll('iframe')].every(f=>f.contentDocument.querySelector('video').currentTime>=35.31))
 await p.screenshot({path:__dirname+'/comparison.png'})
 console.log('Comparison',await p.evaluate(()=>[...document.querySelectorAll('iframe')].map(f=>f.contentDocument.querySelector('video').currentTime)))
 for(const [n,f] of frames.entries()){
    console.log(await f.evaluate(()=>[innerWidth,innerHeight,document.querySelector('.ra-follow').ariaChecked]))
 }
 } finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
