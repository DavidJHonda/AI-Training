# Embeddings · v1 review

[Watch the web copy](../../output/understand-ai-animated/embeddings/Embeddings-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/embeddings/Embeddings-v1.mp4) · [English captions](../../output/understand-ai-animated/embeddings/Embeddings-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/embeddings/edit-manifest.json)

3:12 · 46 caption cues · 19 scenes. Shipped locally on 2026-12-22. Published and verified.

Carry the same six ratings for Coke and Pepsi into the new citrus column. The table holds while the ratings appear individually. The scores are the classroom example from the page.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/embeddings/embeddings.mp4 from a5e127ef with SHA-256 ccf79faaffb3e325d00ebffa4fe6500908a25ea964a8130015b1f7f9c94a0b0e. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/embeddings/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 19 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 95.7 to 106.3 seconds holds the diagram for the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 947–956 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3416–3425 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5055–5064 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/embeddings/embeddings.mp4) · SHA-256 `4632eda41fe13a304ffb4537d774e34f55db4cac2da1b553be0010c70b9ffbd5`
- [English captions](../../course-assets/embeddings/embeddings.en.vtt) · SHA-256 `4f20807bca9e5e2c6b9caba11ae4567f27dba4cf090b52b1f006daa5ea710dfe`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/embeddings/Embeddings-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/embeddings/embeddings.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/embeddings/embeddings.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
