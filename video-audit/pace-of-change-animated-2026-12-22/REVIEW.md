# Pace of Change · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/pace-of-change/Pace-of-Change-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/pace-of-change/Pace-of-Change-v1.mp4) · [English captions](../../output/navigate-the-future-animated/pace-of-change/Pace-of-Change-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/pace-of-change/edit-manifest.json)

3:45 · 54 caption cues · 34 scenes. Shipped locally on 2026-12-22. Published and verified.

Compare a five-legged dog with rabbit ears to the revised illustration. Watch the earliest pages leave the context window. The final sequence separates today’s developer assistance from three proposed future capabilities.

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/pace-of-change/pace-of-change.mp4 from a5e127ef with SHA-256 9cdb3f533f597afd36d6d89fe0b88a56843f8af0ee18f1acba3c07315d758bd4. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/pace-of-change/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 34 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 754–763 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2323–2333 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3462–3471 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4907–4916 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/pace-of-change/pace-of-change.mp4) · SHA-256 `e24c2f9672e822cba35cb89a056840f34a1d07ece8c242a730621087a1ace2bf`
- [English captions](../../course-assets/pace-of-change/pace-of-change.en.vtt) · SHA-256 `804b1965b5087c1f95b622c64ac3a12c30e35a301d7696c29499e4e8181ba8e7`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/pace-of-change/Pace-of-Change-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/pace-of-change/pace-of-change.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/pace-of-change/pace-of-change.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
