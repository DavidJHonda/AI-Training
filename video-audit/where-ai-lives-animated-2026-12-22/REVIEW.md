# Where AI Lives · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/where-ai-lives/Where-AI-Lives-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/where-ai-lives/Where-AI-Lives-v1.mp4) · [English captions](../../output/navigate-the-future-animated/where-ai-lives/Where-AI-Lives-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/where-ai-lives/edit-manifest.json)

4:30 · 69 caption cues · 39 scenes. Shipped locally on 2026-12-22. Published and verified.

Follow a spreadsheet from local storage to servers and compare the computation behind three lengths of output. The numbers are examples and depend on the model. The four local impacts stay in their narrated positions. Corrected “aisle” and “aisles” in captions. The electricity projection rounds the reference estimate in [Berkeley Lab’s report](https://eta.lbl.gov/publications/united-states-data-center-energy-2025).

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/where-ai-lives/where-ai-lives.mp4 from a5e127ef with SHA-256 16b8bd5bc49bf3ab3cd809af1f0e448355af61cbf522b8bb2bb9424228e5391f. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/where-ai-lives/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 39 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 2059–2069 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4239–4248 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5451–5460 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 7302–7311 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/where-ai-lives/where-ai-lives.mp4) · SHA-256 `279017c3317e6e500f7d8fb752b4628a04020c091750d4b57bf91fe27bb20bb6`
- [English captions](../../course-assets/where-ai-lives/where-ai-lives.en.vtt) · SHA-256 `4d54c02432e2812b72653f4fa73013b153cc4fdb23025b5c0874c14cb51c3b0e`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/where-ai-lives/Where-AI-Lives-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/where-ai-lives/where-ai-lives.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/where-ai-lives/where-ai-lives.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
