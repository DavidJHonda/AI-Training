# Honesty & Privacy · v1 review

[Watch the web copy](../../output/build-your-skills-animated/honesty-and-privacy/Honesty-and-Privacy-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/honesty-and-privacy/Honesty-and-Privacy-v1.mp4) · [English captions](../../output/build-your-skills-animated/honesty-and-privacy/Honesty-and-Privacy-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/honesty-and-privacy/edit-manifest.json)

3:50 · 55 caption cues · 22 scenes. Shipped locally on 2026-12-22. Published and verified.

The opening sentence moves between essays. The homework example highlights what an uploaded photo can reveal. The closing comparison separates deleting a chat from changing exposed credentials. Fixed “created” and “prohibited” in captions.

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/honesty-and-privacy/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 College essay and ownership · RICH
- 0:23 School rules, learning and unacceptable use · TAUGHT
- 1:03 Document the process and explain AI’s role · RICH
- 1:33 Privacy and limited context · TAUGHT
- 1:59 Three sharing levels · TAUGHT
- 2:25 Uploads and the homework photo · TAUGHT
- 2:56 History and retention · TAUGHT
- 3:28 Change exposed credentials · TAUGHT
- 3:39 Own the work and guard the details · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/honesty-and-privacy/honesty-and-privacy.mp4 from aa45968f with SHA-256 dddb087eb96c437df283101f37effb418f710c1af5b07398edd91a0b6c82d75b. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/honesty-and-privacy/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 22 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 139.7 to 145.7 seconds keeps the material visible during the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 675–685 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1897–1906 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2779–2789 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3579–3589 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4654–4664 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5631–5640 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/honesty-and-privacy/honesty-and-privacy.mp4) · SHA-256 `7396a3847e2e2ac0c42636da96289334772ac3a5e330574f051911ccc0f3f9e7`
- [English captions](../../course-assets/honesty-and-privacy/honesty-and-privacy.en.vtt) · SHA-256 `e32acf51e8833c689af93a8bda7df4d1001c33c460e7f2c48ab9507b6b290360`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/honesty-and-privacy/Honesty-and-Privacy-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/honesty-and-privacy/honesty-and-privacy.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/honesty-and-privacy/honesty-and-privacy.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
