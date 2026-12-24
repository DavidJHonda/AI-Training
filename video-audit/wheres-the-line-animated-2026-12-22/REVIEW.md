# Where’s the Line? · v1 review

[Watch the web copy](../../output/build-your-skills-animated/wheres-the-line/Wheres-the-Line-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/wheres-the-line/Wheres-the-Line-v1.mp4) · [English captions](../../output/build-your-skills-animated/wheres-the-line/Wheres-the-Line-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/wheres-the-line/edit-manifest.json)

3:22 · 51 caption cues · 22 scenes. Shipped locally on 2026-12-22. Published and verified.

The example keeps the two hypothetical uses of AI separate from the attributed reporting and the company’s response. A single spoken word was repaired from this same take. Captions now say “predict,” “continued” and “determined.”

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/wheres-the-line/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 Ethics and responsibility · RICH
- 0:30 The business model and potential harm · TAUGHT
- 0:52 Activity records and two hypothetical uses · RICH
- 1:36 Reported decisions on both systems · TAUGHT
- 2:10 The company’s response · TAUGHT
- 2:27 Consider those affected, explain, build in protection and own the outcome · TAUGHT
- 3:09 People make the call · TAUGHT

## Sound and timing

The recorded word at 1:46 sounded like “premicked.” The corrected word “predict” comes from 68.440–68.925 seconds of this same narrator. The replacement runs from 106.069 to 106.445 seconds. Its pace was matched and the joins were checked in context. No other timing changes. The source was course-assets/wheres-the-line/wheres-the-line.mp4 from aa45968f with SHA-256 6efab2c89afbdecbd3a29f3f82789a9227436971e43401be40c8ca4fc1260e2a. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/wheres-the-line/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 22 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 629–638 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1563–1572 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2389–2398 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2882–2891 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3906–3916 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4522–4532 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/wheres-the-line/wheres-the-line.mp4) · SHA-256 `b5af5005e5600bdb97ed34cf9b6d8124a5bf4c10c44354083173cab5bc46f70a`
- [English captions](../../course-assets/wheres-the-line/wheres-the-line.en.vtt) · SHA-256 `42f52ba16738c7a41cdee0a92dc4405f0f74f56c0ba10c1816c9a570e7796d59`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/wheres-the-line/Wheres-the-Line-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/wheres-the-line/wheres-the-line.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/wheres-the-line/wheres-the-line.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
