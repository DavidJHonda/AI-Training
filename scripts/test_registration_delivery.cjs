// Run against scripts/serve-site.py. No registrations or email leave this test.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const {EventEmitter, once} = require('node:events');
const base = process.env.BASE_URL || 'http://127.0.0.1:8796';
const key = 'llm-signup-pending';

async function check(browser, dialog, width) {
  const context = await browser.newContext({viewport:{width, height:850}, reducedMotion:'reduce'});
  const page = await context.newPage();
  const requests = [];
  let dedupReady = false, capabilityChecks = 0;
  const intercepted = new EventEmitter();
  page.setDefaultTimeout(10000);
  await page.clock.install();
  await context.route('**/*', route => {
    const req = route.request();
    if (req.url().endsWith('?action=enrollment_status')) {
      capabilityChecks++;
      return route.fulfill({status:200, body:dedupReady ? 'enrollment-dedup-ready' : 'error',
        headers:{'access-control-allow-origin':'*'}});
    }
    if (!['GET', 'HEAD'].includes(req.method())) {
      // Hold the response until the main course is visible.
      requests.push({route, url:req.frame().url(), data:req.postDataJSON()});
      intercepted.emit('post');
      return;
    }
    if (/script\.google|googleusercontent|\.mp4|fonts\.|_vercel/.test(req.url())) return route.abort();
    return route.continue();
  });
  const enter = async () => {
    await page.goto(base + (dialog ? '/landing.html' : '/course'));
    if (dialog) await page.getByRole('link', {name:'Start the Course', exact:true}).first().click();
    const form = dialog ? page.frameLocator('.start-dialog iframe') : page;
    await form.getByRole('textbox', {name:'First name or nickname'}).fill('Sample');
    await form.getByRole('combobox', {name:'Country'}).fill('Canada');
    await form.getByRole('option', {name:'Canada', exact:true}).click();
    await form.getByRole('button', {name:/Let’s go/}).press('Enter');
    await page.waitForURL(base + '/course');
    await page.locator('.course-header').waitFor();
  };
  const waitForSignup = () => once(intercepted, 'post', {signal:AbortSignal.timeout(15000)});
  const pending = () => page.evaluate(k => JSON.parse(localStorage.getItem(k)), key);
  const confirmed = () => page.waitForFunction(k => !localStorage.getItem(k), key);
  const acknowledge = item => item.route.fulfill({status:200, body:'ok', headers:{'access-control-allow-origin':'*'}});
  try {
    await Promise.all([waitForSignup(), enter()]);
    assert.deepEqual(requests.map(r => r.url), [base + '/course']);
    assert.equal(capabilityChecks, 0);
    const first = requests[0];
    const id = (await pending()).studentId;
    assert.ok(id);
    assert.deepEqual(first.data, {eventType:'enrollment',registrationVersion:2,studentId:id,firstName:'Sample',country:'Canada'});
    if (dialog) {
      await first.route.fulfill({status:503,body:'error',headers:{'access-control-allow-origin':'*'}});
      await page.reload();
      await page.locator('.course-header').waitFor();
      assert.equal(requests.length, 1, 'no immediate retry on reload');
      await page.clock.fastForward(21000);
      await page.waitForLoadState('networkidle');
      assert.equal(capabilityChecks, 1);
      assert.equal(requests.length, 1, 'an older server cannot safely accept a retry');
      assert.equal((await pending()).studentId, id);
      dedupReady = true;
      await page.reload();
      await page.locator('.course-header').waitFor();
      await Promise.all([waitForSignup(),page.clock.fastForward(21000)]);
      assert.equal(requests.length, 2);
      assert.deepEqual(requests[1].data, first.data);
      await acknowledge(requests[1]);
    } else {
      await acknowledge(first);
    }
    await confirmed();
    const count = requests.length;
    await page.reload();
    await page.locator('.course-header').waitFor();
    await page.clock.fastForward(65000);
    assert.equal(requests.length, count, 'a confirmed signup stays confirmed');

    // Loading a certificate, a sample, or the embedded form must not send the queue.
    await page.evaluate(([k,v]) => localStorage.setItem(k, JSON.stringify(v)), [key, first.data]);
    for (const path of ['/?print=certificate', '/course/whats-an-llm']) {
      await page.goto(base + path);
      await page.waitForLoadState('networkidle');
      assert.equal(requests.length, count);
    }
    await page.goto(base + '/course?enroll=1');
    await page.getByRole('textbox',{name:'First name or nickname'}).waitFor();
    assert.equal(requests.length, count);

    // A delayed acknowledgement must not delete another student's queue.
    dedupReady = true;
    const old = {...first.data, email:'retired@example.test', lastName:'Retired'};
    await page.evaluate(([k,v]) => localStorage.setItem(k,JSON.stringify(v)),[key,old]);
    await Promise.all([waitForSignup(), page.goto(base + '/course')]);
    assert.deepEqual(requests[count].data, first.data);
    const next = {...first.data, studentId:'a-new-id'};
    await page.evaluate(([k,v]) => localStorage.setItem(k,JSON.stringify(v)),[key,next]);
    await acknowledge(requests[count]);
    await page.waitForLoadState('networkidle');
    assert.deepEqual(await pending(), next);
    console.log('PASS:', width, dialog ? 'landing dialog and delayed retry' : 'direct entry', 'confirmation, reload, old queues and stale replies');
  } finally { await context.close(); }
}

(async () => {
  const browser = await chromium.launch({channel:'chrome', headless:true});
  try {
    for (const width of [1440,390]) {
      await check(browser,true,width);
      await check(browser,false,width);
    }
  } finally { await browser.close(); }
})().catch(e => {console.error(e);process.exitCode=1;});
