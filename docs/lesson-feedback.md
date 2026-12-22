# Daily course report and private lesson feedback

## Activate in the course owner's Google account

1. In **Course Users → Extensions → Apps Script**, replace the existing `Code.gs` with the full [course script](../google-apps-script.gs) and save. Keep registration as the first tab. Only the course team should have access to the workbook, including the new feedback tab.
2. Select **installDailyCourseReport** in the editor, click **Run** once, and review Google's authorization prompt. It uses Sheets, email and time triggers. Confirm that **Lesson Feedback** appears at the end of the workbook and **Triggers** shows one time-driven **sendDailyCourseReport**. Running setup twice as the same owner keeps the existing trigger. Setup sends no email and changes no student rows.
3. Under **Deploy → Manage deployments**, edit the existing course web app, choose **New version**, and deploy. Keep the same URL, execution identity and access. No migration or cleanup is needed. Never run either migration for this release.
4. Open the [read-only deployment check](https://script.google.com/macros/s/AKfycbzk24DQcbSZ-QKgwCk_g8wQbtuQaTDgs0c31Gg8cD3oKOYp4_S4SWoIOAk3kjIerhbV/exec?action=report_status). Expect `daily-report-v1`. This verifies the deployed code only. Check the trigger separately because it runs the saved editor code. Publish the updated privacy page with the rollout.
5. To verify delivery immediately, run **sendDailyCourseReport** once. It sends the previous day's actual aggregate report to the course inbox and counts as that day's send. Otherwise check the inbox and **Executions** after the next scheduled run.

The [Google clock trigger](https://developers.google.com/apps-script/reference/script/clock-trigger-builder) targets 8 a.m. in America/Chicago, approximately 15 minutes either side. Only the owner should install it. A successful send records the report date. A failed send can be retried that day from the editor. If a run fails after Google accepts mail, check the inbox before retrying. No web request can trigger a report. To stop delivery, remove the owner's report trigger.

## What the report counts

Both periods end at the start of today in Central time. The email shows yesterday and cumulative totals through yesterday. Repeated IDs count once on their earliest recorded date. Rows missing an ID or a usable timestamp are excluded. The report does not rewrite any records.

- Registrations count browser-generated student IDs. A new browser may generate another ID. The top five countries and country count use recognized registration countries.
- Completions count completion IDs recorded when students make certificates. The passing average uses scores from 80 through 100.
- Reviews use original submission dates and current ratings of one through five, including private ratings.
- Lesson feedback counts saved report IDs. The email links to the private tab. Student names, IDs, comments and individual records stay out of the report. Previously emailed feedback stays in the mailbox.

## Feedback and contact

Lesson Feedback saves the submission time, a report ID, lesson ID, lesson title, message and a receipt used to recognize retries. It does not request a student email, associate a registration ID or save the browser rate-limit ID in the sheet. Existing emailed receipts are honored during rollout. The request size limit, honeypot and best-effort limit of five new submissions per browser ID per hour remain. The old 50-message daily email cap is gone. Contact Us continues to send immediately under its [existing limits](contact-form.md).

The browser checks `feedback_status` before sending and waits for `feedback-ok`. A failed response preserves the draft on the same lesson. Retrying the unchanged message reuses its ID. The script checks for a prior receipt under the same lock as the append. Reusing the ID for different content fails.

## Controlled verification

Run these from the repository root. The local surge test uses only a new temporary workbook with synthetic rows. The spreadsheet library is installed under ignored temporary files and is never shipped to students.

```sh
node scripts/test_daily_report.cjs
node scripts/test-lesson-feedback.cjs
node scripts/test-contact.cjs
npm install --prefix tmp/course-surge --ignore-scripts xlsx@0.18.5
NODE_PATH=./tmp/course-surge/node_modules node scripts/test_course_surge.cjs
node scripts/build-surge-test.cjs
```

Eight concurrent workers submit each of four event types twice for 48 synthetic students. The test reopens the file and checks all 192 distinct records, including their IDs, after 384 requests. It simulates Apps Script locks locally. Google execution limits and latency require a separate hosted check.

For the Google check, use a **new, blank** Google Sheet named **Course Surge Test**. Paste only the generated `tmp/CourseSurgeTest.gs` into that spreadsheet's Apps Script editor. Save and run **runCourseSurgeTest** once to initialize the test tabs. Reload the spreadsheet and choose **Surge test → Start 32 test submissions**. Leave the dialog open until the results appear. Do not deploy or schedule this test. It checks the workbook name, initial emptiness and bound ID, and has no mail or migration code. It submits 32 synthetic calls in four groups of eight using [Google's asynchronous script runner](https://developers.google.com/apps-script/guides/html/communication). Look for PASS, the observed peak overlap and elapsed time, plus four unique rows on each tab. This exercises Google writes and locking. It does not measure public web app startup or guarantee capacity for a newsletter campaign.

### Google-hosted result, December 21, 2026

**Passed in 41.5 seconds**, including the final readback. Each wave submitted one synthetic student's registration, completion, lesson feedback and review twice. All 32 calls returned successfully. The test found four distinct IDs on each of the four tabs, for 16 records total. Eight Apps Script calls overlapped at peak, including time waiting for locks. The test used a separate workbook and did not send email or access live student records.
