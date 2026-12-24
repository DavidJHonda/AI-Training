# Avoid Traps · v1 review

[Watch the web copy](../../output/avoid-traps-animated/avoid-traps-opener/Avoid-Traps-v1-720p.mp4) · [1080p master](../../output/avoid-traps-animated/avoid-traps-opener/Avoid-Traps-v1.mp4) · [English captions](../../output/avoid-traps-animated/avoid-traps-opener/Avoid-Traps-v1-720p.en.vtt) · [Scene map](../../output/avoid-traps-animated/avoid-traps-opener/edit-manifest.json)

1:55 · 27 caption cues · 12 scenes. Shipped locally on 2026-12-22. Published and verified.

Watch the channel between breaking waves and the direction of flow. The animation is an analogy for recognizing recurring failure patterns. At 1:09 the source contained an extra syllable after “trained.” That syllable was faded out without moving the rest of the voice track. Captions also correct “hallucinates.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/avoid-traps-opener/avoid-traps-opener.mp4 from a5e127ef with SHA-256 0e87f95dd9e7ea6151c652ac89e25c8174ab16067ff016dbc4756a1fcacca5cf. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/avoid-traps-animated/avoid-traps-opener/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 12 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 949–958 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1959–1968 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2671–2680 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Avoid Traps opener and seven lessons. Commit `aa45968faeefda9ea9bff59130d2568e749f574b` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/avoid-traps-opener/avoid-traps-opener.mp4) · SHA-256 `cbd5f79971444f40d1b8d1cd33c2c20963dc2f168f10edbb44fa77b6d1584c8a`
- [English captions](../../course-assets/avoid-traps-opener/avoid-traps-opener.en.vtt) · SHA-256 `64c29260cfe546470176d3c4f9b6df6b5f9b7382dafab288213762ad4c9f48d9`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/avoid-traps-animated/avoid-traps-opener/Avoid-Traps-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All eight movies played through in an accelerated automated Chrome test. Tested transcript seeking, 363 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Support Trap content warning remains in place. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/avoid-traps-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `aa45968faeefda9ea9bff59130d2568e749f574b` to origin/main. At 2026-12-22T17:06:31.924398+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/avoid-traps-opener/avoid-traps-opener.mp4?v=20261222traps1) and [English captions](https://besmarterthanthetool.com/course-assets/avoid-traps-opener/avoid-traps-opener.en.vtt?v=20261222traps1) matched the SHA-256 values in the local release record.
