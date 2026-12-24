# Hallucination · v1 review

[Watch the web copy](../../output/avoid-traps-animated/hallucination/Hallucination-v1-720p.mp4) · [1080p master](../../output/avoid-traps-animated/hallucination/Hallucination-v1.mp4) · [English captions](../../output/avoid-traps-animated/hallucination/Hallucination-v1-720p.en.vtt) · [Scene map](../../output/avoid-traps-animated/hallucination/edit-manifest.json)

3:02 · 48 caption cues · 28 scenes. Shipped locally on 2026-12-22. Published and verified.

Test the fictional music study, follow its claims to a search result and distinguish an unverified claim from a disproven one. The caption at 0:25 now waits for the spoken reveal. At 2:30 the caption reads “isn’t proof” in place of the misheard “is improved.” The 2024–26 comparison is scoped to the study from the reading.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/hallucination/hallucination.mp4 from a5e127ef with SHA-256 5508dc56d71e7513d0f3a142d9b78cccbf73ec81cc6449806f22d7d94dc1ff8a. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/avoid-traps-animated/hallucination/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 28 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 846–856 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1849–1858 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4110–4119 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Avoid Traps opener and seven lessons. Commit `aa45968faeefda9ea9bff59130d2568e749f574b` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/hallucination/hallucination.mp4) · SHA-256 `f4efc80562abae9a1bc5221ea1bc9b5bad48a8cebadf2c2a0e63b9d8302bc629`
- [English captions](../../course-assets/hallucination/hallucination.en.vtt) · SHA-256 `aef790da7cf0dc45747729f0f9866375c55a059720dc91cea46e5c429d18ac1f`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/avoid-traps-animated/hallucination/Hallucination-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All eight movies played through in an accelerated automated Chrome test. Tested transcript seeking, 363 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Support Trap content warning remains in place. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/avoid-traps-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `aa45968faeefda9ea9bff59130d2568e749f574b` to origin/main. At 2026-12-22T17:06:31.924398+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/hallucination/hallucination.mp4?v=20261222traps1) and [English captions](https://besmarterthanthetool.com/course-assets/hallucination/hallucination.en.vtt?v=20261222traps1) matched the SHA-256 values in the local release record.
