# Transformer · v1 review

[Watch the web copy](../../output/understand-ai-animated/transformer/Transformer-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/transformer/Transformer-v1.mp4) · [English captions](../../output/understand-ai-animated/transformer/Transformer-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/transformer/edit-manifest.json)

4:30 · 62 caption cues · 39 scenes. Shipped locally on 2026-12-22. Published and verified.

Trace the change from light as brightness to light as weight. Connect “it” back to “cat” and add position numbers for the two word orders. The pause lets viewers read the whole sentence.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/transformer/transformer.mp4 from a5e127ef with SHA-256 45cd14df9a15f3edcef6fb75456843930c1853a2abd20a3ef6f5d0e8aaf87771. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/transformer/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 39 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 116.3 to 122.3 seconds holds the diagram for the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 665–674 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2232–2242 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3326–3335 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4829–4838 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6614–6623 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/transformer/transformer.mp4) · SHA-256 `a71e0d6db1f316604613ae5f2fc70a311632c2b76a6e5e390a16cf3e5197e8b7`
- [English captions](../../course-assets/transformer/transformer.en.vtt) · SHA-256 `7b4ee866c7150e8c7cd81988a93bec5123da636e4d2d85886c6f624e7da69f51`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/transformer/Transformer-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/transformer/transformer.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/transformer/transformer.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
