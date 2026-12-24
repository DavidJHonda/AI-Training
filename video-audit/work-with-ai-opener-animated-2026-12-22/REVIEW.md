# Work With AI · v1 review

[Watch the web copy](../../output/build-your-skills-animated/work-with-ai-opener/Work-With-AI-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/work-with-ai-opener/Work-With-AI-v1.mp4) · [English captions](../../output/build-your-skills-animated/work-with-ai-opener/Work-With-AI-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/work-with-ai-opener/edit-manifest.json)

1:45 · 27 caption cues · 13 scenes. Shipped locally on 2026-12-22. Published and verified.

Two cameras frame the same sandwich. A hurried shot comes out blurry. Light, framing and a steady hand improve the second shot. The study prompt and checklist apply the same idea to AI. The questions retain their original order.

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/work-with-ai-opener/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 Interface and the shift to practical work · RICH
- 0:19 Same tool and two outcomes · TAUGHT
- 0:28 Identical phones, rushed photo and deliberate framing · RICH
- 1:05 Set the goal, read and verify · TAUGHT
- 1:20 Shared introduction and all three guiding questions · TAUGHT
- 1:34 Work with AI and multiply your thinking · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/work-with-ai-opener/work-with-ai-opener.mp4 from aa45968f with SHA-256 615a0b331eb6008c3a262d323c1de580ff1adb03375fc0f26ec67e8e43fadc67. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/work-with-ai-opener/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 13 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 844–854 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1502–1511 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1940–1949 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2396–2405 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/work-with-ai-opener/work-with-ai-opener.mp4) · SHA-256 `64009af39dc225d405dda9fedc46b305b148c59d9b48ac1f4306772b72f18b03`
- [English captions](../../course-assets/work-with-ai-opener/work-with-ai-opener.en.vtt) · SHA-256 `5cfdf86e6bd3f8ad119709430d6318c0998ca16d91e0f934b28370f4a24f1abb`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/work-with-ai-opener/Work-With-AI-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/work-with-ai-opener/work-with-ai-opener.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/work-with-ai-opener/work-with-ai-opener.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
