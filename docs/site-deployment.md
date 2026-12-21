# Publishing the course on Vercel

Vercel runs `node scripts/build-site.cjs` and serves only `course-dist/`. This folder is regenerated on every build and ignored by Git. Edit the source files in the repository. Never store original work in the output folder.

The build copies site entry points and their dependencies, group activities, downloads, icons and artwork. Each course video referenced in `index.html` must have a matching `.en.vtt` track. The build also keeps destinations for historical redirects, including the Where AI Lives preview and the lesson text and images linked from older URLs.

For new root scripts, styles, downloads or asset types, update the public file list in `scripts/build-site.cjs`. Keep production notes, original recordings, Apps Script, audits and test output outside the generated site.

## Check a release

From the repository root, run the following with Node 20 or later and Python 3. Stage any new source assets first so the Git check can see them.

```sh
node scripts/build-site.cjs
node scripts/test_site_build.cjs
python3 scripts/serve-site.py --built --port 8796
```

The server uses the same rewrites and static headers as the site. The file check validates redirect destinations. Test actual HTTP redirects on Vercel.

In another terminal with Chrome and Playwright available, run the browser checks against the generated output.

```sh
export BASE_URL=http://127.0.0.1:8796
node scripts/test_course_screen_reader.cjs
node scripts/test_pre_course_phone.cjs
node scripts/test_phone_usability.cjs
node scripts/test_student_privacy.cjs
node scripts/test_registration_delivery.cjs
```

After deployment, confirm the course, privacy page, a video and a download work on the public domain. A development path such as `/previews/pace-of-change-opening/opening-review.mp4` should return HTTP 404. Existing deployment URLs can still serve earlier output while Vercel retains those deployments. The [Vercel storage guide](https://vercel.com/docs/deployment-storage/optimize) explains how to check stored usage.

## Checking registration without creating live records

The embedded entry form saves the signup in the browser. The course page sends it after navigation. If the response is lost, the client retries with the same student ID. Apps Script checks that ID under the write lock and acknowledges an existing registration without appending another row. Registration and completion totals appear in the [daily report](lesson-feedback.md).

Run `node scripts/test_country_registration.cjs` for the in-memory Apps Script checks. The browser delivery test above intercepts all submissions. Both tests leave Course Users untouched.

Publish `google-apps-script.gs` as a new version of the existing web app. Keep its URL and permissions. No migration or record cleanup is needed. To confirm that the deployment includes the duplicate check, open the course's `SIGNUP_ENDPOINT` with `?action=enrollment_status`. It should return `enrollment-dedup-ready` without reading or writing the sheet. Until the server returns that marker, the browser holds unconfirmed signups for a later visit instead of resending them to a server that might duplicate the row.
