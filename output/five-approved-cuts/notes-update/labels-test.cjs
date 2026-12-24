const {chromium}=require('playwright'),assert=require('node:assert/strict'),{pathToFileURL}=require('url'),fs=require('fs');
(async()=>{
const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
try{
const p=await b.newPage({viewport:{width:1300,height:950}}),errors=[];
p.setDefaultTimeout(5000);
p.on('pageerror',e=>{console.log(e.message);errors.push(String(e))});
const url=pathToFileURL('output/editorial-review/index.html').href;
await p.goto(url);await p.evaluate(()=>localStorage.setItem('bsttt.localReview.24ca5019',JSON.stringify({1:{text:'My original thoughts',done:true},11:{text:'Older notes 1:35',done:false}})));await p.reload();
assert.equal(await p.locator('option').count(),53);
const labels=()=>p.locator('#feedback .verdict').allTextContents();
assert.deepEqual(await labels(),['Keep as is','Optional change','Optional change']);
assert.deepEqual(await p.locator('#feedback h3').allTextContents(),['Teaching point','Trim','Visual direction']);
assert.equal(await p.evaluate(()=>all.length),167);
const expected=await p.evaluate(()=>all.reduce((tot,n)=>{tot[n.call]=(tot[n.call]||0)+1;return tot},{}));
console.log(expected);
assert.equal(Object.keys(expected).length,3);
assert.equal(await p.evaluate(()=>exportNotes(true).match(/ · (Recommended change|Optional change|Keep as is) · Undecided/g)?.length),167);
assert.equal(await p.inputValue('#personal'),'My original thoughts');assert(await p.isChecked('#done'));
assert(await p.isVisible('#feedback .accept'));await p.screenshot({path:__dirname+'/desktop.png'});
const first=p.locator('#feedback .note').nth(0),second=p.locator('#feedback .note').nth(1);
await first.locator('.edit').click();await first.locator('textarea').fill('My modified teaching point');await first.locator('.accept').click();
await second.locator('.remove').click();await p.fill('#personal','Mixed notes');await p.click('#stamp');await p.click('#next');await p.reload();
assert.equal(await first.locator('.accept').getAttribute('aria-pressed'),'true');
assert.equal(await first.locator('.verdict').innerText(),'Keep as is');
assert.equal(await first.locator('p').innerText(),'My modified teaching point');
assert(await second.locator('.undo').isVisible());
assert.match(await p.inputValue('#personal'),/Mixed notes\n\[0:00\]/);
await second.locator('.undo').click();assert(await second.locator('.accept').isVisible());await second.locator('.remove').click();
await p.click('#broader summary');await p.locator('#shared .accept').first().click();await p.click('#showAll');await p.locator('#overview .note .accept').first().click();await p.click('#close');await p.waitForTimeout(100);
assert.equal(await p.locator('#shared .note .accept').nth(1).getAttribute('aria-pressed'),'true');
for(const pending of [false,true]){
 await p.click('#export');if(pending)await p.check('#pending');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#download')]);const txt=fs.readFileSync(await dl.path(),'utf8');
 assert(txt.includes('Teaching point · 0:55 · Keep as is · Accepted'));
 assert(!txt.includes('Trim · 0:40–0:46 · Optional change'));
 assert(txt.includes('Mixed notes')&&txt.includes('Older notes 1:35')&&txt.includes('My modified teaching point'));
 assert(!txt.includes('Cut applied')&&!txt.includes('You simply have a tool'));
 assert.equal((txt.match(/ · Accepted\*\*/g)||[]).length,3);
 assert.equal((txt.match(/ · Undecided\*\*/g)||[]).length,pending?163:0)
}
console.log('Legacy notes, editing, persistence, deletion, undo, shared notes and exports passed.');
await p.setViewportSize({width:390,height:844});await p.selectOption('#pick','11');await p.screenshot({path:__dirname+'/mobile.png',fullPage:true});
await p.setViewportSize({width:320,height:800});
let count=0;
for(let i=1;i<=53;i++){
 await p.selectOption('#pick',String(i));
 await p.waitForFunction(()=>v.readyState>=1&&v.textTracks[0]?.cues?.length===current.vtt.split(' --> ').length-1);
 const n=await p.locator('#feedback .note').count();assert.equal(n,[2,11,14,32,40].includes(i)?2:3);count+=n;
 assert(await p.evaluate(()=>Array.from(fb.querySelectorAll('.note:not(.removed)')).every(e=>e.querySelectorAll('.verdict').length===1&&e.querySelector('.verdict').getBoundingClientRect().right<=innerWidth)),i);
 if(i===28)assert.deepEqual(await labels(),['Optional change','Recommended change','Recommended change']);
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&current.notes.every(n=>n[2]<v.duration)&&!fb.innerText.includes('Cut applied')),i);
 if([2,11,14,32,40].includes(i)){
 await first.locator('.cue').click();await p.waitForFunction(()=>!v.seeking&&Math.abs(v.currentTime-current.notes[0][2])<.1)
 }
}
assert.equal(count,154);
await p.click('#showAll');assert.equal(await p.locator('#overview .verdict').count(),13);assert(await p.evaluate(()=>document.querySelector('#overview').scrollWidth<=document.querySelector('#overview').clientWidth));
await p.locator('#overview button').first().click();await p.waitForFunction(()=>current.i===47&&Math.abs(v.currentTime-142)<.1);
await p.evaluate(()=>v.play());await p.waitForFunction(()=>v.currentTime>142.1);
assert.deepEqual(errors,[]);console.log('All 53 videos, 154 per-video notes, captions, layout, course findings and playback passed.');
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
