# How AI Learns · v1 review

[Watch the web copy](../../output/understand-ai-animated/how-ai-learns/How-AI-Learns-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/how-ai-learns/How-AI-Learns-v1.mp4) · [English captions](../../output/understand-ai-animated/how-ai-learns/How-AI-Learns-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/how-ai-learns/edit-manifest.json)

3:24 · 51 caption cues · 30 scenes. Shipped locally on 2026-12-22. Published and verified.

Use two basketball attempts to introduce the training loop. Compare cloud with jelly, then adjust the weights. Captions restore the last spoken word “Repeat” and the outro waits until it finishes.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/how-ai-learns/how-ai-learns.mp4 from a5e127ef with SHA-256 4356ef2e10104ccd955636b4238b37fc262242d8feb1791b175e2745f0bd91fb. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/how-ai-learns/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 30 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 704–713 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1766–1775 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3032–3041 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3872–3881 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4532–4541 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/how-ai-learns/how-ai-learns.mp4) · SHA-256 `e5a6f7f333c7f11e72ac81f1a71975a846b3c9cfa87a1cd7388f5e668353ad01`
- [English captions](../../course-assets/how-ai-learns/how-ai-learns.en.vtt) · SHA-256 `c8faf7c214889dd06a6934b531f982a65717e7d47f70201e3571ead99ee03a34`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/how-ai-learns/How-AI-Learns-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/how-ai-learns/how-ai-learns.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/how-ai-learns/how-ai-learns.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
