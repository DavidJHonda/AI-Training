# Course landing page plan

Last updated: November 5, 2026

Status: landing page and course entry flow implemented for release. The lesson source remains in `index.html`; production URLs are served through `vercel.json` rewrites.

## Deferred ideas

Revisit the [landing page ideas for newsletter visitors](newsletter-ideas.md) after more course video work. These are proposals for discussion.

## Current implementation

- `/` serves `index.html`, matching Vercel's filesystem precedence. An early visitor check redirects recognized returning learners (a saved `llm-user-name`) to `/course` and new visitors or browsers with unavailable storage to `/landing.html`. It uses history replacement, preserves query strings and fragments, and leaves print/review URLs alone. The local server follows the same entry path.
- The landing page uses `landing.css`: a two-column introduction with Luke and Nate, five benefits, a real lesson illustration, group-learning banner, certificate invitation, and eight collapsed FAQs. Reviews are not displayed in the current compact design. On phones the five benefits stack, explanatory copy is at least 16px, and the lesson diagram has a real-text three-step alternative. The canonical diagram image remains on desktop and in print.
- `/landing.html` always shows the introduction, including for returning learners. The course logo and “About the Course” footer link use this explicit URL, so learners can revisit it without a redirect loop.
- `/course` serves the existing course application. Existing storage keys and schemas are unchanged.
- `/course/whats-an-llm` renders the real What’s an LLM? lesson in the full course shell, including the header, section tabs, lesson map, mobile navigation, and footer. Video, image enlargement, and the Build a Story LAB remain usable. Its ChatGPT link opens in a new tab; preview checkmarks are temporary and do not read or change saved LAB progress. The older `/course/why-learn-ai` bookmark still previews Why Learn AI?. Navigation, completion, and footer controls open a Start the Course invitation; they do not switch lessons or submit feedback. Guest visits do not change the learner’s saved course position or completion record.
- Start buttons on the landing page and sample use `start-course.js` to open an accessible native dialog. It embeds the actual course entry form, so country validation and enrollment delivery remain in one implementation. `entry-flow.css` styles the entry dialog, compact standalone entry, and sample invitation. The embedded form follows the outer page’s phone state rather than the iframe width. Its measured content height lets the outer dialog scroll on phones, with a reachable Close control and country menu; desktop geometry is preserved.
- Recognized learners can go directly into the course from the landing page. Starting from the sample always shows the name-and-country form, prefilling saved details when available. Confirming unchanged details does not send another enrollment. New learners enter Welcome; returning learners keep their saved lesson and progress.
- `/index.html`, root `?print=` links, and root `?review=closing-boards` links still serve the course. Asset URLs resolve from the site root.
- The sample link reads “Try a lesson: How AI builds an answer” and opens What’s an LLM?. The shared entry form explains that progress stays in the same browser and device. The group FAQ explains how to begin a session.
- The saved creator illustration is used without an inactive play button. The introduction video remains a future addition; `intro-video-script.md` contains the recording draft and capture notes.
- The public group directory includes a short starting guide and expandable course sections. It reads the shared activity catalog in course lesson order, with discussion and activity links kept separate.
- Existing search-engine noindex settings are preserved.

## Local evaluation

From the repository root, run `python3 scripts/serve-site.py --port 8878`, then open <http://127.0.0.1:8878/>. This server reads the same exact URL rewrite rules as Vercel. A generic static server does not implement the new URLs.

Opening `landing.html` directly from Finder also loads the styles and images. In file previews, Start opens the course document directly and Try a Lesson uses `index.html?sample=whats-an-llm`; the hosted site and local server retain the dialog and clean URLs.

The earlier `preview.html`, `sample.html`, and `entry.html` files are design drafts; edit the root-level production files for the current implementation. Localhost browser storage is separate from the public site’s storage.

## Verification

- New-learner dialog: required fields, valid country selection, and entry into Welcome passed on an isolated local server that intercepted enrollment POSTs.
- What’s an LLM? sample update: verified the landing link, temporary LAB checkmarks and reload reset, ChatGPT opening separately, and completion invitation in the browser. `node scripts/test-entry-routing.cjs` covers new and legacy routes, local-file links, and saved LAB progress isolation.
- Returning learner: seeded a saved Tokens lesson with two completed lessons, visited the sample, then entered `/course`; the saved progress record remained byte-for-byte unchanged and no enrollment was sent.
- Guest sample: renders the full course layout without enrollment, opens the video, and runs the activity selection. Section and lesson navigation, completion, and Reset Progress open the invitation. Its Start link opens the entry form. Tested with seeded returning-learner data: saved progress remained byte-for-byte unchanged and no enrollment was sent.
- Dialog: mobile layout and Escape from inside the embedded form verified; focus returns to the Start link.
- Legacy print URL, route compatibility, script syntax, and whitespace checks passed.
- `design-check.sh` reports the same two pre-existing baseline mismatches as before these changes: two off-allowlist fonts and five em dashes versus an expected six. No new mismatch was introduced.

## Purpose

Give a new visitor a clear reason to begin Be Smarter Than the Tool. The page should work for students arriving from a newsletter, a shared link, or a YouTube video, as well as teachers and club leaders considering the course for a group.

Start with the existing course entry page as the design and content foundation. Preserve its clarity, student voice, branding, and straightforward invitation to start.

## What makes the course different

- Built by high school students, for high school students. Nate and Luke started an AI club at their high school.
- Goes beyond prompting: how AI works, when to trust it, how to think for yourself, and what AI means for school, work, and the future.
- Builds understanding and confidence through clear explanations, practical examples, and opportunities to try things.
- Free and self-paced, with no prior AI knowledge required.
- Students can watch a lesson or read it. Videos are an alternative to reading the lesson, not an additional requirement.
- TRY ITs and LABs let students put ideas into practice. Optional group exercises support clubs and classes.
- No email address or account required. The current entry flow asks for a first name or nickname and country.

Describe these strengths positively. Do not claim this is the best or only course of its kind, or broadly criticize other courses.

## Working page outline

This is the proposed structure for the eventual build, not a finished design.

1. **Course introduction.** Keep the course name, student-built positioning, a clear description of its purpose, and a prominent “Start the course” button.
2. **Nate and Luke's short introduction video.** Let each introduce himself. Explain the questions that inspired the course and what students can expect. Working script: [intro-video-script.md](intro-video-script.md).
3. **What students will gain.** Use the current entry page's five benefits as the starting point: Get Results, Get Smart, Get Wise, Get Prepared, and Get Ahead. Refine wording to emphasize understanding, judgment, confidence, and preparing for the future.
4. **How to use the course.** Watch or read, then try things. Learn at your own pace. Mention group exercises for clubs and classes without making individual learners feel they need a group. A computer works best for hands-on labs.
5. **Certificate.** Retain the current sample certificate and explain that passing the final exam earns a certificate of completion.
6. **Start or return.** Offer a clear route into the course and make returning to saved work easy. Keep any enrollment information minimal.

A future “For Teachers” area or workbook remains a separate, later idea. It is not a requirement for this landing page.

## Entry flow and saved progress

Agreed direction: a public landing page separate from the course application. Clicking “Start the course” takes the learner to the course at a different URL on the same site.

One proposed implementation is a public `index.html` landing page with the existing course moved to `course.html`. Final filenames and routing are still to be selected. `Landing-Page` is the planning directory; it does not establish the eventual public URL.

The current application and its entry screen both live in `index.html`. Its learner information and progress use browser local storage. During the build:

- Keep the course on the same origin, including protocol and hostname, and preserve existing storage keys and stored-data formats.
- Returning learners should retain their saved progress in the same browser/profile and device, assuming their browser data remains available.
- Starting from the landing page must not reset enrollment, lesson progress, exercise state, or final-exam records.
- Provide a clear return/continue route for existing learners.
- Decide where the current first-name-or-nickname and country form belongs. Avoid making existing learners enroll again.
- Check existing bookmarks, lesson links, print links, group-exercise return links, asset paths, and download links before moving the application.
- Verify progress with a populated browser profile as well as a fresh visitor. Local `file://` tests are not enough to establish same-origin behavior on the published site.

This plan preserves the current local saved-progress approach. It does not add accounts, email collection, or cross-device synchronization.

## Launch context

We discussed direct outreach to relevant newsletters, sharing lesson videos on YouTube, and letting early use build awareness. The landing page should give those visitors a useful introduction and a simple path to start. Distribution partnerships can be explored separately; they are not a prerequisite for building this page.

## Decisions still open

- Final page copy and visual layout, based on the current entry page.
- Final landing-page and course URLs, including compatibility with existing links.
- Exact placement of the enrollment form and returning-learner controls.
- Final introduction script, recorded video, captions, and hosting.
- Whether to add student feedback or testimonials later. Do not add old course reviews automatically.

## When we are ready to build

Re-read this plan and inspect the current entry page before implementation. Finalize the copy and entry flow, build the separate page, and verify navigation and progress preservation before publishing. No page build or deployment has been requested as part of creating this planning directory.

## Saved illustration

The previous Welcome illustration of Nate and Luke is preserved as [nate-and-luke-building-the-course.jpg](nate-and-luke-building-the-course.jpg) for the public rollout. Welcome now uses a people-free workspace. See [illustration-notes.md](illustration-notes.md) for the preservation record and replacement prompt.
