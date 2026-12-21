# Student privacy rollout

Update the existing Apps Script web app first. The previous handler expects both certificate names and rejects a completion without a last name. The updated handler accepts both versions and never writes a certificate last name.

## Update Google Apps Script

1. Open **Course Users** in the course Google account. Choose **Extensions → Apps Script** and open the existing web app handler, usually `Code.gs`.
2. Replace that handler with the entire contents of [google-apps-script.gs](../google-apps-script.gs) and save. Keep the same project, spreadsheet and web app. Avoid making a second copy of the handler in another script tab.
3. Choose **Deploy → Manage deployments**. Select the active web app whose URL matches the course endpoint below, click the edit pencil, choose **New version**, and click **Deploy**. Keep the existing execution and access settings. See [Google’s deployment guide](https://developers.google.com/apps-script/concepts/deployments).
4. Open the [read-only privacy status check](https://script.google.com/macros/s/AKfycbzk24DQcbSZ-QKgwCk_g8wQbtuQaTDgs0c31Gg8cD3oKOYp4_S4SWoIOAk3kjIerhbV/exec?action=privacy_status) in a private browser window. It should return exactly `privacy-ready`. This request reads no student records, creates no rows and sends no email. If you get a sign-in prompt or another response, check the active deployment, version and access settings before releasing the website.

**Leave all existing student rows and historical emails alone.** Follow the [daily report setup](lesson-feedback.md) to install the reporting trigger and create the private feedback tab. Do not run `migrateEnrollmentSheet` or `migrateCompletionSheet`.

## Release the website

- Confirm the course team controls access to the spreadsheet, backups and notification mailbox. Check sharing and forwarding separately. Verify the statement about no sales or targeted advertising against actual operating practices. These settings and off-site practices are outside the repository.
- After the status check passes, publish the website changes together, including `privacy.html` and the `/privacy` rewrite in `vercel.json`. The course and contact URLs for the web app are unchanged.
- Check the public Student Privacy link on the introduction and enrollment screens. Open a sample review draft to verify that publication starts unchecked. A production submission would create a real record. Use the local test below for submission checks instead.

## What changes for new activity

- The daily email summarizes activity without individual registration or completion notices. Lesson Feedback stores private messages in the spreadsheet. Contact Us still sends immediately by email.
- The course reports completion when a passing student first makes a certificate. Registration nickname, country, score, timestamp, version and IDs remain in the sheet. The existing **Last Name** column stays blank on new rows. A duplicate completion ID leaves the original row untouched. On very old sheets without Country the next new record adds a Country header at the right edge.
- Earlier versions may still transmit certificate fields from open tabs. The new handler ignores them and uses the enrollment nickname for old requests, or “Student” when unavailable. The new website rebuilds queued completion requests without certificate names.
- Existing reviews retain their prior visibility. New submissions and edits require an explicit checked box to publish text with a name. Older forms without that signal submit privately. Resubmitting unchecked withdraws a public review. All submitted stars still count toward the average.
- The course team handles requests to remove information through Contact Us or the course inbox. Confirm the correct record privately before making any change. A nickname alone may match multiple people. Include relevant sheet records, backups and notification emails in the review. Reset Progress affects the current browser only.

## Local verification

With Playwright available to Node, Chrome installed and `python3 scripts/serve-site.py --port 8796` running in a second terminal, run the following from the repository root.

```sh
node scripts/test_daily_report.cjs
node scripts/test-lesson-feedback.cjs
node scripts/test_country_registration.cjs
node scripts/test_completion_country.cjs
node scripts/test_course_reviews.cjs
node scripts/test_review_loading_failures.cjs
node scripts/test_student_privacy.cjs
```

The Apps Script tests use in-memory services. The browser walkthrough intercepts submissions and exercises privacy links, contact, certificate edits, opt-in and withdrawal at 1440, 390 and 320 pixels.
