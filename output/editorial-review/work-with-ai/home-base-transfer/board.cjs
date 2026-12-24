// Desktop reading card from the same scene and title as the mobile reading component.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const root=process.cwd();
const data=fs.readFileSync('index.html','utf8').match(/"your-home-base-home-base": (\{.*\}),/)[1];
const board=JSON.parse(data);
const scene=fs.readFileSync('scripts/video/assets/your-home-base-scenes-2026-11-07/your-home-base-home-base-v10.jpg').toString('base64');
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
 const p=await browser.newPage({viewport:{width:board.width,height:board.height}});
 await p.setContent(`<!doctype html><meta charset="utf-8"><style>
 body{margin:0;background:#ece9ff;padding:0 40px;color:#141329}
 h1{font:750 57px/128px "Avenir Next",sans-serif;margin:0;letter-spacing:-2px}
 svg{display:block;border-radius:15px;overflow:hidden}
 </style><h1>${board.title}</h1><svg width="1520" height="855" viewBox="${board.scene.join(' ')}"><image href="data:image/jpeg;base64,${scene}" width="1600" height="1150"/></svg>`);
 await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({type:'jpeg',quality:97,path:path.join(__dirname,'graphics/course-assets/your-home-base/your-home-base-home-base.jpg')});
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
