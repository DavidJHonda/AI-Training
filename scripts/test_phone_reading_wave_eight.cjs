// Eighth phone-readability batch. Run with the same Playwright NODE_PATH as other browser tests.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const base = process.env.BASE_URL || 'http://127.0.0.1:8796';
const lessons = {
  faketrap: ['fakeComparison','fakeMotives','fakeChecks'],
  agents: ['agentsUses','agentsLoop'],
  integrity: ['integritySchool','integrityAllowed','integritySharing','integrityPhoto']
};
(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const records = [];
  try {
    for (const [id, kinds] of Object.entries(lessons)) {
      const context = await browser.newContext({ viewport: { width: 390, height: 850 }, hasTouch: true, reducedMotion: 'reduce' });
      await context.route(/script\.google|script\.googleusercontent|\.mp4/, r => r.abort());
      await context.addInitScript(id => {
        localStorage.clear(); localStorage.setItem('llm-user-name', 'Phone Review');
        localStorage.setItem('llm-explorer-progress', JSON.stringify({ activeSection: id, visited: [id], completed: [] }));
      }, id);
      const page = await context.newPage(), errors = [];
      page.on('pageerror', e => errors.push(e.message));
      await page.goto(base + '/index.html', { waitUntil: 'domcontentloaded', timeout: 90000 });
      await page.getByRole('main').getByRole('heading', { level: 1 }).waitFor();
      const toggle = page.locator('.lesson-reading-toggle');
      if (await toggle.count() && await toggle.getAttribute('aria-expanded') === 'false') await toggle.click();
      await page.evaluate(async () => { await document.fonts.ready; for (const image of document.images) { image.loading = 'eager'; await image.decode().catch(() => {}); } });
      assert.deepEqual(await page.locator('[data-phone-reading-board]').evaluateAll(nodes => nodes.map(n => n.dataset.phoneReadingBoard)), kinds);
      for (const [width, height] of [[320, 850], [390, 850], [430, 850], [760, 850], [761, 850], [844, 390], [1024, 1000], [1280, 1000], [1440, 1000]]) {
        await page.setViewportSize({ width, height });
        await page.waitForTimeout(250);
        const mobile = width <= 760 || height <= 500;
        assert.equal(await page.locator('.phone-reading-mobile:visible').count(), mobile ? kinds.length : 0);
        assert.equal(await page.locator('.phone-reading-desktop img:visible').count(), mobile ? 0 : kinds.length);
        if(!mobile)assert.equal(await page.locator('.phone-reading-mobile svg').count(),0,'Phone artwork stays unmounted on desktop');
        if (mobile) {
          const boards = await page.locator('.phone-reading-mobile').evaluateAll(nodes => nodes.map(n => {
            const r = n.getBoundingClientRect();
            return { title: n.querySelector('h3').textContent, kind: n.parentElement.dataset.phoneReadingBoard, x: r.x, y: r.y + scrollY, width: r.width, height: r.height, text: n.innerText,
              tiny: [...n.querySelectorAll('p,li,h4')].filter(e => parseFloat(getComputedStyle(e).fontSize) < (e.tagName === 'H4' ? 20 : 16)).map(e => e.textContent),
              overflow: [...n.querySelectorAll('*')].filter(e => !(e instanceof SVGElement) && e.clientWidth && e.scrollWidth > e.clientWidth + 1).map(e => e.textContent) };
          }));
          for (const board of boards) { assert.deepEqual(board.tiny, []); assert.deepEqual(board.overflow, []); assert.ok(board.x >= 0 && board.x + board.width <= width); }
          const accessibility = await page.locator('#main-content').ariaSnapshot();
          for (const board of boards) {
            assert.equal(accessibility.split('\n').filter(line => line.includes('heading "' + board.title + '" [level=3]')).length, 1, board.title + ' announced once');
          }
          assert.equal(await page.locator('.phone-reading-desktop-source:visible').count(), 0);
          const geometry = await page.evaluate(() => ({ scrollWidth: document.documentElement.scrollWidth, overflow: [...document.querySelectorAll('body *')].filter(e => !(e instanceof SVGElement) && e.children.length === 0 && e.getBoundingClientRect().width && e.getBoundingClientRect().right > innerWidth + 1).map(e => ({ tag: e.tagName, text: e.textContent.slice(0, 100), right: e.getBoundingClientRect().right })) }));
          records.push({ id, width, height, boards, geometry });
        }
      }
      await page.setViewportSize({ width: 390, height: 850 });
      await page.waitForTimeout(250);
      if(id==='faketrap') {
        const comparison=page.locator('[data-phone-reading-board="fakeComparison"] .phone-reading-mobile');
        assert.equal(await comparison.locator('h3').innerText(), 'Same Clip. Two Eras.');
        assert.deepEqual(await comparison.locator('h4').allTextContents(), ['Before AI', 'The AI Era']);
        assert.deepEqual(await comparison.locator('.phone-reading-fact').allTextContents(), ['Your callI’d believe it.', 'Your callI’d wait for the school to confirm it.']);
        const text = await comparison.innerText();
        for (const phrase of ['school is closed next week', 'Does it look real?', 'Where is it from?', 'Appearance can mislead. The source trail can be checked.']) assert.ok(text.includes(phrase));
        const motives = page.locator('[data-phone-reading-board="fakeMotives"] .phone-reading-mobile');
        assert.equal(await motives.locator('h3').innerText(), 'Why People Make Harmful Fakes.');
        assert.deepEqual(await motives.locator('h4').allTextContents(), ['Money', 'Power', 'Fame', 'Cruelty']);
        assert.equal(await motives.locator('.phone-reading-takeaway').count(), 0);
        assert.ok((await page.locator('[data-phone-reading-board="fakeMotives"] .phone-reading-mobile').innerText()).includes('especially at school.'));
        const checks=page.locator('[data-phone-reading-board="fakeChecks"] .phone-reading-mobile');assert.deepEqual(await checks.locator('h4').allTextContents(),['Source','Context','Corroboration']);
        for(const phrase of ['a reason and a way to know?','When was this recorded? What did the speaker say before and after this part?','Can an independent source confirm the same event or claim?','Verify somewhere the sender does not control.'])assert.ok((await checks.innerText()).includes(phrase));
        for(const [pair,letter] of [['The Cat','B'],['The Sculpture','A'],['Venice at Night','B']])await page.getByRole('button',{name:pair+', image '+letter+': choose this photograph',exact:true}).click();
        assert.equal(await page.locator('.fake-photo-choice[aria-disabled="true"]').count(),6);assert.equal(await page.locator('.fake-photo-source').count(),3);assert.ok((await page.locator('.fake-photo-takeaway').innerText()).includes('appearance alone isn’t proof'));
        const closure = page.locator('section[aria-labelledby="fake-closure-title"]');
        for (const [answer, feedback] of [
          ['The school posted it', 'All three posts lead back to the same announcement.'],
          ['Someone used an old date', 'Someone can share those real words again with a misleading caption.'],
          ['That clip was about last January', 'Next week’s closure is still unverified.']
        ]) {
          await closure.getByRole('button', { name: new RegExp('^' + answer) }).click();
          assert.ok((await closure.locator('.choicequiz-feedback').innerText()).includes(feedback));
        }
        assert.ok(await page.getByText(/Go back to the principal’s clip/).isVisible());
        assert.deepEqual((await page.evaluate(() => window.validate())).errors, []);
      } else if(id==='agents') {
        const uses=page.locator('[data-phone-reading-board="agentsUses"] .phone-reading-mobile');
        assert.deepEqual(await uses.locator('h4').allTextContents(),['Coding','Research','Customer Service','Office Work']);
        for(const phrase of ['People used to write code line by line, test it, and fix what broke. Now a coding agent can do all three.','People used to visit competitors’ websites one by one to compare prices. Now an agent checks the same products across sites and builds a price comparison for the sales team.','People used to answer the phone and respond to customers in online chats. Now an agent can do both. When someone asks, “Where’s my package?” the agent can look up the order, check the tracking, and give them an update.','People used to copy sales figures into a spreadsheet and make slides for the weekly meeting. Now an agent updates the numbers and prepares the slides for the team.'])assert.ok((await uses.innerText()).includes(phrase));
        const lessonText=await page.locator('#main-content').innerText();
        assert.ok(lessonText.includes('You set the goal and judge the result.'));
        assert.ok(!lessonText.includes('Ask a Chatbot versus Hire an Agent'));
        const loop=page.locator('[data-phone-reading-board="agentsLoop"] .phone-reading-mobile');assert.deepEqual(await loop.locator('h4').allTextContents(),['1Goal','2Plan','3Act','4Check']);
        assert.equal(await loop.locator('.phone-eight-flow-arrow').count(),3);assert.equal(await loop.locator('.phone-eight-loop-stage').count(),3);
        const spine=await loop.locator('.phone-eight-loop-stage, .phone-eight-return').evaluateAll(ns=>ns.map(n=>{const r=n.getBoundingClientRect();return {left:r.left,top:r.top,bottom:r.bottom}}));for(let i=1;i<spine.length;i++){assert.ok(Math.abs(spine[i].left-spine[0].left)<1,'Return spine stays aligned');assert.ok(Math.abs(spine[i].top-spine[i-1].bottom)<1,'Return spine stays connected');}
        const back=loop.getByRole('link',{name:'Not done? Go again. Return from Check to step 2, Plan.',exact:true});assert.equal(await back.getAttribute('href'),'#phone-eight-agent-plan');await back.click();assert.equal(await page.evaluate(()=>document.activeElement.textContent),'2Plan');assert.ok(await page.locator('#phone-eight-agent-plan').evaluate(n=>n.getBoundingClientRect().top>=0&&n.getBoundingClientRect().top<200));
        assert.ok(!lessonText.includes('When Would You Use an Agent?'));
        for (const answer of ['Break the goal into steps', 'Go through all 50', 'Fix it, then check again']) {
          await page.getByRole('button', { name: answer, exact: true }).click();
        }
        const reportLimit = page.getByRole('button', { name: 'Stop and tell your human', exact: true });
        assert.equal(await reportLimit.count(), 0);
        await page.getByRole('button', { name: 'Show your human first', exact: true }).click();
        assert.ok(await page.getByText(/They approved the reel/).isVisible());
        await reportLimit.click();
        assert.ok(await page.getByText(/Tell your human what happened so they can decide when to try again/).isVisible());
      } else {
        assert.deepEqual(await page.locator('[data-phone-reading-board="integritySchool"] h4').allTextContents(),['Acceptable','Follow the Rules','Unacceptable']);
        const school=await page.locator('[data-phone-reading-board="integritySchool"] .phone-reading-mobile').innerText();for(const phrase of ['work you understand and created.','Check the policy and disclose your use.','when the assignment prohibits it.'])assert.ok(school.includes(phrase));
        assert.deepEqual(await page.locator('[data-phone-reading-board="integrityAllowed"] h4').allTextContents(),['1Understand It','2Show Your Process','3Explain AI’s Role']);
        const sharing=await page.locator('[data-phone-reading-board="integritySharing"] .phone-reading-mobile').innerText();for(const phrase of ['Keep it general whenever possible.','Include only what the answer truly needs.','other people’s private information.'])assert.ok(sharing.includes(phrase));
        const photo=page.locator('[data-phone-reading-board="integrityPhoto"] .phone-reading-mobile');assert.deepEqual(await photo.locator('.phone-eight-photo-key li').allTextContents(),['YOUR NAME','YOUR SCHOOL AND CLASS','YOUR LOCKER COMBINATION','A PRESCRIPTION MEDICATION','YOUR HOME ADDRESS','A PRIVATE NOTIFICATION']);
        assert.deepEqual(await photo.locator('ol.phone-eight-photo-key li').evaluateAll(items=>items.map(item=>item.dataset.number)),['1','2','3','4','5','6'],'Let the ordered list supply the spoken numbering');
        assert.deepEqual(await photo.locator('.phone-eight-pin').allTextContents(),['1','2','3','4','5','6']);assert.ok(await photo.locator('.phone-eight-pin').evaluateAll(ns=>ns.every(n=>parseFloat(getComputedStyle(n).fontSize)>=16)));
        const tree=await photo.ariaSnapshot();assert.equal(tree.includes('Photographed homework with six numbered privacy exposures.'),true);assert.equal(tree.split('YOUR LOCKER COMBINATION').length-1,1);
        const chunks=page.locator('button.redact-chunk');assert.ok(await chunks.count()>10);for(let i=await chunks.count()-1;i>=0;i--)await chunks.nth(i).click();assert.ok((await page.locator('#main-content').innerText()).includes('Privacy becomes a habit.'));assert.equal(await page.getByText('Better Version',{exact:true}).count(),4);
      }
      await page.emulateMedia({ media: 'print' });
      assert.equal(await page.locator('.phone-reading-mobile:visible').count(), 0);
      assert.equal(await page.locator('.phone-reading-desktop img:visible').count(), kinds.length);
      assert.deepEqual(errors, []);
      await context.close();
    }
    if (process.env.PHONE_WAVE_OUTPUT) { fs.mkdirSync(process.env.PHONE_WAVE_OUTPUT, { recursive: true }); fs.writeFileSync(path.join(process.env.PHONE_WAVE_OUTPUT, 'phone-checks.json'), JSON.stringify(records, null, 2)); }
    console.log('PASS: nine boards; phone, landscape, breakpoints, readable HTML, complete comparisons, exact qualifications, agent return to Plan and focus, six photo-marker relationships, accessible representations, all lesson activities, print and no runtime errors');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exit(1); });
