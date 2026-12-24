# Where Will AI Land? · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/where-will-ai-land/Where-Will-AI-Land-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/where-will-ai-land/Where-Will-AI-Land-v1.mp4) · [English captions](../../output/navigate-the-future-animated/where-will-ai-land/Where-Will-AI-Land-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/where-will-ai-land/edit-manifest.json)

4:25 · 65 caption cues · 42 scenes. Shipped locally on 2026-12-22. Published and verified.

The Hanoi example shows how an incentive can go wrong. Compare the wider road with the one filled with traffic. Captions correct “pest,” “tails,” “tech” and “it excels,” and remove a spurious “Question” after “congestion.”

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/where-will-ai-land/where-will-ai-land.mp4 from a5e127ef with SHA-256 52a57be4f6eaa794039e2e714c8ac46c57dba9279ceec49b4afa0db954c7eb1f. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/where-will-ai-land/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 42 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 250.0 to 256.0 seconds keeps the material visible during the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 2837–2846 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4605–4614 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6560–6569 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/where-will-ai-land/where-will-ai-land.mp4) · SHA-256 `35504c9cbe2b5de469d30c2248250b91be5e1509a4b0d2874bbb6b7d14b4e3c2`
- [English captions](../../course-assets/where-will-ai-land/where-will-ai-land.en.vtt) · SHA-256 `e920a14400e5eb6468c3d73880ad369a02562bcc4c468a607fea4449d103d02f`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/where-will-ai-land/Where-Will-AI-Land-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/where-will-ai-land/where-will-ai-land.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/where-will-ai-land/where-will-ai-land.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
