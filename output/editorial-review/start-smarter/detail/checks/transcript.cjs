// Run with Playwright on NODE_PATH and scripts/serve-site.py on BASE_URL.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const base = process.env.BASE_URL || 'http://127.0.0.1:8796';
const pref = 'llm-transcript-auto-scroll';
const words = text => text.replace(/\s+/g,' ').trim();

async function exercise(browser, width, height) {
  const phone = width < 500;
  const page = await browser.newPage({viewport:{width,height}, hasTouch:phone, isMobile:phone});
  page.setDefaultTimeout(9000);
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route('**/*', route => {
    const u = new URL(route.request().url());
    return u.origin === base || ['cdnjs.cloudflare.com','fonts.googleapis.com','fonts.gstatic.com'].includes(u.hostname)
      ? route.continue() : route.abort();
  });
  await page.addInitScript(() => localStorage.setItem('llm-user-name','Transcript test'));
  await page.goto(base + '/course');
  await page.waitForSelector('#main-content');
  const ids = await page.evaluate(() => SECTION_GROUPS.find(g=>g.label==='Start Smarter').sections.filter(id=>LESSON_VIDEOS[id]?.src));
  assert.equal(ids.length,7);
  const select = page.locator('select[aria-label^="Choose a lesson"]');
  const panel = page.locator('details.ra-panel');
  const summary = panel.locator('summary');
  const video = page.locator('.read-along video');
  const list = panel.locator('.ra-lines');
  const rows = panel.locator('.ra-line');
  const toggle = panel.getByRole('switch',{name:'Auto-scroll'});
  const saved = () => page.evaluate(key => localStorage.getItem(key),pref);
  const waitSwitch = on => panel.locator('[role=switch][aria-checked="'+on+'"]').waitFor();
  const activate = locator => phone ? locator.tap() : locator.click();
  async function open(on) {
    await summary.waitFor();
    assert.equal(await panel.getAttribute('open'),null);
    await page.evaluate(()=>document.fonts.ready);
    const [heading,duration,button,film] = await Promise.all([
      page.locator('.lesson-video-heading strong'),page.locator('.lesson-video-heading span'),summary,video
    ].map(el=>el.boundingBox()));
    if(Math.abs(heading.y+heading.height/2-button.y-button.height/2)>=2 || button.y+button.height>film.y) {
      console.log(width,await select.first().inputValue(),{heading,duration,button,film});
      await page.screenshot({path:__dirname+'/transcript-'+width+'.jpg'});
    }
    assert(heading.height<30 && heading.x+heading.width<=duration.x && duration.x+duration.width<button.x,
      'Heading, duration and transcript fit on one line');
    assert(Math.abs(heading.y+heading.height/2-button.y-button.height/2)<2 && button.y+button.height<=film.y,
      'Transcript sits beside the heading above the video');
    assert(Math.abs(button.x+button.width-film.x-film.width)<1 && button.height>=44,
      'Transcript aligns to the right edge with a full touch target');
    await summary.press('Enter');
    await rows.first().waitFor();
    await waitSwitch(on);
    assert(await summary.evaluate(s=>s===document.activeElement));
    assert(await video.evaluate(v=>v.paused && v.currentTime===0 && v.playsInline && v.textTracks[0].mode==='disabled'));
  }

  let total = 0;
  for (const [index,id] of ids.entries()) {
    await select.selectOption(id,{force:true});
    await page.waitForFunction(id=>document.querySelector('.read-along source')?.getAttribute('src')===LESSON_VIDEOS[id].src,id);
    await open(index!==2);
    const [v,t] = await Promise.all([video.boundingBox(),panel.boundingBox()]);
    assert(width>=1000 ? t.x>=v.x+v.width-1 : t.y>=v.y+v.height-1, id+' transcript position');
    assert(t.x+t.width<=width && v.x+v.width<=width);
    await video.evaluate(v=>{ v.muted=true; v.textTracks[0].mode='showing'; });
    await page.waitForFunction(()=>document.querySelector('.read-along video').textTracks[0].cues?.length);
    const cues = await video.evaluate(v=>Array.from(v.textTracks[0].cues,c=>c.text));
    total += cues.length;
    assert.equal(words((await rows.allTextContents()).join(' ')),words(cues.join(' ')),id);
    assert((await panel.locator('.ra-note').first().innerText()).includes('On screen.'));
    if (index===2) {
      assert.equal(await saved(),'false');
      await activate(rows.first());
      await waitSwitch(false);
      await page.reload();
      await open(false);
      await activate(toggle);
      await waitSwitch(true);
      assert.equal(await saved(),'true');
      await video.evaluate(v=>{v.muted=true; v.textTracks[0].mode='showing';});
    }
    const middle = Math.floor((await rows.count())/2);
    await activate(rows.nth(middle));
    await page.waitForFunction(i=>{
      const v=document.querySelector('.read-along video');
      return !v.paused && v.currentTime>1 && !v.seeking && v.textTracks[0].mode==='showing' &&
        document.querySelectorAll('.ra-line')[i].ariaCurrent==='true';
    },middle);
    await waitSwitch(true);
    if (index===0) {
      await list.evaluate(l=>l.scrollTop=0);
      await waitSwitch(false);
      await video.evaluate(v=>v.currentTime=v.duration*.8);
      await page.waitForFunction(()=>!document.querySelector('.read-along video').seeking);
      assert.equal(await list.evaluate(l=>l.scrollTop),0);
      assert.equal(await saved(),null,'Manual scrolling does not save a preference');
    } else if (index===1) {
      await activate(toggle);
      await waitSwitch(false);
      await summary.press('Space');
      await panel.evaluate(d=>{if(d.open) throw Error('Expected closed transcript');});
      await summary.press('Enter');
      await waitSwitch(false);
      assert.equal(await saved(),'false');
    } else {
      await video.evaluate(v=>v.pause());
      await rows.nth(middle).press('ArrowDown');
      await waitSwitch(false);
      await page.keyboard.press('Enter');
      await waitSwitch(true);
      await page.waitForFunction(()=>!document.querySelector('.read-along video').paused);
      assert.equal(await saved(),'true');
    }
    await summary.press('Space');
    assert(await video.evaluate(v=>!v.paused && v.currentTime>1 && v.textTracks[0].mode==='showing'));
    await video.evaluate(v=>v.pause());
  }
  await page.locator('select[aria-label="Choose a course section"]').selectOption('openerworkwith',{force:true});
  await page.waitForFunction(()=>document.querySelector('.read-along source')?.getAttribute('src')===LESSON_VIDEOS.openerworkwith.src);
  await open(true);
  assert.match(await rows.first().innerText(), /seen the tool/i);
  assert.deepEqual(errors,[]);
  console.log('PASS',width,ids.length,'Start Smarter lessons,',total,'cues, saved switch, temporary scrolling, playback and section boundary');
  await page.close();
}

(async()=>{
  const browser = await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
  try { await Promise.all([exercise(browser,1366,768),exercise(browser,390,844),exercise(browser,320,640)]); }
  finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
