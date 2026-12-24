const {chromium}=require('playwright'),assert=require('node:assert/strict'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
try{
for(const width of [1366,390]){
 const p=await b.newPage({viewport:{width,height:870},hasTouch:width<500});p.setDefaultTimeout(8500);
 const err=[];p.on('pageerror',e=>err.push(e.message));
 await p.route(/^https?:/,r=>new URL(r.request().url()).hostname==='cdnjs.cloudflare.com'?r.continue():r.abort());
 await p.addInitScript(()=>localStorage.setItem('llm-user-name','Preview'));
 await p.goto(pathToFileURL(process.cwd()+'/index.html').href);
 const l=s=>p.locator(s);
 await l('select[aria-label="Choose a course section"]').selectOption('openerworkwith',{force:true});
 await l('select[aria-label^="Choose a lesson"]').selectOption('modelselection',{force:true});
 await l('.lesson-reading-toggle').click();
 const board=l('[data-phone-reading-board="your-home-base-home-base"]');
 const desktop=board.locator('.phone-reading-desktop img');
 await desktop.evaluate(x=>x.decode());
 const mobile=board.locator('.phone-reading-mobile');
 assert.equal(await mobile.isVisible(),width===390);
 assert.match(await desktop.getAttribute('alt'),/For this course, ChatGPT is your home base/);
 assert.match(await mobile.textContent(),/For this course, ChatGPT is your home base/);
 assert.equal(await desktop.evaluate(x=>x.naturalHeight),1023);
 const closing=l('.lesson-closing-board');
 await closing.locator('img').evaluate(x=>x.decode());
 assert.match(await closing.textContent(),/The skills transfer./);
 assert.match(await closing.textContent(),/The app is just where you practice them./);
 assert.doesNotMatch(await l('body').innerText(),/learn it deeply|Those choices shape|dabbling in all three/i);
 assert.match(await l('body').innerText(),/check the answer against the original source/);
 assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 assert.deepEqual(err,[]);
 await (width===390?mobile:desktop).screenshot({path:__dirname+'/page'+width+'.png'});
 console.log('Page passed',width);await p.close();
}
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
