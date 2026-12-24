const {chromium}=require("playwright"),assert=require("node:assert/strict");
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});try{
const p=await b.newPage();p.setDefaultTimeout(4500);
const errors=[];p.on('pageerror',e=>{console.log(e.message);errors.push(e.message)});
await p.goto('http://127.0.0.1:18974/output/editorial-review/index.html?lesson=16&revision=voice');
const a=p.locator('#updates a').filter({hasText:'Listen to Thinking'});let href=await a.evaluate(x=>x.href);
assert.equal(await p.locator('#pick').inputValue(),'16');console.log(href);const resp=await p.goto(href);console.log(resp.status(),p.url(),(await p.locator('body').innerText()).slice(0,120));
for(let width of [390,1340]){
await p.setViewportSize({width,height:826});assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
await p.waitForFunction(()=>document.querySelector("audio").duration>142);
assert.equal(await p.locator("button").count(),7);
for(let i of [0,2,4,6]){
 await p.locator('button').nth(i).click();
 await p.waitForTimeout(280);console.log(i,await p.locator('audio').evaluate(a=>[a.currentTime,a.paused,a.readyState,a.error?.message,document.querySelector('button[aria-current=true]')?.dataset.time]));await p.waitForFunction(n=>document.querySelectorAll('button')[n].getAttribute('aria-current')==='true'&&!document.querySelector('audio').paused,i);
 await p.locator('audio').evaluate(x=>x.pause())
}
console.log('Narration review loaded',width,await p.locator('audio').evaluate(x=>x.duration));
}assert.deepEqual(errors,[]);
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
