// New lessons use --footer. The original two-argument call reproduces archived headers.
// Both assets are drawn at twice the 720p delivery size.
const {GlobalFonts, createCanvas, loadImage} = require('@napi-rs/canvas');
const path = require('node:path');
const fs = require('node:fs');
const footer = process.argv[2] === '--footer';
const [title, output] = process.argv.slice(footer ? 3 : 2);
if (!title?.trim() || !output || !output.endsWith('.png')) {
  throw new Error('Usage: node scripts/video/render_title_bar.cjs [--footer] "Lesson title" output.png');
}
GlobalFonts.registerFromPath(path.join(__dirname, 'assets/fonts/PlusJakartaSans-wght.ttf'), 'Jakarta');
GlobalFonts.registerFromPath('/System/Library/Fonts/Supplemental/Georgia Italic.ttf', 'Geo');
(async () => {
  const mark = await loadImage(path.join(__dirname, '../../icons/logo-mark-white-cropped.png'));
  const canvas = createCanvas(2560, footer ? 112 : 160);
  const ctx = canvas.getContext('2d');

  ctx.fillStyle = '#0f2e7a';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  // Scale from opposite edges to keep the full title area clear between the two groups.
  const scale = footer ? 1.6 : 2;
  const right = canvas.width / scale - 38;
  ctx.scale(scale, scale);
  if (footer) ctx.translate(0, -5);
  ctx.drawImage(mark, 34, 11, 71.6, 54);
  ctx.fillStyle = ctx.strokeStyle = 'white';
  ctx.font = '800 32px "Jakarta"';
  ctx.lineWidth = 1.15;
  ctx.fillText('Be Smarter', 124, 51);
  ctx.strokeText('Be Smarter', 124, 51);
  const next = 134 + ctx.measureText('Be Smarter').width;
  ctx.font = 'italic 32px Georgia';
  ctx.fillText('Than the Tool', next, 51);
  const available = right - next - ctx.measureText('Than the Tool').width - 40;
  ctx.font = '700 29px "Jakarta"';
  ctx.textAlign = 'right';
  if (ctx.measureText(title).width > available) {
    throw new Error('Title would overlap the course name. Review the title layout before rendering.');
  }
  ctx.fillText(title, right, 50);
  ctx.lineWidth = .62;
  ctx.strokeText(title, right, 50);
  fs.writeFileSync(output, canvas.toBuffer('image/png'), {flag:'wx'});
})();
