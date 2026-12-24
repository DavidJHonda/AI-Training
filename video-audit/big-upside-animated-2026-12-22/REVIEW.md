# Big Upside · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/big-upside/Big-Upside-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/big-upside/Big-Upside-v1.mp4) · [English captions](../../output/navigate-the-future-animated/big-upside/Big-Upside-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/big-upside/edit-manifest.json)

3:22 · 47 caption cues · 32 scenes. Shipped locally on 2026-12-22. Published and verified.

Follow a protein, a simulated scan, a menu and a flood warning. The protein shapes and scan are conceptual illustrations. The screening scene keeps the doctor responsible for the decision. Sources include [EMBL-EBI](https://www.ebi.ac.uk/pdbe/news/alphafold-database-release-notes) and [the Swedish MASAI trial](https://pubmed.ncbi.nlm.nih.gov/39904652/).

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/big-upside/big-upside.mp4 from a5e127ef with SHA-256 e633cb84705af892b9b9d9abf08f3cf36373e3bdea090d2e5fdd063b87298fb5. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/big-upside/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 32 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 866–875 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2393–2403 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3412–3422 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4467–4477 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/big-upside/big-upside.mp4) · SHA-256 `6093b264814149755f8e8e66e4c5bdaf942ffb9ead9f4476c653bd87407fa8f8`
- [English captions](../../course-assets/big-upside/big-upside.en.vtt) · SHA-256 `3a6a270e5db5bbf87391edad1df6c322260e66af2cdc7b2ef9dfdcc724fe634c`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/big-upside/Big-Upside-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/big-upside/big-upside.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/big-upside/big-upside.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
