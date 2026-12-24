# Trust Trap · v1 review

[Watch the web copy](../../output/avoid-traps-animated/trust-trap/Trust-Trap-v1-720p.mp4) · [1080p master](../../output/avoid-traps-animated/trust-trap/Trust-Trap-v1.mp4) · [English captions](../../output/avoid-traps-animated/trust-trap/Trust-Trap-v1-720p.en.vtt) · [Scene map](../../output/avoid-traps-animated/trust-trap/edit-manifest.json)

2:31 · 37 caption cues · 25 scenes. Shipped locally on 2026-12-22. Published and verified.

Compare dinner-table advice with a chat about choosing Michigan or Indiana. A pair of pennants and a place setting keep the choice in view without a presenter. The second half contrasts knowing a student with processing the information they provided.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/trust-trap/trust-trap.mp4 from a5e127ef with SHA-256 c4f44c83c43fa72e481dbd2096043fa7b48e59362d082fb4d31ad87bc54b1f6f. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/avoid-traps-animated/trust-trap/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 25 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 1349–1359 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2281–2290 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3237–3247 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Avoid Traps opener and seven lessons. Commit `aa45968faeefda9ea9bff59130d2568e749f574b` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/trust-trap/trust-trap.mp4) · SHA-256 `0f0cd8c3b7488702706c5dc32f3378727d704831d48ca186b3e05c1e0b36be67`
- [English captions](../../course-assets/trust-trap/trust-trap.en.vtt) · SHA-256 `6e17ce989d9ee18769582a7775b9a0b2ef0484df76890e8f28217fbdc4bd75e7`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/avoid-traps-animated/trust-trap/Trust-Trap-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All eight movies played through in an accelerated automated Chrome test. Tested transcript seeking, 363 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Support Trap content warning remains in place. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/avoid-traps-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `aa45968faeefda9ea9bff59130d2568e749f574b` to origin/main. At 2026-12-22T17:06:31.924398+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/trust-trap/trust-trap.mp4?v=20261222traps1) and [English captions](https://besmarterthanthetool.com/course-assets/trust-trap/trust-trap.en.vtt?v=20261222traps1) matched the SHA-256 values in the local release record.
