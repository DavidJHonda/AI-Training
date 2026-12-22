// Run against scripts/serve-site.py with Playwright on NODE_PATH.
// This checks browser semantics and keyboard operation. Speech needs a screen reader.
const assert = require('node:assert/strict');
const { readFile } = require('node:fs/promises');
const { chromium } = require('playwright');
const base = process.env.BASE_URL || 'http://127.0.0.1:8796';
const focused = locator => locator.evaluate(el => el === document.activeElement);

async function tabTo(page, locator) {
  for (let index = 0; index < 250; index++) {
    if (await focused(locator)) return;
    await page.keyboard.press('Tab');
  }
  assert.fail('Tab could not reach ' + await locator.innerText());
}

async function mainTree(cdp) {
  const { nodes } = await cdp.send('Accessibility.getFullAXTree');
  const byId = new Map(nodes.map(n => [n.nodeId, n]));
  const main = nodes.find(n => n.role.value === 'main');
  assert.ok(main, 'Main landmark');
  const output = [];
  function visit(node) {
    if (!node.ignored) output.push({ role: node.role.value, name: node.name?.value,
      level: node.properties?.find(p => p.name === 'level')?.value.value });
    for (const child of node.childIds || []) visit(byId.get(child));
  }
  visit(main);
  return output;
}

async function checkGroup(page) {
  const id = new URL(page.url()).pathname.split('/').pop();
  const key = selector => page.locator(selector).press('Enter');
  await page.locator('h1').waitFor();
  assert.match(await page.locator('body').ariaSnapshot(), /heading ".+" \[level=1\]/);
  const finish = page.locator('#finish-title');
  let rounds = 0;
  do {
    assert.ok(++rounds <= 30, 'Group activity must reach its finish');
    switch (id) {
      case 'be-the-last-person-standing.html':
        await page.waitForFunction(() => !document.getElementById('choice-a').disabled);
        assert.notEqual(await page.locator('#image-a').getAttribute('alt'), await page.locator('#image-b').getAttribute('alt'));
        await key('#choice-a');
        assert.ok(await focused(page.locator('#next-button')));
        assert.match(await page.locator('#round-announcement').textContent(), /is real/);
        await key('#next-button');
        break;
      case 'one-word-at-a-time.html':
        for (const word of ['books', 'keys']) {
          await page.locator('#word').fill(word);
          await key('#word');
          await key('#next');
        }
        assert.ok(await focused(page.locator('#comparison-title')));
        return;
      case 'where-do-you-stand.html':
        await key('#count-votes');
        for (const input of await page.locator('.position-input').all()) await input.fill('1');
        await key('#show-results');
        assert.ok(await focused(page.locator('#results-title')));
        const description = await page.locator('#results-title').getAttribute('aria-describedby');
        assert.match(await page.locator('#'+description).textContent(), /1 vote, 33%.*Total votes: 3/);
        await key('#next-scenario');
        break;
      case 'whats-missing.html':
        await key('#show-checks');
        assert.ok(await focused(page.locator('#reveal-title')));
        assert.equal(await page.locator('[aria-labelledby="reveal-title"]').count(),0);
        await key('#next-button');
        break;
      case 'prompetition.html':
        await key('#show-details');
        assert.equal(await page.locator('#show-details').getAttribute('aria-expanded'), 'true');
        await key('#next');
        break;
      case 'spot-whats-wrong.html':
      case 'make-the-question-better.html':
      case 'what-happened-next.html':
      case 'find-your-match.html':
        await key('#reveal');
        assert.ok(await page.evaluate(() => /^H[1-6]$/.test(document.activeElement.tagName)));
        await key('#next');
        break;
      case 'group-session.html':
        if (await page.locator('#study-subject').count()) {
          await page.locator('#study-subject').fill('Gravity');
          await page.locator('#study-situation').fill('A penguin park');
          assert.match(await page.locator('textarea').inputValue(), /Gravity.*penguin park/s);
        } else {
          assert.ok(await page.locator('.discussion-questions h2').count());
        }
        return;
      default: throw new Error('Add a keyboard check for ' + id);
    }
  } while (!await finish.isVisible());
  assert.ok(await focused(finish), 'Finishing places focus on the closing heading');
}

function checkPacket(bytes) {
  assert.equal(bytes.subarray(0, 5).toString(), '%PDF-');
  assert.match(bytes.subarray(-64).toString(), /%%EOF\s*$/);
  assert.ok(bytes.includes('/StructTreeRoot'), 'Linked PDF has a structure tree');
}

async function checkLinks(main, context, opened) {
  for (const link of await main.locator('a[href*="group-exercises/"]:visible,a[href*=".pdf"]:visible').all()) {
    const url = await link.evaluate(a => a.href);
    const key = url + (await link.getAttribute('download') !== null ? ' download' : '');
    if (opened.has(key)) continue;
    if (await link.getAttribute('download') !== null) {
      const [file] = await Promise.all([main.page().waitForEvent('download'), link.press('Enter')]);
      assert.match(file.suggestedFilename(), /\.pdf$/i);
      assert.equal(await file.failure(), null);
      checkPacket(await readFile(await file.path()));
      opened.add(key);
      continue;
    }
    await tabTo(main.page(), link);
    assert.ok(await focused(link), 'Focus on link to ' + url);
    const [child] = await Promise.all([
      context.waitForEvent('page', {timeout:45000}).catch(error => { throw new Error('Opening ' + url, {cause:error}); }),
      main.page().keyboard.press('Enter')
    ]);
    try {
      if (/\.pdf(?:\?|$)/.test(url)) {
        await child.waitForURL(url);
        const response = await context.request.get(url);
        assert.equal(response.status(), 200);
        assert.match(response.headers()['content-type'], /pdf/);
        checkPacket(await response.body());
        await response.dispose();
        await child.waitForLoadState('load');
        assert.match(await link.getAttribute('aria-label') || await link.innerText(), /pdf/i);
      } else {
        // The new tab can still be on its initial empty document.
        await child.waitForURL(url, {waitUntil:'domcontentloaded'});
        await checkGroup(child);
      }
      opened.add(key);
    } finally {
      await child.close();
      await main.page().bringToFront();
    }
  }
}

async function checkResourceLessons(page, main) {
  const destinations = ['Evaluation Matters', 'Where AI Works Best', 'Prompting Matters',
    'Honesty & Privacy', 'Honesty & Privacy', 'Five Big Ideas'];
  for (const [i, destination] of destinations.entries()) {
    const resource = main.locator('.course-toolkit-lesson').nth(i);
    assert.ok((await resource.getAttribute('aria-label')).includes(destination));
    await resource.press('Enter');
    const title = main.getByRole('heading',{level:1,name:destination,exact:true});
    await title.waitFor();
    assert.ok(await focused(title));
    const sections = page.getByRole('combobox',{name:'Choose a course section'});
    if (await sections.isVisible()) {
      await sections.selectOption('openerfinish');
      await page.getByRole('combobox',{name:/Choose a lesson/}).selectOption('resources');
    } else {
      await page.getByRole('button',{name:/^Finish Smarter(,|$)/}).first().press('Enter');
      await page.locator('.course-path-node').filter({hasText:'Resources'}).press('Enter');
    }
    await main.getByRole('heading',{level:1,name:'Resources',exact:true}).waitFor();
  }
}

async function checkActivity(main, id) {
  if (id === 'aiismath') {
    const higher = main.getByRole('button', {name: /Higher/}).first();
    await higher.press('Space');
    assert.ok(await focused(higher));
    await main.getByRole('heading', {name: /^Guess 2 is /}).locator('[aria-live="polite"]').waitFor({state:'attached'});
    await main.getByRole('button', {name: /Correct!/}).press('Space');
    assert.ok(await focused(main.getByRole('heading', {name: /^Correct\..*2 guesses/})));
    await main.getByRole('button', {name: 'Play again'}).press('Space');
    assert.ok(await focused(main.getByRole('heading', {name: /^Guess 1 is /})));
    return 'new guess, correct result and replay';
  }
  if (id === 'layers') {
    await main.getByRole('button', {name: 'Show Questions'}).press('Enter');
    const heading = main.getByRole('heading', {name: 'Which claims are true?'});
    await heading.waitFor();
    assert.ok(await focused(heading));
    const answers = main.getByRole('button', {name: 'False', exact: true});
    assert.equal(await answers.count(), 7);
    for (const answer of await answers.all()) {
      await answer.press('Space');
      assert.ok(await focused(answer));
      assert.equal(await answer.getAttribute('aria-pressed'), 'true');
    }
    assert.doesNotMatch(await main.ariaSnapshot(), /Right\. Right\./);
    return 'Brain Break reveal focus and seven claims';
  }
  if (id === 'resources') {
    await checkResourceLessons(main.page(), main);
    return 'six toolkit lesson destinations';
  }
  if (id === 'critical') {
    const questions = main.locator('.activity-quiz--mint');
    assert.equal(await questions.count(), 4);
    for (const [i, answer] of [0, 1, 1, 0].entries()) {
      const question = questions.nth(i);
      const options = question.getByRole('button');
      if (!i) {
        await options.nth(1).press('Enter');
        assert.match(await question.getByRole('status').innerText(), /.+/);
      }
      await options.nth(answer).press('Enter');
      assert.ok(await focused(options.nth(answer)));
      assert.equal(await options.nth(answer).getAttribute('aria-pressed'), 'true');
      assert.match(await question.getByRole('status').innerText(), /.+/);
    }
    assert.ok(await main.getByRole('heading', {level:3, name:'Bring these habits to AI.', exact:true}).isVisible());
    const lessonNav = main.locator('.lesson-navigation');
    assert.ok(await lessonNav.getByRole('button', {name:/^Previous Lesson Build Your Skills opener$/i}).isVisible());
    assert.ok(await lessonNav.getByRole('button', {name:/^Mark as complete Next up: Honesty & Privacy$/i}).isVisible());
    const bar = main.page().locator('.sticky-lesson-bar');
    await main.page().evaluate(() => window.scrollTo({top:0, behavior:'instant'}));
    await main.page().waitForFunction(() => document.querySelector('.sticky-lesson-bar').inert);
    assert.equal(await bar.getByRole('button').count(), 0, 'Offscreen buttons are absent from navigation');
    assert.ok(await bar.evaluate(el => {
      const previous = document.activeElement;
      el.querySelector('button').focus();
      return previous === document.activeElement;
    }), 'Hidden navigation must reject focus');
    await lessonNav.scrollIntoViewIfNeeded();
    await bar.getByRole('button', {name:'Next lesson: Honesty & Privacy', exact:true}).waitFor();
    assert.ok(await bar.getByRole('button', {name:'Previous lesson: Build Your Skills opener', exact:true}).isVisible());
    return 'four claims, feedback and takeaway';
  }
  if (id === 'prompt') {
    await main.getByRole('checkbox', {name: 'Pause at each obstacle and wait for my jump'}).press('Space');
    const game = main.locator('.dino-game-canvas');
    const status = main.locator('.dino-game-status');
    await game.press('Space');
    await status.filter({hasText: /Obstacle ahead. Score/}).waitFor({timeout:15000});
    await game.press('Space');
    assert.match(await status.innerText(), /Jumping/);
    assert.ok(await focused(game));
  }
  if (id === 'vectorspace') {
    const board = main.getByRole('group', {name: /Playable 2048/});
    const status = board.getByRole('status');
    assert.match(await status.textContent(), /New game.*Row 1:.*Row 2:.*Row 3:.*Row 4:/);
    await main.getByRole('button',{name:'Move tiles left'}).press('Enter');
    await status.filter({hasText: /Moved left|No tiles moved/}).waitFor({state:'attached'});
    assert.ok(await focused(board));
  }
  const steps = main.getByRole('button', {name: /^Mark step \d+ complete$/});
  const count = await steps.count();
  if (count) {
    for (let i = 0; i < count; i++) {
      const step = steps.first();
      await step.press('Space');
      if (!i) await main.getByRole('status').filter({hasText: 'Step 1 complete.'}).waitFor({state:'attached',timeout:2500});
    }
    assert.equal(await main.getByRole('button',{name:/^Mark step \d+ incomplete$/}).count(), count);
    return count + ' lab steps';
  }
  const activity = main.locator('.interactive-box');
  if (id === 'reviews') {
    await main.getByRole('radio').first().press('ArrowRight');
    assert.equal(await main.getByRole('radio',{checked:true}).count(),1);
    return 'rating selection';
  }
  if (id === 'whatyoulearned') {
    await main.getByRole('button',{name:'Start the Final'}).press('Enter');
    const phase = main.locator('#final-phase-heading');
    assert.ok(await focused(phase));
    const groups = main.getByRole('radiogroup');
    assert.equal(await groups.count(),25);
    await main.getByRole('button',{name:'Submit the Final'}).press('Enter');
    const keep = main.getByRole('button',{name:'Keep answering'});
    assert.ok(await focused(keep));
    await keep.press('Enter');
    await main.page().waitForFunction(()=>document.activeElement.getAttribute('role') === 'radio');
    for (const group of await groups.all()) await group.getByRole('radio').first().press('Space');
    assert.equal(await main.getByRole('radio',{checked:true}).count(),25);
    await main.getByRole('button',{name:'Submit the Final'}).press('Enter');
    assert.ok(await focused(phase));
    assert.match(await phase.textContent(), /of 25 correct/);
    await main.getByRole('button',{name:'All questions (25)'}).press('Enter');
    const reviews = main.locator('.final-review-card');
    assert.equal(await reviews.count(),25);
    for (const card of await reviews.all()) {
      assert.match(await card.ariaSnapshot(), /Your answer\. (?:Incorrect|Correct)\./);
      assert.ok(await card.getByRole('heading',{level:3}).count());
    }
    return '25 answers, score, per-question review and explanations';
  }
  if (!await activity.count()) return '';
  if (id === 'embeddings') {
    const cells = await activity.getByRole('textbox').all();
    for (const [i, cell] of cells.entries()) await cell.fill(String(i % 10));
    await activity.getByRole('button',{name:/Hide the names/}).press('Enter');
    assert.ok(await focused(activity.getByRole('group',{name:'Mystery clubs'})));
    return 'enter scores and focus mystery clubs';
  }
  if (id === 'paceofchange') {
    for (const input of await activity.getByRole('textbox').all()) await input.fill('5');
  }
  const choices = activity.getByRole('button').filter({visible:true});
  if (!await choices.count()) return '';
  const first = activity.locator('button:enabled:visible,[role="button"]:visible').first();
  const name = await first.getAttribute('aria-label') || (await first.innerText()).trim();
  const before = await activity.first().ariaSnapshot();
  await first.press('Enter');
  assert.notEqual(await activity.first().ariaSnapshot(), before, 'Activating '+name+' changes the accessible activity');
  return name;
}

async function checkTranscript(details) {
  const summary = details.locator('summary');
  const interactive = await details.evaluate(el => el.classList.contains('ra-panel'));
  assert.match(await summary.ariaSnapshot(), interactive ? /Show transcript for .+/ : /Video transcript — .+/);
  await summary.press('Enter');
  await details.locator('p').last().waitFor();
  assert.ok(await focused(summary));
  if (interactive) {
    assert.match(await summary.ariaSnapshot(), /Close transcript for .+/);
    assert.equal(await details.getByRole('switch', {name:'Auto-scroll'}).count(), 1);
    assert.equal(await details.locator('.ra-line[tabindex="0"]').count(), 1);
  }
  const text = await details.innerText();
  if (text.includes('What Critical Thinkers Ask')) {
    assert.match(await details.ariaSnapshot(), /18 measurements per person/);
  }
  assert.ok(text.length > 200);
  assert.doesNotMatch(text, /WEBVTT| --> /);
  await summary.press('Space');
  assert.ok(await focused(summary));
  assert.equal(await details.getAttribute('open'), null);
  return text;
}

async function checkCaptions(video, transcript) {
  const track = video.locator('track[kind="captions"][srclang="en"]');
  assert.equal(await track.count(), 1);
  await track.evaluate(el => { el.track.mode = 'showing'; });
  await video.page().waitForFunction(el => el.readyState >= 2, await track.elementHandle());
  const {cues, duration} = await video.evaluate(el => ({
    cues: Array.from(el.textTracks[0].cues || [], c => [c.startTime, c.endTime, c.text]),
    duration: el.duration
  }));
  assert.ok(cues.length > 0);
  let previous = 0;
  for (const [start, end, text] of cues) {
    assert.ok(start >= previous && start < end && end <= duration + 0.05, text);
    const lines = text.split('\n');
    assert.ok(text.trim() && lines.length <= 2 && lines.every(line => line.length <= 42), text);
    // Compare the original millisecond timestamps so a 990 ms cue stays exactly 990 ms.
    const durationMs = Math.round(end * 1000) - Math.round(start * 1000);
    assert.ok(durationMs >= 990 && text.length * 1000 <= 24 * durationMs, 'Caption reading time: ' + text);
    previous = end;
  }
  await video.evaluate((el, time) => { el.currentTime = time; }, (cues[0][0] + cues[0][1]) / 2);
  await video.page().waitForFunction(el => el.track.activeCues?.length === 1, await track.elementHandle());
  assert.equal(await track.evaluate(el => el.track.activeCues[0].text), cues[0][2]);
  const words = cues.map(c => c[2]).join(' ').replace(/\s+/g, ' ');
  assert.ok(transcript.replace(/\s+/g, ' ').includes(words), 'Transcript matches the caption track');
}

async function walkthrough(browser, width) {
  const context = await browser.newContext({ viewport: {width,height:900}, hasTouch:width===390, reducedMotion:'reduce' });
  try {
    await context.route(/script\.google|googleusercontent|fonts\.(?:googleapis|gstatic)\.com/, r => r.abort());
    await context.addInitScript(() => localStorage.setItem('llm-user-name','Accessibility Review'));
    const page = await context.newPage(), errors = [], opened = new Set(), media = new Set();
    page.setDefaultTimeout(7000);
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(base + '/course', {waitUntil:'domcontentloaded'});
    const main = page.getByRole('main');
    await main.getByRole('heading',{level:1}).waitFor();
    const ids = await page.evaluate(() => SECTION_GROUPS.flatMap(group => group.sections));
    const cdp = await context.newCDPSession(page);
    for (const [i,id] of ids.entries()) {
      try {
        const current = await page.locator('select[aria-label^="Choose a lesson"]').inputValue();
        assert.equal(current, id, 'Next must follow course navigation');
        const toggle = main.locator('.lesson-reading-toggle');
        if (await toggle.count()) {
          await tabTo(page, toggle);
          await toggle.press('Enter');
          assert.equal(await toggle.getAttribute('aria-expanded'),'true');
          await toggle.press('Space');
          assert.ok(await focused(toggle));
          assert.equal(await toggle.getAttribute('aria-expanded'),'false');
          await toggle.press('Enter');
        }
        const closed = main.locator('details:not(.video-transcript):not([open]) > summary:visible');
        while (await closed.count()) await closed.first().press('Enter');
        const tree = await mainTree(cdp);
        const headings = tree.filter(n=>n.role==='heading');
        assert.equal(headings.filter(n=>n.level===1).length,1);
        assert.equal(await page.getByRole('heading',{level:1}).count(),1,'The current lesson is the page H1');
        for (const [index, heading] of headings.entries()) {
          if (index === 0) continue;
          const previous = headings[index-1];
          assert.ok(heading.level <= previous.level+1, 'Skipped heading level before ' + heading.name);
          assert.notEqual(heading.name.toLowerCase(), previous.name.toLowerCase(), 'Repeated heading ' + heading.name);
        }
        for (const n of tree.filter(n=>['button','link','heading','Video','textbox','slider','spinbutton','combobox','checkbox','radio'].includes(n.role)))
          assert.ok(n.name?.trim(), id+' unnamed '+n.role);
        const boards = main.locator('[data-phone-reading-board],[data-answer-board],[data-vary-board]');
        for (const board of await boards.all()) {
          const snapshot = await board.ariaSnapshot();
          assert.match(snapshot,/heading /);
          assert.doesNotMatch(snapshot,/besmarterthanthetool\.com/);
          assert.equal(await board.locator('.phone-reading-fact:not(p + p)').count(), 0,
            'Comparison labels start a new paragraph after the example');
          for (const figure of await board.locator('.phone-reading-mobile [role="img"]').all()) {
            const label = await figure.getAttribute('aria-label');
            if (!label) continue;
            const repeated = await board.locator('.phone-reading-mobile > :is(h2,h3,.phone-reading-takeaway)').allTextContents();
            for (const phrase of repeated) {
              if (phrase.trim()) assert.ok(!label.includes(phrase.trim()), 'Repeated in illustration: '+phrase);
            }
          }
          if (await board.getAttribute('data-phone-reading-board') === 'ai-is-different-rules') {
            assert.doesNotMatch(snapshot, /[✓×]/);
            assert.match(snapshot, /If the password matches/);
            // Safari skipped the result when a hidden symbol started the paragraph.
            assert.equal(await board.locator('.phone-remaining-outcomes h4 + p > [aria-hidden]').count(), 0);
            assert.match(snapshot, /heading "THEN"[^\n]*\n\s*- paragraph: open the app/);
            assert.match(snapshot, /heading "ELSE"[^\n]*\n\s*- paragraph: show message/);
          }
          if (await board.locator('.vary-board-prompt').count()) {
            assert.match(snapshot, /The next token has not been selected/);
            assert.doesNotMatch(snapshot, /group "next token not selected"/);
          }
        }
        const close = main.locator('.lesson-closing-board');
        if (await close.count()) {
          const lines = await close.locator('.welcome-opening-board-text p').allTextContents();
          for (const text of lines) assert.equal(tree.filter(n=>n.role==='StaticText' && n.name===text).length,1,'Close: '+text);
          assert.ok(await close.evaluate(el=>[...el.parentElement.querySelectorAll('[data-phone-reading-board],[data-vary-board],[data-answer-board]')].every(board=>board.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING)), 'Boards precede the close');
        }
        const transcripts = [];
        for (const details of await main.locator('details.video-transcript:visible').all()) {
          transcripts.push(await checkTranscript(details));
        }
        const poster = main.locator('button.story-poster');
        if (await poster.count()) {
          await poster.press('Enter');
          const story = main.locator('video[aria-label="The Hanoi Rat Story"]');
          assert.ok(await focused(story));
        }
        const videos = await main.locator('video:visible').all();
        assert.equal(videos.length, transcripts.length);
        for (const [index, video] of videos.entries()) {
          const element = await video.elementHandle();
          assert.ok(await video.getAttribute('aria-label'));
          await video.focus();
          if (await video.evaluate(v=>v.paused)) await page.keyboard.press('Space');
          await page.waitForFunction(v=>!v.paused && v.readyState>=1 && !v.error,element,{timeout:30000});
          await page.keyboard.press('Space');
          await page.waitForFunction(v=>v.paused,element);
          await checkCaptions(video, transcripts[index]);
          media.add(await video.evaluate(v => v.currentSrc));
        }
        await checkLinks(main, context, opened);
        const activity = await checkActivity(main,id);
        const next = main.getByRole('button',{name:id==='forgroups' ? /^Back to Start: Welcome$/ : /^(Mark as complete Next up:|Next Lesson )/i}).last();
        assert.ok((await next.innerText()).trim().length>12);
        await tabTo(page,next);
        await page.keyboard.press('Enter');
        await page.waitForFunction(()=>document.activeElement.tagName==='H1');
        assert.deepEqual(errors,[]);
        console.log(width, id, headings.length+' headings', activity);
      } catch (e) { throw new Error(width+' '+id+': '+e.message,{cause:e}); }
    }
    const expected = await page.evaluate(() => Object.values(LESSON_VIDEOS).filter(v => v.src).length);
    assert.equal(media.size, expected + 2, 'Lesson videos plus Brain Break and the Hanoi story');
    console.log(width, ids.length+' destinations;',opened.size+' unique group/PDF links;',media.size+' captioned videos');
  } finally { await context.close(); }
}

(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio']});
  console.log('Chrome',browser.version());
  const widths = process.argv.length > 2 ? process.argv.slice(2).map(Number) : [1440,390];
  try {
    for (const width of widths) {
      assert.ok([1440,390].includes(width), 'Use 1440 for desktop or 390 for phone-width desktop Chrome');
      await walkthrough(browser,width);
    }
  }
  finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
