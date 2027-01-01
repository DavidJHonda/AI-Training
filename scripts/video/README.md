# Shared video workflow

Start here for each video task.
Read the task-specific reference below; do not load every technical recipe for a
routine edit. User instructions and already-approved plans take precedence.

## Choose the production method first

Use the current lesson and the approved plan. Identify whether this is a new
production or a repair before selecting a tool. A change to one lesson does
not by itself change the rules for the next.

| Work requested | Starting point | What stays in scope |
|---|---|---|
| Original animation or substantial revision | [Google AI Studio narration](EDIT-SPEC.md#google-ai-studio-narration) and [production recipe](TECHNICAL-RECIPES.md#animated-lesson-production) | Approve the full script, record one voice throughout, then time the animation to the recording. |
| NotebookLM lesson or hybrid edit | [Preparation](PREPARATION.md) for a new roll, then [Narration Review](NARRATION-REVIEW.md) | Choose the strongest teaching and visuals independently. Apply board rules to actual boards and animation rules to original scenes. |
| Narrow repair or board retrofit | [Scope](EDIT-SPEC.md#1-scope-full-production-or-narrow-repair) and [retrofit playbook](RETROFIT-PLAYBOOK.md) | Preserve everything outside the approved fix, including the existing ending. |
| Install an approved export | [Local shipping](#local-shipping-and-batch-deployment-owner-rule-2026-09-29) | Verify and install that exact movie and its matching captions. Skip generation and editing. |

The installed [What’s an LLM?](../../course-assets/whats-an-llm/whats-an-llm.mp4)
sets the approved animation style, including illustration, expressive
typography, texture, color and pacing. **Let the narration explain. Let
the animation make the idea memorable.** For an existing lesson, start
with its published video and original project. Keep successful scenes
and apply agreed fixes selectively. Follow the
[brand and visual variety standard](EDIT-SPEC.md#brand-and-visual-variety)
when choosing how to demonstrate each lesson. Give students time to think,
leave background music out of new productions and use the shared silent
outro once. Preserve existing audio in a visual-only repair.

Use the [slim course footer](EDIT-SPEC.md#slim-course-footer) for new videos
and branding revisions. Older reference videos show the previous header.
A full-screen animation may omit the footer when it helps students see the
example more clearly.

For remaining **Work With AI** videos, follow the
[Where AI Works Best visual reference](EDIT-SPEC.md#work-with-ai-visual-reference)
alongside the original *Start Smarter* animations. Use the 2:18 version that
opens directly on the lesson’s central idea.

## Which instructions to read

| Task | Read after this page |
|---|---|
| Prepare Markdown, prompt, or upload bundle | [Preparation guide](PREPARATION.md) |
| Stage a lesson's uploads in one folder | `sync_gemini_notebook.py` builds `gemini-notebook/<slug>/` from `gemini-notebook/upload-sets.json` |
| Evaluate narration or compare generations | [Narration Review](NARRATION-REVIEW.md) |
| Build or repair a video | [Edit Spec](EDIT-SPEC.md) |
| Improve learning with supporting scenes and timed illustrations | [Learning Illustration Pass](LEARNING-ILLUSTRATION-PASS.md), plus Edit Spec sections 8–8d |
| Replace course-board visuals | [Board Retrofit](RETROFIT-PLAYBOOK.md), plus Edit Spec |
| Diagnose rendering, timing, or audio seams | Relevant section of [Technical Recipes](TECHNICAL-RECIPES.md) |
| Ship an approved candidate locally | Ship checklist and local shipping rules below |
| Publish a batch to Vercel | Batch deployment rules below |

When a standing decision changes, update the owning section, its implementation
and tests together. Link to that section from the checklist. Historical scripts,
dated reviews, generated upload instructions and old lesson kits document their
own builds. Check them against current rules before reuse.

Run the [workflow tests](TECHNICAL-RECIPES.md#setup-once-per-machine)
when changing the shared tools or rules. They cover the render modes, prep
checks and current filename conventions.

Edit Spec owns scope and visual/audio treatment. Narration Review owns teaching
verdicts. The Preparation guide owns generation materials. Technical recipes explain
implementation; old example paths, timings, and treatments do not override these
current rules. A lesson-specific kit supplies that lesson's details, not a second
set of global production rules.

The [single-region recipe for a supporting still](TECHNICAL-RECIPES.md#single-region-illustration)
is the reference named in `ken_burns_path.py`. Check filename verification
after shared renderer changes. Historical cleanup receipts depend on exact
copies of a few rendering tools, including that file.

## Standard outro for all new course videos

Finish each new video with the [approved navy end card](assets/course-outro.png).
After the final teaching point, dissolve into the card over 0.30 seconds and
hold it in silence for three seconds. Keep the URL on the card and leave the
branding strip off it. This applies to animations, NotebookLM edits and
activities, including those without a closing board. See [Edit Spec §7](EDIT-SPEC.md#7-the-standard-close).

The default production mode of `editspec_build.Build.render()` adds it
automatically. For an existing edit, use the [repair modes](TECHNICAL-RECIPES.md#course-outro)
to avoid a second outro. For a custom renderer,
use [the shared outro helper](TECHNICAL-RECIPES.md#course-outro) once in the
final encode. Preserve a compliant ending during repairs. Leave previously
finished videos alone unless an update is requested.

## Current files and status

- `index.html` is the current lesson content authority. `LESSON_VIDEOS` identifies
  the standard videos offered by the course; verify the entry rather than inferring
  status from filenames. Internal lesson IDs remain stable; source slugs and asset
  folder names follow the current lesson title. See `Prompts/README.md` for retitles.
- Current boards and illustrations are canonical JPGs in `course-assets/<lesson>/`.
  When showing an actual board, use the referenced asset at its original proportions.
  An original animated explanation may teach the same idea in motion.
- Current upload text lives in `lessons/`. Editable generation prompts, upload variants,
  and lesson prep notes live in `gemini-notebook/<lesson>/`; its registry is
  `gemini-notebook/upload-sets.json`. Only upload copies, generated lesson READMEs,
  and sync metadata are derived. Shared prep rules and section kits live here in
  `scripts/video/`. Raw generations use the registry’s `save_as` in `Prompts/` or the next unused suffix.
- Use `Prompts/<lesson>-vN.mp4` for NotebookLM edits. Keep original animation
  projects and versioned previews in `output/<slug>-animated/`. Retain editable
  sources and record which export was approved. Give every revision a new name.
- Install the approved web MP4 and same-stem English `.en.vtt` together in
  `course-assets/<lesson>/`. The player uses that sidecar for captions and the
  transcript, even when the MP4 has an embedded track.
- Retained `video-audit/<slug>-repair-<date>/REVIEW.md` records support active work.
  An old review is not evidence that a newer file passed.
- `board_spans.py` measures when each course board is on screen in a finished
  video (ORB feature match against the lesson's JPGs every 0.5 s, sequential decode,
  survives zooms and pans): `.video-venv/bin/python scripts/video/board_spans.py
  course-assets/<slug>/<slug>.mp4 course-assets/<slug> <review-dir>` writes
  `board-spans.txt`. Added 2026-09-25 for the Start Smarter live reviews; a span
  is judged under Edit Spec 8b (walking the board is free, narration past it is not).
- `ring_stroke.py` measures the on-screen stroke width of every highlight ring in a
  finished video (colour-threshold the eight Edit Spec section 5 tokens, keep the
  hollow rectangles, median run length across the four sides every 0.5 s):
  `.video-venv/bin/python scripts/video/ring_stroke.py course-assets/<slug>/<slug>.mp4
  <review-dir>` writes `ring-stroke.txt` (per-sample rows, histogram, per-run
  summary) and 4x crops of the thinnest and thickest ring found. Widths are solid
  pixels at the default threshold; the anti-aliased edge adds about half a pixel.
  Calibrated 2026-09-26 on What Is AI? (20260926ship2, the fixed-4 px reference
  reads 4.0). Added for the Work With AI live review; the target is Edit Spec
  section 5's fixed 4 px at 720p.
- David maintains the [Video Tracker](https://docs.google.com/spreadsheets/d/16RXfX9awLA8Idu83OBN97bCrMiTzyEOFO4MBpvPWXO8/edit).
  It governs workflow status; do not draft or post tracker rows. If unavailable,
  state that limitation and use verified local artifacts without inventing status.
- `ai-brain-break.mp4` is an activity inside Layers, not a standard lesson overview; it and its seven cards live in `course-assets/ai-brain-break/`.
  Its deliberately false claims support a debunking exercise; it is exempt from
  the lesson closing board and standard source bundle. The branded outro still
  applies to a new production of this activity.

## Workflow

**Review shared decisions before detailed edits.** For a course or section
review, start with the course-wide guidelines, then decide what students
should see or do across the section. Apply those decisions when reviewing
individual lessons. Choose the demonstration before fine-tuning narration,
transitions and timing. Reuse decisions already made and keep narrow repairs
within their agreed scope.

For each lesson, use the [five creative review questions](EDIT-SPEC.md#five-questions-for-every-video)
to choose the approach and name the moment students should remember. Before approving
a section, compare the videos using the
[section contact sheet](EDIT-SPEC.md#visual-variety-across-a-section).
Use [the frame audit tool](frames.py) to sample each candidate, then group
selected frames by lesson. Keep timestamps and a key to the source videos
so you can revisit any scene with its narration.

1. **Confirm the task and sources.** Read the current lesson, identify the exact
   candidate/source files, and check the latest relevant review. Distinguish a
   full production pass from a narrow repair; see Edit Spec section 1.
2. **Prepare only what is needed.** For a NotebookLM generation, use current Markdown, selected
   JPGs, and a self-contained prompt. Complete the
   [lesson-arc pass](PREPARATION.md#prepare-the-lesson-arc): progression,
   essential bridges, diagram relationships, and distinct overview/detail roles.
   For new videos and substantial revisions, follow the
   [Google AI Studio workflow](EDIT-SPEC.md#google-ai-studio-narration).
   Draft the entire narration from the lesson and agreed changes. Keep
   scene directions and sound cues separate from the spoken script.
   Follow the [scene design guidelines](EDIT-SPEC.md#brand-and-visual-variety).
   Name the image, question or action students should remember. If the scene
   uses a board or interface, identify what students need to inspect there.
   Use the [visual storytelling guide](EDIT-SPEC.md#visual-storytelling)
   to choose what to demonstrate, what to illustrate and what needs words.
   Describe what students should notice and when they can predict the result.
   Identify any exact wording or comparisons students need to study using
   the [teaching clarity standard](EDIT-SPEC.md#teaching-clarity).
   For an existing-video repair, do not regenerate
   materials or reroll solely because a visual needs fixing.
3. **Evaluate the teaching.** Use KEEP / REPAIR / REROLL from Narration Review.
   Apply the [conversational narration standard](EDIT-SPEC.md#conversational-narration)
   when drafting or editing the script. Preserve useful cues and essential
   explanations when trimming repeated introductions or read-aloud lists.
   Use the [redundancy check](EDIT-SPEC.md#redundancy-and-reinforcement)
   before proposing cuts. State what each return adds for students.
   Good narration with repairable visuals is useful. Compare multiple rolls by
   teaching point, preserving the best explanations, examples, conclusions, and
   the connections that make them a coherent lesson.
   For a missing or misspoken line, follow the
   [pickup and repair rules](EDIT-SPEC.md#editing-existing-audio) for that production.
   Verify the words and audition the joins.
4. **Plan the edit.** Record source/output spans, current board paths, source hashes,
   and intended replacements. Present proposed narration cuts/grafts with exact
   words and timestamps. For animation, map each spoken beat to its action,
   reveal and reading time. For actual boards, include a highlighting and camera table
   with the evaluation: whole-card versus section highlights, full-view versus
   complete-card zoom, and any unusual treatment (Edit Spec section 1b). Propose
   pauses only where students need breathing room, including existing and target
   total gaps. Present these together as one plan for approval before the first
   build. Reuse approval already given; return only for material plan changes.
5. **Build the candidate.** Follow the chosen method above. When editing a
   NotebookLM roll, preserve engaging graphics and animations
   that support the lesson; consistent added examples are allowed. Judge their
   teaching value in motion with narration, and prefer targeted repairs over
   replacing effective scenes with stills (Edit Spec section 8). Follow Edit Spec §7 for
   the teaching close and the separate course outro. Rebuild from
   pristine sources in one assembly where available; do not stack lossy repairs.
   If only a finished video survives, disclose that source limitation.
6. **Verify and report.** Check the actual encoded candidate, not just the plan.
   Revisit the [five creative review questions](EDIT-SPEC.md#five-questions-for-every-video)
   and give a Keep, Refresh or Reconsider recommendation before owner review.
   Report completed work, remaining defects, and unperformed checks. A narrow
   repair can be ready for review without being ready to ship.
7. **Ship locally when authorized.** Approval to build is not approval to ship.
   “Ship it” means install, verify, and commit the approved video locally under
   the rules below. GitHub pushes and Vercel deployments happen only on a separate
   explicit request to publish a batch.

## Local shipping and batch deployment (owner rule, 2026-09-29)

Individual video shipping stops at a local Git commit:

1. Complete the ship checklist, then install the approved candidate at the
   canonical `course-assets/<lesson>/<lesson>.mp4` path. Install the verified
   English captions beside it as `<lesson>.en.vtt`. For the animated format
   use the approved 720p web copy and retain the 1080p master in the project.
2. Update that video's `LESSON_VIDEOS` reference, cache key, and displayed runtime
   in `index.html`. Use the encoded duration rounded to the nearest second in
   m:ss for new entries and replacements. One fresh query key covers both files
   via `captionSource`. Check the player credit (`caption`) against how the video
   was actually made. Override the NotebookLM default for original or mixed
   productions. Update stale visual descriptions (`visuals`) when needed.
   Update the installed video's SHA-256 and byte size in `course-assets/manifest.json`.
   For any approved image replacements, update every `assets` or `generated_assets`
   row that maps to the changed file. Preserve original `migration_sha256` values
   and run `python3 scripts/verify-course-assets.py --migration-hashes`.
3. Run `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`
   and `node scripts/test_site_build.cjs` from the repository root. Stage new
   release files before the build’s Git check. Verify the built movie matches
   the approved export, play the changed lesson locally and check the caption
   track, transcript, duration, credit and ending.
4. Commit only the approved release changes locally. Preserve unrelated working
   changes; do not stage an entire shared file when only one entry belongs to the
   release. Keep audit/build records locally without automatically adding them to
   the release commit.
5. Record the local commit, installed file hash, and pending deployment status in
   the review. Report **shipped locally and queued for batch deployment**. Perform
   the render-scratch cleanup below after the local commit.

Do not run `git push`, trigger Vercel, wait for a deployment, or describe the video
as live during an individual ship. Local installation does not establish what is
currently served by the public site.

When David separately requests a batch deployment, inspect all outgoing commits
and confirm the batch includes only intended release changes before pushing to
the configured GitHub/Vercel deployment workflow. A push publishes all outgoing
commits on that branch, not just the latest video's commit. Use the authorization
already given for that batch; do not ask again for the same scope. After deployment,
verify the public lesson references and served video files for every included
video, then record the deployment and report which videos are live. If deployment
or verification fails, retain the pending status and report the actual result.

## Ship checklist (editor's verification of the finished file)

Before shipping a new course video, apply the checks for its production method.
For a repair, use the scope rules in Edit Spec §1.

- Narration on the exact candidate earns KEEP under Narration Review. Watch/listen
  to the finished video end to end; do not claim completion from a transcript alone.
- Check [conversational narration](EDIT-SPEC.md#conversational-narration)
  at normal speed. Listen for natural joins and clear references. Confirm
  students have time to read, compare and think before the next idea.
- For original animation, check [brand and visual variety](EDIT-SPEC.md#brand-and-visual-variety).
  Check the [slim course footer](EDIT-SPEC.md#slim-course-footer) and any
  full-screen exceptions. Confirm that the demonstration makes the teaching
  point clear. Check any repeated layout against its purpose in nearby lessons.
  For a section review, record what the [contact sheet](EDIT-SPEC.md#visual-variety-across-a-section)
  revealed and which repeated elements help students make connections.
- Review [visual storytelling](EDIT-SPEC.md#visual-storytelling) at normal
  speed. Can students follow what changed and why? For a prediction, check
  that they can see the clues before the answer appears or is spoken.
  Check that each setting serves the example, that repeated screens earn
  their place, and that a skill heading stands out from the example on a phone.
- Check the use of screen space before and after each reveal. Center and
  enlarge single examples. With a heading, check that the example is vertically
  centered in the usable space below it. Rebalance as new material arrives and
  check the final composition on a phone with captions and player controls visible.
- Check [teaching clarity](EDIT-SPEC.md#teaching-clarity) at web size with
  narration. For revisions, compare matching passages against the published
  cut. Keep the stronger imagery and timing. Check that reusable prompts and instructions appear
  in full and stay readable long enough to copy.
- Check [numbered teaching points](EDIT-SPEC.md#number-connected-teaching-points)
  at phone size. Follow each set from its first point through any recap.
  Standalone lists can keep their own cards, colors and reveals. Across
  scenes, verify the number, yellow circle and wording travel together, clear
  of the example, captions and player controls. Show one primary count at a
  time. Use checks or bullets for supporting actions, arrows for loops and
  process diagrams, and ordinary numerals for data.
- Watch a spoken prompt at normal speed on a phone. Check that each sentence
  or meaningful phrase appears in full as the narrator starts it and earlier
  lines stay in place. Use a typing effect only when typing itself is being
  taught.
- Compare narration, visible definitions, examples and takeaway with the current
  lesson. Check animation timing and footer clearance at web size. For actual
  boards check canonical artwork, full-view openings, framing and outlines under
  [Edit Spec §§2–5](EDIT-SPEC.md#5-course-board-rings-ours-only).
- Review every appearance of people, including thumbnails and repeated scenes,
  against the [high-school audience guidance](EDIT-SPEC.md#1a-original-animated-lessons).
  Check that the action is clear without childlike faces or mascots.
- Verify a complete timed English VTT against the final mix. Check spoken words,
  meaningful cues, answer reveals and the last caption. Remove obsolete music
  cues. Verify any embedded track agrees with the sidecar.
- Kept graphics and animations support the narration without contradicting the
  lesson. Check motion, reveals, labels, and final states; added examples are
  acceptable when consistent and not misleading. The review identifies useful
  scenes retained and the specific reasons for replacements (Edit Spec section 8).
  No unlicensed/watermarked stock photographs,
  legible profanity, or inappropriate source imagery remains. Apply Edit Spec's
  stock-photo and engine-corner-mark treatment, and inspect its results.
- Check [reinforcement and the ending](EDIT-SPEC.md#redundancy-and-reinforcement).
  Listen through each cut for missing reasoning or safety guidance. Check
  that the lesson reaches one conclusion and preserves the required close.
- Play the [closing graphic](EDIT-SPEC.md#7-the-standard-close) with captions
  on at phone size. Verify that the graphic and captions match the final
  narration word for word, in order, and that both remain readable.
- For new productions, check the lesson close completes before one silent dissolve into the
  approved course outro. Verify the URL remains readable through the last
  frame, with a full three-second hold and no captions over the card.
- Declare every splice and intentional transition on the output timeline.
  Follow [Edit Spec §10](EDIT-SPEC.md#10-before-handing-over) for flagged motion.
  Run `transition_guard.py` and
  inspect boundary strips: no stale frames, clipped words, clicks, or noise-floor
  cliffs. Automated detection alone does not certify a clean transition.
- Measure edited pauses against the approved selective-pause plan and listen for
  natural pacing. No automatic one-second minimum applies.
- **Cut a pause at the silence, never at a `scenes.py` cut (2026-09-22, One More
  Thing v6).** The scene cut says where the picture may change; it does not say
  where the sentence begins, and Notebook's cuts routinely land a few frames
  after the next line has started. Two pauses in that build were split on the
  picture cut and each stranded the attack of the following word in front of the
  silence - eight frames of "Not" before the closing message, which David heard
  at 4:16, and two frames of "So" at 2:06.8, which is quieter but the same bug.
  Measure the RMS either side of every planned split and move it into the gap;
  `transition_guard.py` is a picture check and will not catch this.
- Listen to every audio graft for wording, pronunciation, cadence, levels, and
  voice continuity. List any joins still requiring David's listening review.
- Decode to verify frame counts/timing. Visual-only repairs preserve source FPS,
  duration, decoded frame count, and the copied audio stream. Audio-changing builds
  must match their planned output duration and frame count instead.
- Confirm the website's intended file path and that no unresolved issue or missing
  verification is being presented as a pass. Full shipping checks do not authorize
  unrelated changes outside an approved narrow repair.

After the candidate is installed and committed, reclaim its render scratch:

    .video-venv/bin/python scripts/video/clean_video_audit.py --only "<released-audit-folder>"
    .video-venv/bin/python scripts/video/clean_video_audit.py --only "<released-audit-folder>" --delete

Review the dry run first. Limit cleanup to authorized regenerable scratch for
this release. Keep narration sources, animation projects and other builds intact.

The cleanup tool selects `leg-*.mkv`, `*.wav`, `canvas-*.png` and
`*-live.mp4` by filename. Skip deletion if the list includes original audio
or any other required source. It checks candidates against `git ls-files`,
so the committed record (REVIEW.md, edit-manifest.json, contact sheets, transition
strips, transcripts) is never touched. Use `--skip <substr>` to spare a build still
in flight, whose legs `--render-existing` still needs.

**Why this is a ship step, not housekeeping (2026-09-21).** Nothing reclaimed this
until video-audit reached 93 GB and filled the disk mid-render: ffmpeg died with a
broken pipe, and then the harness could not write its own output, so no command
would run at all. 76 GB of it was FFV1 leg files from 85 already-shipped builds.
Legs are worth keeping only while a lesson is still being rebuilt, because
`--render-existing` reuses them; once it ships they are dead weight. Do not copy a
live video into an audit folder either - `grade_bundle.py` takes a path, so point it
at `course-assets/<slug>/<slug>.mp4` directly.

## Shipping filename convention

After approval and verification, replace the canonical unsuffixed MP4 with the
approved candidate. Verify that file and the lesson reference before removing the
superseded candidate. The website must not depend on a review-stage `-vN` path.
Do not delete raw generations when shipping; they may be needed for a later repair.

Retitling also renames raw generations, unused edits, prep files, scripts, and audit
folders. Preserve version numbers, dates, original media, and provenance. Record
old-to-new paths in a dated filename-migration ledger, update production references,
and redirect old public asset URLs. Run `scripts/verify-lesson-names.py` after a
retitle; it checks ignored video filenames as well as live paths and prep titles.

## Asset retention and safe preparation

Keep current boards in `course-assets/`, Markdown in `lessons/`, prep sources in
`gemini-notebook/<lesson>/`, original animation projects in `output/<slug>-animated/`,
and NotebookLM recordings and their edits in `Prompts/`. Do not recreate `archive/`, `illustrations/`, or
`video-audit-current/`, or retain obsolete boards solely for old video plans.
Remove superseded material only within David's authorized cleanup scope, after
checking replacements and active dependencies. Keep raw rolls until he authorizes
their removal; many are gitignored and cannot be recovered from Git.

Temporary render frames, lossless intermediates, and explicitly selected donor
snapshots may support an active edit. Record source hashes and protect those files
while needed. Do not bind donor frame numbers to a live MP4 that can be overwritten
on the next ship, or build a permanent library of rejected rolls.

Do not run `scripts/make-lesson-texts.sh` over hand-edited upload Markdown merely to
read a lesson; its ID filter can match multiple lessons. Read the page directly,
or use an isolated temporary export. Never restore tracked files as a cleanup
shortcut that could discard the user's uncommitted changes.

## Handoff

Record candidate path, source/donor paths and hashes, manifest, build and QA commands,
approved scope, tests/listening completed, remaining issues, and shipping approval
status in the active review. Distinguish candidate, shipped locally/pending batch,
and verified live; record the local commit and file hash at shipping, and public
verification only after batch deployment. Keep the user-facing update concise
and link to the reviewed deliverable.
