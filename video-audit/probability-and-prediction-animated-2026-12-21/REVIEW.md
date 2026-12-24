# Probability & Prediction · v1 review

[Watch the web copy](../../output/understand-ai-animated/probability-and-prediction/Probability-and-Prediction-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/probability-and-prediction/Probability-and-Prediction-v1.mp4) · [English captions](../../output/understand-ai-animated/probability-and-prediction/Probability-and-Prediction-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/probability-and-prediction/edit-manifest.json)

2:43 · 39 caption cues · 19 scenes. Shipped locally on 2026-12-22. Published and verified.

Two fair flips make four outcomes. The first heads rules out both pairs starting with tails, leaving one favorable outcome in two. Captions capitalize the names in the dog example.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/probability-and-prediction/probability-and-prediction.mp4 from a5e127ef with SHA-256 fcea0040db9a2df058ce2f57e57d31141e25eb6c59378bffa25af820715661fb. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/probability-and-prediction/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 19 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 454–463 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1319–1328 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2396–2405 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3632–3641 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/probability-and-prediction/probability-and-prediction.mp4) · SHA-256 `6f41056b9b50a095c3657df38a52c91029c6babb6fe5ba4e83002baca983d5f2`
- [English captions](../../course-assets/probability-and-prediction/probability-and-prediction.en.vtt) · SHA-256 `e321cac93784183ced05028acc502a6e6a28de512bd641b812e068186a561493`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/probability-and-prediction/Probability-and-Prediction-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/probability-and-prediction/probability-and-prediction.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/probability-and-prediction/probability-and-prediction.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
