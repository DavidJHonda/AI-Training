// Run after scripts/build-site.cjs with Playwright on NODE_PATH. No local server.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const root = path.resolve(__dirname, '..');
const words = s => s.replace(/\s+/g, ' ').trim();

async function testFile(browser, dir, width) {
  const page = await browser.newPage({viewport:{width,height:844},hasTouch:width<500});
  page.setDefaultTimeout(8000);
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route(/^https?:/, r => new URL(r.request().url()).hostname==='cdnjs.cloudflare.com' ? r.continue() : r.abort());
  const index = pathToFileURL(path.join(root, dir, 'index.html')).href;
  await page.goto(index+'?sample=whats-an-llm');
  await page.locator('.ra-panel summary').click();
  await page.locator('.ra-line').first().waitFor();

  // Both views and the native player must see exactly the current VTT text,
  // including the companion movies and URLs with a cache key.
  const html = fs.readFileSync(path.join(root, dir, 'index.html'), 'utf8');
  const videos = [...new Set(html.match(/course-assets\/[\w./-]+\.mp4/g))];
  const tracks = await page.evaluate(async videos => {
    const texts = [];
    for (const src of videos) {
      const url = captionSource({src:src+'?v=test'});
      const response = await fetch(url);
      if (!response.ok) throw new Error(src);
      texts.push(await response.text());
    }
    return texts;
  },videos);
  for (const [i,src] of videos.entries()) {
    assert.equal(tracks[i],fs.readFileSync(path.join(root,src.replace(/\.mp4$/,'.en.vtt')),'utf8'),src);
  }

  const video = page.locator('.lesson-video-expanded video');
  const panel = page.locator('.lesson-video-expanded .video-transcript');
  async function checkTrack(player, transcript) {
    await player.evaluate(v=>{v.muted=true; v.textTracks[0].mode='showing';});
    await page.waitForFunction(v=>v.textTracks[0].cues?.length, await player.elementHandle());
    const captions = await player.evaluate(v=>Array.from(v.textTracks[0].cues,c=>c.text).join(' '));
    assert(words(await transcript.innerText()).includes(words(captions)));
    assert(await player.evaluate(v=>v.paused));
  }
  await checkTrack(video, panel);
  await panel.getByRole('button',{name:/And model\?/}).click();
  await page.waitForFunction(()=>{
    const v=document.querySelector('.read-along video');
    return !v.paused && v.currentTime>30 && v.textTracks[0].activeCues?.[0]?.text.includes('And model?');
  });
  await video.evaluate(v=>v.pause());

  // The optional AI Brain Break in Layers keeps its transcript available before playback.
  await page.evaluate(()=>localStorage.setItem('llm-user-name','Preview'));
  await page.goto(index);
  await page.locator('select[aria-label="Choose a course section"]').selectOption('openerfoundations',{force:true});
  await page.locator('select[aria-label="Choose a lesson in Understand AI"]').selectOption('layers',{force:true});
  const breakSection = page.getByRole('region',{name:'Take an AI Brain Break (Optional)'});
  const activity = breakSection.locator('video[aria-label="AI Brain Break"]');
  const companion = breakSection.locator('details.ra-panel');
  const toggle = companion.locator('summary');
  await toggle.waitFor();
  assert.match(await toggle.ariaSnapshot(), /Show transcript for AI Brain Break/);
  const folded = await toggle.boundingBox(), full = await activity.boundingBox();
  assert(folded.y + folded.height <= full.y && Math.abs(folded.x + folded.width - full.x - full.width) < 2);
  await toggle.press('Enter');
  await companion.locator('.ra-line').first().waitFor();
  await checkTrack(activity, companion);
  const film = await activity.boundingBox(), transcript = await companion.boundingBox();
  if (width > 1000) {
    assert(transcript.x >= film.x + film.width && Math.abs(transcript.y - film.y) < 2);
  } else {
    assert(transcript.y >= film.y + film.height);
  }
  const help = await page.locator('.ra-lines').evaluateAll(lists=>lists.map(list=>list.getAttribute('aria-describedby')));
  assert.equal(new Set(help).size,2);
  await companion.getByRole('button',{name:/When you ask a brief question/}).click();
  await page.waitForFunction(v=>!v.paused && v.currentTime >= 17, await activity.elementHandle());
  await activity.evaluate(v=>v.pause());
  assert(await video.first().evaluate(v=>v.paused && v.currentTime===0));
  await toggle.press('Space');
  assert.equal(await companion.getAttribute('open'),null);
  assert.equal((await activity.boundingBox()).width, full.width);
  assert.deepEqual(errors,[]);
  console.log('PASS',dir,width,videos.length,'local caption sources, lesson and Brain Break read-along, native CC and timestamp playback');
  await page.close();
}

(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
  try { await Promise.all([testFile(browser,'.',1366),testFile(browser,'course-dist',390)]); }
  finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
