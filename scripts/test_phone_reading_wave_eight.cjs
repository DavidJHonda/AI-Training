// Eighth phone-readability batch. Run with the same Playwright NODE_PATH as other browser tests.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const base = process.env.BASE_URL || 'http://127.0.0.1:8796';
const lessons = {
  agents: ['agentsUses','agentsLoop'],
  integrity: ['integritySchool']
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
        if (id === 'integrity') {
          for (const selector of ['.honesty-essay','.honesty-responsibilities','.privacy-questions','.privacy-scene','.privacy-portal','.privacy-stub','.privacy-phone','.privacy-case']) {
            const fit = await page.locator(selector).evaluateAll(items => items.length > 0 && items.every(el => {
              const r = el.getBoundingClientRect();
              return r.width > 0 && r.left >= 0 && r.right <= innerWidth+1 && el.scrollWidth <= el.clientWidth + 1;
            }));
            assert.ok(fit, selector+' fits at '+width);
          }
        }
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
      if(id==='agents') {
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
        assert.deepEqual(await page.locator('[data-phone-reading-board="integritySchool"] h4').allTextContents(),['Follow the Rules','Acceptable','Unacceptable']);
        const school=await page.locator('[data-phone-reading-board="integritySchool"] .phone-reading-mobile').innerText();for(const phrase of ['Check your teacher’s instructions.', 'Disclose your use.', 'When permitted, use AI to learn, practice, get feedback, or improve your own work.','when the assignment prohibits it.'])assert.ok(school.includes(phrase));
        assert.match(await page.locator('.honesty-essay').innerText(),/first student I taught to swim/);
        assert.equal(await page.locator('.honesty-responsibilities h3').innerText(),'When AI Help Is Allowed');
        assert.equal(await page.locator('.honesty-responsibilities svg:visible').count(),2);
        assert.deepEqual(await page.locator('.honesty-responsibilities h4').allTextContents(),['Understand your work','Keep a record']);
        assert.match(await page.locator('.honesty-responsibilities').innerText(), /what you did and where AI helped/);
        const questions=await page.locator('.privacy-questions').innerText();
        for(const prompt of ['What does AI actually need?', 'Who am I sharing it with?', 'What could happen if this got out?'])assert.ok(questions.includes(prompt));
        assert.ok(await page.getByText('Before uploading a screenshot, photo or document, check what else you’re sending. You might be sharing more than you realize.', {exact:true}).isVisible());
        assert.equal(await page.getByRole('heading',{name:/What else are you sending/i}).count(),0);
        const cases=page.locator('.privacy-case');
        assert.equal(await cases.count(),3);
        assert.match(questions,/college financial aid application/);
        assert.match(questions,/82%.*85%.*20%/);
        assert.doesNotMatch(questions,/acceleration/);
        assert.equal(await page.getByText('Already shared something private?', {exact:true}).count(),0);
        assert.equal(await cases.locator('.privacy-scene').count(),3);
        assert.match(await cases.nth(1).innerText(),/Federal withholding/);
        assert.match(await cases.last().innerText(),/Please keep this between us/);
        assert.match(await cases.first().innerText(),/Student ID 04821/);
        for(const [i,answer] of [1,2,0].entries()){
          const buttons=cases.nth(i).getByRole('button');
          assert.equal(await buttons.count(),3);
          for (const label of await buttons.allTextContents()) {
            assert.match(label,/\byou(?:r)?\b/i);
            assert.doesNotMatch(label,/\b(?:I|my|me)\b/i);
          }
          for (const choice of [(answer+1)%3,(answer+2)%3,answer]) {
            await buttons.nth(choice).click();
            assert.equal(await buttons.nth(choice).getAttribute('aria-pressed'),'true');
            const feedback=await cases.nth(i).getByRole('status').textContent();
            assert.match(feedback,choice===answer?/correct/i:/not quite/i);
          }
          assert.equal(await page.getByText('One last check before you send.').count(),i===2?1:0);
        }
      }
      await page.emulateMedia({ media: 'print' });
      assert.equal(await page.locator('.phone-reading-mobile:visible').count(), 0);
      assert.equal(await page.locator('.phone-reading-desktop img:visible').count(), kinds.length);
      assert.deepEqual(errors, []);
      await context.close();
    }
    if (process.env.PHONE_WAVE_OUTPUT) { fs.mkdirSync(process.env.PHONE_WAVE_OUTPUT, { recursive: true }); fs.writeFileSync(path.join(process.env.PHONE_WAVE_OUTPUT, 'phone-checks.json'), JSON.stringify(records, null, 2)); }
    console.log('PASS: three illustration boards and two responsibilities; phone, landscape, breakpoints, readable HTML, complete comparisons, exact qualifications, agent return to Plan and focus, privacy reminder and all nine sharing choices, accessible representations, all lesson activities, print and no runtime errors');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exit(1); });
