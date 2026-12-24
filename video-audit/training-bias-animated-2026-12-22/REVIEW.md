# Training Bias · v1 review

[Watch the web copy](../../output/avoid-traps-animated/training-bias/Training-Bias-v1-720p.mp4) · [1080p master](../../output/avoid-traps-animated/training-bias/Training-Bias-v1.mp4) · [English captions](../../output/avoid-traps-animated/training-bias/Training-Bias-v1-720p.en.vtt) · [Scene map](../../output/avoid-traps-animated/training-bias/edit-manifest.json)

2:39 · 39 caption cues · 27 scenes. Shipped locally on 2026-12-22. Published and verified.

Compare advice from a teacher, parent and friend. Watch what happens when only the teacher perspective is available. The ten founders example flags a pattern while leaving the cause open. Corrected “three hours rule” in the captions.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/training-bias/training-bias.mp4 from a5e127ef with SHA-256 dc4353cb70e954127fcd579f7c6007ed09cd043ebceee2e038b368e3c70fe614. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/avoid-traps-animated/training-bias/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 27 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 944–954 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2174–2183 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3461–3470 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Avoid Traps opener and seven lessons. Commit `aa45968faeefda9ea9bff59130d2568e749f574b` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/training-bias/training-bias.mp4) · SHA-256 `f52eb85e661197d0450039ecb18e1991356cb4d550141472d6ab95e06b4dd5c0`
- [English captions](../../course-assets/training-bias/training-bias.en.vtt) · SHA-256 `bc109d229d867c976613b1309010487873ad98fd9e8fa59db9cd14dc9dc93b60`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/avoid-traps-animated/training-bias/Training-Bias-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All eight movies played through in an accelerated automated Chrome test. Tested transcript seeking, 363 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Support Trap content warning remains in place. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/avoid-traps-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `aa45968faeefda9ea9bff59130d2568e749f574b` to origin/main. At 2026-12-22T17:06:31.924398+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/training-bias/training-bias.mp4?v=20261222traps1) and [English captions](https://besmarterthanthetool.com/course-assets/training-bias/training-bias.en.vtt?v=20261222traps1) matched the SHA-256 values in the local release record.
