# Support Trap · v1 review

[Watch the web copy](../../output/avoid-traps-animated/support-trap/Support-Trap-v1-720p.mp4) · [1080p master](../../output/avoid-traps-animated/support-trap/Support-Trap-v1.mp4) · [English captions](../../output/avoid-traps-animated/support-trap/Support-Trap-v1-720p.en.vtt) · [Scene map](../../output/avoid-traps-animated/support-trap/edit-manifest.json)

3:58 · 57 caption cues · 36 scenes. Shipped locally on 2026-12-22. Published and verified.

The third lunch tray makes the difference between words and practical support visible. At 1:59 the existing suicide content warning leads into restrained, text-only coverage of Sophie’s story. Reading holds give viewers time to take in the safety instructions. Captions restore Jess and the repeated name Sophie. The US crisis contacts were checked against [NIMH](https://www.nimh.nih.gov/health/topics/suicide-prevention) and [SAMHSA](https://www.samhsa.gov/mental-health/988/faqs).

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/support-trap/support-trap.mp4 from a5e127ef with SHA-256 5957cb127ce19bb9f535eaacb18c7ed443df10547e8c1b39c60d64d745ca4bba. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/avoid-traps-animated/support-trap/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 36 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 136.7 to 143.7 seconds keeps the material visible during the explanation. The low-motion interval from 150.7 to 157.0 seconds keeps the material visible during the explanation. The low-motion interval from 171.3 to 177.3 seconds keeps the material visible during the explanation. The low-motion interval from 190.0 to 200.7 seconds keeps the material visible during the explanation. The low-motion interval from 213.0 to 221.3 seconds keeps the material visible during the explanation. The low-motion interval from 228.3 to 234.3 seconds keeps the material visible during the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 1003–1013 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2278–2287 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Avoid Traps opener and seven lessons. Commit `aa45968faeefda9ea9bff59130d2568e749f574b` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/support-trap/support-trap.mp4) · SHA-256 `88aa6601908335be7cc5cc3354ec265d626bc23bc98803fc4d4cc9b94eb76113`
- [English captions](../../course-assets/support-trap/support-trap.en.vtt) · SHA-256 `7459574043f06041a64e6da698a5922085e6a8d84707287a813b97eb44b757ec`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/avoid-traps-animated/support-trap/Support-Trap-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All eight movies played through in an accelerated automated Chrome test. Tested transcript seeking, 363 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Support Trap content warning remains in place. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/avoid-traps-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `aa45968faeefda9ea9bff59130d2568e749f574b` to origin/main. At 2026-12-22T17:06:31.924398+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/support-trap/support-trap.mp4?v=20261222traps1) and [English captions](https://besmarterthanthetool.com/course-assets/support-trap/support-trap.en.vtt?v=20261222traps1) matched the SHA-256 values in the local release record.
