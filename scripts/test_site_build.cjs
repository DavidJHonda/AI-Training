// Run after node scripts/build-site.cjs. Test the generated site without a server.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const config = require('../vercel.json');
const root = path.resolve(__dirname, '..');
const out = path.join(root, config.outputDirectory);
const tracked = new Set(execFileSync('git', ['ls-files', '-z'], {cwd:root, encoding:'utf8', maxBuffer:8*1024*1024}).split('\0'));
const files = new Set(fs.readdirSync(out, {recursive:true})
  .filter(file => fs.statSync(path.join(out, file)).isFile())
  .map(file => file.split(path.sep).join('/')));

function check(file, source) {
  assert.ok(files.has(file), source + ' needs ' + file);
}

for (const file of files) {
  assert.ok(tracked.has(file), 'Public file must be in Git with the same capitalization: ' + file);
  assert.doesNotMatch(file, /^(?:Prompts|scripts|output|outputs|docs|video-audit|archive|board-audit[^/]*)\/|(?:^|\/)\.|\/archive\/|\.gs$|prompts?\.(?:txt|json|md)$/i);
  const published = fs.readFileSync(path.join(out, file));
  assert.ok(published.equals(fs.readFileSync(path.join(root, file))), 'Changed asset: ' + file);
  if (file.endsWith('.mp4')) check(file.replace(/\.mp4$/, '.en.vtt'), file);
  if (!file.endsWith('.html')) continue;
  for (const [, ref] of published.toString().matchAll(/\b(?:src|href)=["']([^"'?#]+)["']/gi)) {
    if (/^(?:[a-z]+:|\/\/|\/_vercel\/)/i.test(ref)) continue;
    const url = new URL(ref, 'https://example.org/' + file);
    const route = config.rewrites.find(rule => rule.source === url.pathname && !rule.has);
    check(decodeURIComponent(route?.destination || url.pathname).slice(1), file);
  }
}
for (const rule of [...config.rewrites, ...config.redirects]) check(rule.destination.slice(1), rule.source);
const media = [...files].filter(file => file.endsWith('.mp4'));
assert.ok(media.length > 0);
const course = fs.readFileSync(path.join(out, 'index.html'), 'utf8');
// The preload scanner needs the root before any script runs on /course/<lesson>.
assert.match(course, /<base\b[^>]*\bhref="\/"/, 'Nested guest pages should preload assets from the site root');
for (const video of media) assert.ok(course.includes(video), 'Unused video: ' + video);
console.log('PASS:', files.size, 'unchanged public files,', media.length, 'captioned videos, local HTML links and', config.redirects.length, 'redirect destinations');
