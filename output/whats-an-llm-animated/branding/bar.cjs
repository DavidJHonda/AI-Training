const {GlobalFonts,createCanvas,loadImage}=require('@napi-rs/canvas');
const fs=require('fs');
GlobalFonts.registerFromPath('../../../scripts/video/assets/fonts/PlusJakartaSans-wght.ttf','Jakarta');
GlobalFonts.registerFromPath('/System/Library/Fonts/Supplemental/Georgia Italic.ttf','Geo');
(async()=>{
const logo=await loadImage('../../../icons/logo-mark-white-cropped.png');
const c=createCanvas(2560,160),ctx=c.getContext('2d');ctx.scale(2,2);
ctx.fillStyle='#0f2e7a';ctx.fillRect(0,0,1280,80);
ctx.drawImage(logo,34,11,71.6,54);
ctx.fillStyle='white';ctx.font='800 32px "Jakarta"';ctx.lineWidth=1.15;ctx.strokeStyle='white';
ctx.fillText('Be Smarter',124,51);ctx.strokeText('Be Smarter',124,51);
const next=124+ctx.measureText('Be Smarter').width;
ctx.font='italic 32px Georgia';ctx.fillText('Than the Tool',next+10,51);
ctx.font='700 29px "Jakarta"';ctx.textAlign='right';ctx.fillText('What’s an LLM?',1242,50);ctx.lineWidth=.62;ctx.strokeText('What’s an LLM?',1242,50);
fs.writeFileSync('work/bar.png',c.toBuffer('image/png'));
})();
