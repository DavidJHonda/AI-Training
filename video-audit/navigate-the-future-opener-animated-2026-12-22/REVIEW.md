# Navigate the Future · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/navigate-the-future-opener/Navigate-the-Future-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/navigate-the-future-opener/Navigate-the-Future-v1.mp4) · [English captions](../../output/navigate-the-future-animated/navigate-the-future-opener/Navigate-the-Future-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/navigate-the-future-opener/edit-manifest.json)

2:21 · 32 caption cues · 20 scenes. Shipped locally on 2026-12-22. Published and verified.

A moving sailboat explores an old chart. The same uncharted area becomes a sea monster, a clear route or an unexpected island. Repaired the possessive “its,” the verb “hacks” and the sentence about what sailors encountered.

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/navigate-the-future-opener/navigate-the-future-opener.mp4 from a5e127ef with SHA-256 9a98d0bcc07916ca1b9fe6987b5d49e736565c0af676f6fa29908052258754e2. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/navigate-the-future-opener/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 20 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 1352–1361 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2884–2893 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3428–3437 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/navigate-the-future-opener/navigate-the-future-opener.mp4) · SHA-256 `cebb466707ef74d9071db08a34576d833f4bcf2f219fece045a978d39d6d6525`
- [English captions](../../course-assets/navigate-the-future-opener/navigate-the-future-opener.en.vtt) · SHA-256 `93b1b884f19fdb3eb8c3ad097bdc61c8075b67d45d0068a83add4af83b09841a`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/navigate-the-future-opener/Navigate-the-Future-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/navigate-the-future-opener/navigate-the-future-opener.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/navigate-the-future-opener/navigate-the-future-opener.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
