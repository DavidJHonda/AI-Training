# People Skills · v1 review

[Watch the web copy](../../output/build-your-skills-animated/people-skills/People-Skills-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/people-skills/People-Skills-v1.mp4) · [English captions](../../output/build-your-skills-animated/people-skills/People-Skills-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/people-skills/edit-manifest.json)

2:22 · 34 caption cues · 18 scenes. Shipped locally on 2026-12-22. Published and verified.

Maya’s unfinished thought gives way to a silent waveform. An invitation to finish reveals the issue with the third example. Students have time to think of a way to credit her. A sentence break separates the role of AI from what people need.

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/people-skills/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 The interruption · RICH
- 0:18 Notice the shift and invite Maya back in · TAUGHT
- 0:33 Example three and the assignment · RICH
- 0:48 Standing out, trust and human connection · TAUGHT
- 1:21 Listen and follow up · TAUGHT
- 1:33 Notice what has changed · TAUGHT
- 1:44 Give specific credit · TAUGHT
- 1:51 Challenge the idea calmly and propose another example · TAUGHT
- 2:03 Practice giving Maya credit · TAUGHT
- 2:09 Listen and communicate clearly · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/people-skills/people-skills.mp4 from aa45968f with SHA-256 69e9a92be3725fe33b16bd1f5fec6882c268e0351996990072550b8c60a9949c. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/people-skills/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 18 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 518–527 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 974–983 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1448–1457 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2353–2363 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3336–3345 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/people-skills/people-skills.mp4) · SHA-256 `873c7e50115d8ea9f552a10323ae0862973eeeb670c79cbd70cee2c71a33db14`
- [English captions](../../course-assets/people-skills/people-skills.en.vtt) · SHA-256 `29fecc67110b745e596e852c7d4f0475e8904ca8ec7aed910edc6b93dba3fcb7`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/people-skills/People-Skills-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/people-skills/people-skills.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/people-skills/people-skills.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
