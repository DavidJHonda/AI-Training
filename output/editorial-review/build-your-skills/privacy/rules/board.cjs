// Render a desktop version of the lesson's three accessible phone cards.
// The original school illustrations are used in policy, learning, then prohibited order.
const {chromium}=require('playwright'),fs=require('fs'),assert=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});
 try {
 const p=await b.newPage({viewport:{width:1600,height:820},deviceScaleFactor:1});
 await p.route(/script\.google|script\.googleusercontent|\.mp4/,r=>r.abort());
 await p.goto(process.env.BASE_URL+'/review.html?school=art#school',{waitUntil:'domcontentloaded'});
 await p.waitForSelector('[data-phone-reading-board="integritySchool"] .phone-reading-mobile h4',{state:'attached',timeout:9000});
 const url='data:image/jpeg;base64,'+fs.readFileSync('course-assets/honesty-and-privacy/honesty-and-privacy-school.jpg','base64');
 const result=await p.evaluate(async url=>{
 const div=document.querySelector('[data-phone-reading-board="integritySchool"] .phone-reading-mobile').cloneNode(true);
 const root=document.createElement('div');root.id='school';root.append(div);
 div.className='';document.body.replaceChildren(root);
 const style=document.createElement('style');style.textContent=`
 body{margin:0;background:white}
 #school{color:#0e0a1f;background:#ebeafd;width:1600px;height:790px;padding:32px 40px 0;position:relative;font:500 31px/1.43 "Plus Jakarta Sans",sans-serif}
 #school *{margin:0}
 #school h3{height:96px;line-height:72px;letter-spacing:-2px;font-size:56px;font-weight:800}
 #school .phone-reading-stack{display:grid;grid-template-columns:485px 485px 485px;justify-content:space-between}
 #school section{border-radius:14px;background:white;box-shadow:0 6px 16px #17103412;height:618px;overflow:hidden}
 #school img{display:block;object-fit:none;width:485px;height:273px;border-radius:14px}
 #school h4{font-size:42px;letter-spacing:-1px;line-height:1.26;font-weight:800;color:var(--phone-reading-accent);margin-bottom:11px}
 #school .phone-reading-copy{padding:20px 28px}
 #school .phone-reading-credit{position:absolute;right:40px;bottom:7px;font-size:18px;color:#413d55}`;
 document.head.append(style);
 const cards=Array.from(div.querySelectorAll('section'));
 await Promise.all(cards.map(async (c,i)=>{const img=new Image;img.src=url;img.style.objectPosition='-'+[557,40,1075][i]+'px -128px';c.prepend(img);await img.decode()}));
 await document.fonts.ready;
 return [document.fonts.check('500 31px "Plus Jakarta Sans"'),cards.map(c=>[c.querySelector('h4').textContent,c.querySelector('p').getBoundingClientRect().bottom,c.getBoundingClientRect().bottom])];
 },url);
 console.log(result);assert(result[0]&&result[1].every(([_,a,b])=>a+10<=b));
 await p.locator('#school').screenshot({type:'jpeg',quality:96,path:'course-assets/honesty-and-privacy/honesty-and-privacy-school-rules.jpg'});
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
