const {chromium}=require('playwright'),assert=require('node:assert/strict'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
try{
const p=await b.newPage(),errors=[];
p.setDefaultTimeout(5000);p.on('pageerror',e=>errors.push(String(e)));
await p.goto(pathToFileURL('output/editorial-review/index.html').href);
assert.equal(await p.locator('option').count(),53);
await p.fill('textarea','My independent notes');
await p.reload();
assert.equal(await p.inputValue('textarea'),'My independent notes');
for(let i=0;i<5;i++){
 await p.click('#showAll');
 await p.locator('#overview button').nth(7+i).click();
 await p.waitForFunction(()=>v.readyState>=2&&!v.seeking&&Math.abs(v.currentTime-current.notes[1][2])<.1&&v.textTracks[0].cues?.length&&v.textTracks[0].cues.length===current.vtt.split(" --> ").length-1);
 assert(await p.evaluate(()=>current.notes.every(n=>n[2]<v.duration)&&!fb.hidden&&fb.innerText.includes('Cut applied')));
 await p.evaluate(()=>v.play());
 await p.waitForFunction(()=>v.currentTime>current.notes[1][2]+.1);
 console.log(await p.innerText('h1'),await p.innerText('#duration'));
}
assert.deepEqual(errors,[]);
} finally { await b.close() }
})().catch(e=>{console.error(e);process.exitCode=1})
