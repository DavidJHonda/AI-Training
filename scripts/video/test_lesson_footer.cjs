// Run with the Node dependency path in TECHNICAL-RECIPES.md.
const assert = require('node:assert/strict');
const {execFileSync, spawnSync} = require('node:child_process');
const {mkdtempSync, rmSync} = require('node:fs');
const {tmpdir} = require('node:os');
const path = require('node:path');
const {createCanvas, loadImage} = require('@napi-rs/canvas');

const script = path.join(__dirname, 'render_title_bar.cjs');
const testDir = mkdtempSync(path.join(tmpdir(), 'lesson-footer-'));
async function render(name, args) {
  const output = path.join(testDir,name+'.png');
  execFileSync(process.execPath,[script,...args,'Transformer',output]);
  const image = await loadImage(output);
  const ctx = createCanvas(image.width,image.height).getContext('2d');
  ctx.drawImage(image,0,0);
  const {data} = ctx.getImageData(0,0,image.width,image.height);
  const bounds = [[Infinity,-1],[Infinity,-1]];
  for (let i=0; i<data.length; i+=4) {
    if (data[i]<128) continue;
    const x = i/4 % image.width;
    const y = Math.floor(i/4/image.width);
    assert(y>0 && y<image.height-1);
    const edge = bounds[Number(x>=image.width/2)];
    edge[0]=Math.min(edge[0],x);
    edge[1]=Math.max(edge[1],x);
  }
  assert.equal(image.width,2560);
  assert.deepEqual([...data.slice(0,4)],[15,46,122,255]);
  return {height:image.height,widths:bounds.map(([a,b])=>b-a+1)};
}
(async () => {
  const original = await render('legacy',[]);
  const footer = await render('footer',['--footer']);
  assert.equal(original.height,160);
  assert.equal(footer.height,112);
  footer.widths.forEach((width,i)=>assert(Math.abs(width/original.widths[i]-.8)<.025));
  const overlap=spawnSync(process.execPath,[script,'--footer','W'.repeat(100),path.join(testDir,'too-wide.png')]);
  assert.match(overlap.stderr.toString(), /Title would overlap/);
  console.log('Checked footer size, navy background, logo and title scale, overflow and legacy header.');
})().finally(()=>rmSync(testDir,{recursive:true,force:true}));
