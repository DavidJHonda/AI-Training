# Work Changes · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/work-changes/Work-Changes-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/work-changes/Work-Changes-v1.mp4) · [English captions](../../output/navigate-the-future-animated/work-changes/Work-Changes-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/work-changes/edit-manifest.json)

4:14 · 62 caption cues · 38 scenes. Shipped locally on 2026-12-22. Published and verified.

Illustrative customer reviews sort into categories. A draft mistakes a cable complaint for a battery failure. The exercise asks students to compare their own observations with the AI summary before recommending a fix.

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/work-changes/work-changes.mp4 from a5e127ef with SHA-256 f52ae273a62d41f7275ffc7f251a685764e9c0bd2e6e1f9a5961ac0281ef4849. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/work-changes/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 38 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 120.3 to 129.0 seconds keeps the material visible during the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 1206–1216 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4059–4068 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5371–5381 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/work-changes/work-changes.mp4) · SHA-256 `b83ab0b00050cd6c1c51642892f34e6a146f997c262569f15a8a301d135ef21b`
- [English captions](../../course-assets/work-changes/work-changes.en.vtt) · SHA-256 `ecc459630f709607cd5466ed6fabbd2bd4ce0a49c59efdcf47ddf4e952890807`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/work-changes/Work-Changes-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/work-changes/work-changes.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/work-changes/work-changes.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
