const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),assert=require('assert');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
 try{
 const p=await b.newPage();
 await p.route(/^https?:/,r=>r.abort());
 await p.goto(pathToFileURL(path.resolve('course-dist/index.html')).href);
 const urls=fs.readFileSync(__dirname+'/course-files','utf8').split('\n').filter(s=>s.endsWith('.mp4'));
 const results=await p.evaluate(async urls=>{
 document.body.replaceChildren();
 return Promise.all(urls.map(src=>new Promise((resolve,reject)=>{
 const v=document.createElement('video');v.width=260;v.muted=true;v.playsInline=true;
 document.body.appendChild(v);
 v.onended=()=>resolve([src,v.duration,v.played.length,v.played.start(0),v.played.end(0)]);
 v.onerror=()=>reject(src);v.src=src;v.playbackRate=12;v.play().catch(reject);
 })));
 },urls);
 assert.equal(results.length,9);
 for(const [s,d,n,a,t] of results){console.log(s,n,a,t,d);assert(n===1&&a===0&&Math.abs(d-t)<.05)}
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
