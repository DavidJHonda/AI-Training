const {chromium}=require('playwright'),assert=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});try{
 const p=await b.newPage({viewport:{width:1366,height:920}});p.setDefaultTimeout(7000);
 const errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.route(/^https?:/,r=>new URL(r.request().url()).hostname==='cdnjs.cloudflare.com'?r.continue():r.abort());
 await p.addInitScript(()=>localStorage.setItem('llm-user-name','Preview'));
 await p.goto(require('url').pathToFileURL(require('path').resolve('../../../../index.html')).href);
 await p.locator('select[aria-label="Choose a course section"]').selectOption('openerworkwith',{force:true});
 await p.locator('select[aria-label^="Choose a lesson"]').selectOption('aitips',{force:true});
 const toggle=p.locator('.lesson-reading-toggle');
 if(await toggle.count()&&await toggle.getAttribute('aria-expanded')==='false')await toggle.click();
 const end=p.locator('.lesson-closing-board').last();
 await end.waitFor();
 for(const width of [1366,390,320]){
 await p.setViewportSize({width,height:900});
 await end.scrollIntoViewIfNeeded();await p.waitForTimeout(300);
 assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
 const body=await p.locator('#aitips-reading').textContent();assert.match(body,/There are four distinct moves to this process/);
 assert.doesNotMatch(body,/The formula is: Sales|The next level starts after the first answer/);
 assert.match(await end.textContent(),/The first answer is just the beginning/);
 assert.match(await end.textContent(),/What’s your next question/);
 assert.equal(await end.locator('img').evaluate(n=>n.naturalWidth),1674);
 assert.equal(await end.locator('.close-board').isVisible(),width<620);
 await end.screenshot({path:'page'+width+'.png'});
 console.log('Lesson passed',width);
 }
 assert.deepEqual(errors,[]);
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
