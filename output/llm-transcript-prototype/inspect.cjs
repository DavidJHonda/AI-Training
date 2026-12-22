const {chromium}=require('playwright')
const base="http://127.0.0.1:18963"
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true})
 try{
 await Promise.all([['desktop',1366,768],['phone',390,844],['tiny',320,640],['offline',1280,860]].map(async ([name,width,height])=>{
 const p=await browser.newPage({viewport:{width,height},isMobile:width<500,hasTouch:width<500})
 await p.route('**/*',r=>{const u=new URL(r.request().url());return ['file:'].includes(u.protocol)||u.origin===base||['cdnjs.cloudflare.com','fonts.gstatic.com','fonts.googleapis.com'].includes(u.hostname)?r.continue():r.abort()})
 p.on("pageerror",e=>console.error(name,e.message))
 p.on("requestfailed",r=>r.failure().errorText!=="net::ERR_ABORTED"&&console.error(name,r.url().slice(0,65),r.failure().errorText))
 await p.goto(name==='offline'?'file://'+__dirname+'/lesson.html':base+'/lesson.html',{waitUntil:'load',timeout:18000})
 await p.waitForSelector('.ra-line[aria-current]',{timeout:3800}).catch(()=>{})
 await p.waitForTimeout(500)
 console.log(name,await p.evaluate(()=>[document.querySelector('.ra-line[aria-current]')?.innerText,document.querySelector('.ra-panel')?.open,document.querySelector('.ra-follow')?.ariaChecked,document.querySelector('video')?.currentTime,document.body.scrollWidth,document.querySelector('.ra-lines')?.scrollTop,document.querySelector('.ra-message')?.innerText]))
 await p.screenshot({path:__dirname+'/'+name+'.png'})
 await p.close()
 }))
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
