// Run against scripts/serve-site.py. All form submissions are captured locally.
const assert = require('node:assert/strict');
const fixture = require('./course-sheet-fixture.cjs');
const { chromium } = require('playwright');
const base = process.env.BASE_URL || 'http://127.0.0.1:8796';

async function check(browser, width) {
  const context = await browser.newContext({
    viewport: {width, height: 850}, hasTouch: width < 600, reducedMotion: 'reduce'
  });
  const posts = [], errors = [];
  const backend = fixture();
  let lostReply = true;
  context.on('page', p => p.on('pageerror', e => errors.push(e.message)));
  await context.route('**/*', route => {
    const r = route.request();
    const cors = {'access-control-allow-origin':'*'};
    if (r.method() === 'GET' && r.url().endsWith('?action=feedback_status')) {
      return route.fulfill({headers:cors,body:backend.server.doGet({parameter:{action:'feedback_status'}})});
    }
    if (!['GET','HEAD'].includes(r.method())) {
      const payload = r.postDataJSON();
      posts.push(payload);
      if (payload.eventType === 'lesson_feedback') {
        const body = backend.post(payload);
        if (lostReply) { lostReply = false; return route.abort(); }
        return route.fulfill({headers:cors,body});
      }
      const body = {course_completed:'completion-ok', review:'review-ok', enrollment:'ok'}[payload.eventType];
      return route.fulfill({status:body ? 200 : 400, body:body || 'error'});
    }
    if (/script\.google|googleusercontent|\.mp4|fonts\.|_vercel/.test(r.url())) return route.abort();
    return route.continue();
  });
  const page = await context.newPage();
  page.setDefaultTimeout(10000);
  const button = name => page.getByRole('button', {name, exact:true});
  const fits = async p => assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  const checkLink = async locator => {
    assert.equal(await locator.getAttribute('href'), '/privacy');
    const opening = page.waitForEvent('popup');
    await locator.press('Enter');
    const tab = await opening;
    await tab.getByRole('heading', {name:'Student Privacy', level:1}).waitFor();
    assert.equal(new URL(tab.url()).pathname, '/privacy');
    await tab.close();
  };
  const navigate = async activeSection => {
    await page.evaluate(activeSection => {
      localStorage.setItem('llm-explorer-progress', JSON.stringify({activeSection, visited:[activeSection], completed:[]}));
    }, activeSection);
    await page.goto(base + '/course');
  };
  try {
    await page.goto(base + '/landing.html');
    await page.locator('.course-footer a[href="/privacy"]').press('Enter');
    await page.getByRole('heading',{name:'Student Privacy',level:1}).waitFor();
    assert.equal(await page.getByRole('heading', {level:2}).count(), 7);
    const privacy = await page.locator('main').innerText();
    assert.match(privacy, /daily email summarizes participation/);
    assert.match(privacy, /Lesson Feedback saves your message/);
    assert.match(privacy, /Contact Us emails your message/);
    assert.doesNotMatch(privacy, /receive registration and completion notices/);
    await fits(page);
    await page.getByRole('link',{name:/Ask a question/}).press('Enter');
    // On a cold load Chrome can update the fragment before moving keyboard focus.
    await page.locator('#requests:focus').waitFor();
    await page.getByRole('link',{name:'contact the course team'}).press('Enter');
    await page.getByRole('dialog',{name:'Contact Us'}).waitFor();
    await page.keyboard.press('Escape');
    await page.goto(base + '/landing.html');
    await page.locator('[data-faq="information"] summary').press('Enter');
    assert.equal(await page.locator('[data-faq="information"] a').getAttribute('href'),'/privacy');
    await page.getByRole('link',{name:'Start the Course',exact:true}).first().click();
    const entry = page.frameLocator('.start-dialog iframe');
    const name = entry.getByRole('textbox',{name:'First name or nickname'});
    await name.fill('Sam');
    await checkLink(entry.locator('a[href="/privacy"]'));
    assert.equal(await name.inputValue(),'Sam');
    await entry.getByRole('combobox',{name:'Country'}).fill('Canada');
    await entry.getByRole('option',{name:'Canada',exact:true}).click();
    await entry.getByRole('button',{name:/Let’s go/}).click();
    await page.waitForURL(base + '/course');
    await page.locator('.course-header').waitFor();
    assert.ok(posts.some(p => p.eventType === 'enrollment' && p.firstName === 'Sam' && p.country === 'Canada'));
    await checkLink(page.locator('a.using-course-link[href="/privacy"]'));
    await page.getByRole('button',{name:/Reset Progress/}).press('Enter');
    assert.match(await page.getByRole('dialog').innerText(), /won’t delete records or reviews/);
    await button('Cancel').press('Enter');
    await navigate('resources');
    await button('Lesson Feedback').press('Enter');
    const message = page.locator('#lesson-feedback-message');
    await message.fill('Private feedback test');
    await button('Send feedback').press('Enter');
    await page.locator('.lesson-feedback-error').waitFor();
    assert.equal(await message.inputValue(),'Private feedback test');
    await button('Send feedback').press('Enter');
    await page.getByText('Thanks! Your feedback has been sent.').waitFor();
    const feedbackPosts = posts.filter(p=>p.eventType==='lesson_feedback');
    assert.equal(feedbackPosts.length,2);
    assert.deepEqual(feedbackPosts[0],feedbackPosts[1]);
    assert.equal(feedbackPosts[0].lessonId,'resources');
    assert(!('studentId' in feedbackPosts[0]));
    assert.equal(backend.book.getSheetByName('Lesson Feedback').rows.length,2);
    assert.equal(backend.sent.length,0);
    await page.keyboard.press('Escape');

    await page.evaluate(() => localStorage.setItem('final-exam',JSON.stringify({bestScore:88, attempts:1})));
    await navigate('whatyoulearned');
    await checkLink(page.locator('.certificate-block a[href="/privacy"]'));
    const first = page.getByRole('textbox',{name:'First name on the certificate'});
    const last = page.getByRole('textbox',{name:'Last name on the certificate'});
    assert.equal(await first.inputValue(),'Sam');
    await first.fill('Samantha');
    await last.fill('PrivateSurname');
    await last.press('Enter');
    await page.waitForFunction(() => localStorage.getItem('llm-completion-reported'));
    await button('Change the name').press('Enter');
    await last.fill('EditedSurname');
    await button('Make my certificate').press('Enter');
    await page.getByText('Samantha EditedSurname',{exact:true}).first().waitFor();
    assert.equal(await page.evaluate(() => JSON.parse(localStorage.getItem('llm-student-profile')).firstName),'Sam');
    await navigate('reviews');
    const completions = posts.filter(p => p.eventType === 'course_completed');
    assert.equal(completions.length,1);
    assert.equal(completions[0].firstName,'Sam');
    assert.equal(completions[0].score,88);
    assert.equal(completions[0].country,'Canada');
    assert.equal(completions[0].studentId,posts[0].studentId);
    assert.ok(!('lastName' in completions[0]));
    await checkLink(page.locator('.course-review-form a[href="/privacy"]'));
    await page.getByRole('radio',{name:'4 out of 5'}).press('Space');
    await page.locator('#review-testimonial').fill('A useful course');
    const consent = page.getByRole('checkbox',{name:/You may publish/});
    assert.equal(await consent.isChecked(),false);
    assert.equal(await page.locator('#review-public-name').count(),0);
    await button('Submit privately').press('Enter');
    await button('Edit my review').press('Enter');
    assert.equal(posts.at(-1).publishReview,false);
    assert.equal(posts.at(-1).quoteFirstName,'');
    await consent.press('Space');
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement.id), 'review-public-name');
    assert.equal(await page.locator('#review-public-name').inputValue(),'Sam');
    await page.locator('#review-public-name').fill('Sunshine');
    await fits(page);
    await button('Post my review').press('Enter');
    await button('Edit my review').press('Enter');
    assert.equal(posts.at(-1).publishReview,true);
    assert.equal(posts.at(-1).quoteFirstName,'Sunshine');
    assert.equal(await consent.isChecked(),false);
    await button('Submit privately').press('Enter');
    await button('Edit my review').waitFor();
    assert.equal(posts.at(-1).quotePermission,'none');
    assert.equal(posts.at(-1).quoteFirstName,'');
    assert.equal(new Set(posts.filter(p => p.eventType === 'review').map(p => p.reviewId)).size,1);
    assert.doesNotMatch(JSON.stringify(posts), /Samantha|PrivateSurname|EditedSurname/);
    const beforeReset = posts.length;
    await page.evaluate(() => sessionStorage.setItem('final-exam-result:v1','saved results'));
    await page.getByRole('button',{name:/Reset Progress/}).press('Enter');
    await page.getByRole('dialog').getByRole('button',{name:'Reset Progress'}).press('Enter');
    await page.locator('.gate-hint').waitFor();
    assert.equal(await page.evaluate(() => sessionStorage.getItem('final-exam-result:v1')),null);
    assert.equal(await page.evaluate(() => localStorage.getItem('final-exam')),null);
    assert.equal(posts.length,beforeReset);
    assert.deepEqual(errors,[]);
    console.log('PASS', width, 'privacy links, contact, feedback retry, reset, local certificate, private review, publication and withdrawal');
  } finally {
    await context.close();
  }
}

(async () => {
  const browser = await chromium.launch({channel:'chrome', headless:true});
  try {
    for (const width of [1440,390,320]) await check(browser,width);
  } finally { await browser.close(); }
})().catch(e => {console.error(e); process.exitCode = 1;});
