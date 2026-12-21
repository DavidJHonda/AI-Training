// Build the public site from the course sources without bundling the workspace.
const fs = require('node:fs');
const path = require('node:path');
const config = require('../vercel.json');
const root = path.resolve(__dirname, '..');
const output = path.join(root, 'course-dist');
if (config.outputDirectory !== 'course-dist') throw new Error('Unexpected Vercel output directory');

const files = new Set([
  'index.html', 'landing.html', 'privacy.html',
  'contact.css', 'contact.js', 'entry-flow.css', 'country-select.js', 'start-course.js',
  'group-activities.css', 'group-activities-data.js', 'landing.css', 'phone-usability.css',
  'Landing-Page/nate-and-luke-building-the-course.jpg',
  'packets/ai-replaces-school-notes-data.js', 'packets/ai-replaces-school-notes.png',
  'packets/course-reviews.txt',
]);

// Some lessons construct image paths at runtime. Keep the finished artwork,
// including standalone group activities and legacy links, but skip source notes.
function includeAssets(dir, pattern) {
  for (const entry of fs.readdirSync(path.join(root, dir), {withFileTypes: true})) {
    if (entry.name.startsWith('.') || entry.name === 'archive' || entry.name === 'review.html') continue;
    const file = dir + '/' + entry.name;
    if (entry.isDirectory()) includeAssets(file, pattern);
    else if (entry.isFile() && pattern.test(entry.name)) files.add(file);
  }
}
includeAssets('course-assets', /\.(jpe?g|png|svg|webp)$/);
includeAssets('group-exercises', /\.(html|js|css|jpe?g|png|webp|svg)$/);
includeAssets('icons', /\.(png|webmanifest)$/);
includeAssets('packets', /\.pdf$/);

// A movie and its matching transcript track ship together, including companion videos.
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const videos = new Set(html.match(/course-assets\/[\w./-]+\.mp4/g));
if (!videos.size) throw new Error('No course videos found');
for (const video of videos) {
  files.add(video);
  files.add(video.replace(/\.mp4$/, '.en.vtt'));
}

// Preserve explicit legacy redirects and the files those pages link to.
for (const {destination} of config.redirects) {
  if (/^\/lessons\/[\w-]+\.md$/.test(destination)) files.add(destination.slice(1));
}
files.add('previews/where-ai-lives.html');
files.add('previews/where-ai-lives/assets/where-ai-lives-math.jpg');
files.add('lessons/whats-an-llm.md');
files.add('gemini-notebook/curiosity/assets/curiosity-why-faceless.jpg');
files.add('gemini-notebook/curiosity/assets/curiosity-ai-faceless.jpg');

function requirePublic(file) {
  if (!files.has(file)) throw new Error('Missing from public site: ' + file);
}
for (const route of [...config.rewrites, ...config.redirects]) requirePublic(route.destination.slice(1));
for (const rule of config.headers) requirePublic(rule.source.slice(1));
for (const file of html.match(/course-assets\/[\w./-]+\.(?:jpg|jpeg|png|webp|svg|pdf)/g)) requirePublic(file);
const catalog = fs.readFileSync(path.join(root, 'group-activities-data.js'), 'utf8');
for (const file of catalog.match(/group-exercises\/[\w./-]+\.html/g)) requirePublic(file);

let bytes = 0;
for (const file of files) {
  const src = path.join(root, file);
  if (file.split('/').includes('..') || !fs.lstatSync(src).isFile()) throw new Error('Invalid site file: ' + file);
  bytes += fs.statSync(src).size;
}

// Always start with an empty generated directory so retired files cannot linger.
fs.rmSync(output, {recursive:true, force:true});
for (const file of files) {
  const dest = path.join(output, file);
  fs.mkdirSync(path.dirname(dest), {recursive:true});
  fs.copyFileSync(path.join(root, file), dest);
}
console.log('Public course:', files.size, 'files,', videos.size, 'captioned videos,', bytes, 'bytes');
