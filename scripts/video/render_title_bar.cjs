// Reproduce the approved animated lesson header. Output is 2x the 720p size.
const {GlobalFonts, createCanvas, loadImage} = require('@napi-rs/canvas');
const path = require('node:path');
const fs = require('node:fs');
const [title, output] = process.argv.slice(2);
if (!title?.trim() || !output || !output.endsWith('.png')) {
  throw new Error('Usage: node scripts/video/render_title_bar.cjs "Lesson title" output.png');
}
GlobalFonts.registerFromPath(path.join(__dirname, 'assets/fonts/PlusJakartaSans-wght.ttf'), 'Jakarta');
GlobalFonts.registerFromPath('/System/Library/Fonts/Supplemental/Georgia Italic.ttf', 'Geo');
(async () => {
  const mark = await loadImage(path.join(__dirname, '../../icons/logo-mark-white-cropped.png'));
  const canvas = createCanvas(2560, 160);
  const ctx = canvas.getContext('2d');
  ctx.scale(2, 2);
  ctx.fillStyle = '#0f2e7a';
  ctx.fillRect(0, 0, 1280, 80);
  ctx.drawImage(mark, 34, 11, 71.6, 54);
  ctx.fillStyle = ctx.strokeStyle = 'white';
  ctx.font = '800 32px "Jakarta"';
  ctx.lineWidth = 1.15;
  ctx.fillText('Be Smarter', 124, 51);
  ctx.strokeText('Be Smarter', 124, 51);
  const next = 134 + ctx.measureText('Be Smarter').width;
  ctx.font = 'italic 32px Georgia';
  ctx.fillText('Than the Tool', next, 51);
  const available = 1242 - next - ctx.measureText('Than the Tool').width - 40;
  ctx.font = '700 29px "Jakarta"';
  ctx.textAlign = 'right';
  if (ctx.measureText(title).width > available) {
    throw new Error('Title would overlap the course name. Review the title layout before rendering.');
  }
  ctx.fillText(title, 1242, 50);
  ctx.lineWidth = .62;
  ctx.strokeText(title, 1242, 50);
  fs.writeFileSync(output, canvas.toBuffer('image/png'), {flag:'wx'});
})();
