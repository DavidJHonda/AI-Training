# Critical Thinking · v1 review

[Watch the web copy](../../output/build-your-skills-animated/critical-thinking/Critical-Thinking-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/critical-thinking/Critical-Thinking-v1.mp4) · [English captions](../../output/build-your-skills-animated/critical-thinking/Critical-Thinking-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/critical-thinking/edit-manifest.json)

3:36 · 53 caption cues · 25 scenes. Shipped locally on 2026-12-22. Published and verified.

The study diagram builds 15 participants and 18 measurements, then isolates one result that might have occurred by chance. The two sides of the equation remain visible as the voice compares them. The headlines are presented as claims under examination.

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/critical-thinking/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 Viral headlines and chocolate · RICH
- 0:35 Two first reactions · TAUGHT
- 1:05 Bohannon and the invented institute · RICH
- 1:24 Eighteen measurements for fifteen people and a chance result · TAUGHT
- 1:46 Asking who and how, allowing uncertainty · TAUGHT
- 2:20 Knowledge and critical thinking together · TAUGHT
- 2:54 Practice identifying the question, evidence, assumptions and alternatives · TAUGHT
- 3:26 Decide what to trust · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/critical-thinking/critical-thinking.mp4 from aa45968f with SHA-256 6e8c3b9441f162a2f56362b6ae787394d6f4ea208e1365d274f08f32c6fb7f42. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/critical-thinking/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 25 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 726–735 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1945–1954 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2525–2534 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3197–3206 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4423–4432 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5695–5704 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/critical-thinking/critical-thinking.mp4) · SHA-256 `d870268087b4f32c3f54e980940854b3df6c5f0e9ac671df6bde02b903e845ea`
- [English captions](../../course-assets/critical-thinking/critical-thinking.en.vtt) · SHA-256 `6c5cb9e9028c24c988910128b6b5da1c5e78744d1b091d5a576c23b3f6104e0f`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/critical-thinking/Critical-Thinking-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/critical-thinking/critical-thinking.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/critical-thinking/critical-thinking.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
