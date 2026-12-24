# Big Downside · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/big-downside/Big-Downside-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/big-downside/Big-Downside-v1.mp4) · [English captions](../../output/navigate-the-future-animated/big-downside/Big-Downside-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/big-downside/edit-manifest.json)

4:44 · 68 caption cues · 44 scenes. Shipped locally on 2026-12-22. Published and verified.

The safety layers light up in order. The phone vignette pauses for the viewer to consider how to respond. The test diagram shows the boundary and the consequence of crossing it. Capitalized Hugging Face in the captions. Checked the account against [OpenAI’s incident report](https://openai.com/index/hugging-face-incident-and-the-road-ahead/).

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/big-downside/big-downside.mp4 from a5e127ef with SHA-256 d558f80b49e4cf2e15ffcf7f9227138f1e0d1276a0da318fa383498d58004469. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/big-downside/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 44 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 558–567 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2496–2505 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5242–5251 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 7314–7323 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/big-downside/big-downside.mp4) · SHA-256 `028121e682cf101d93d4e46a48940f47d8b63ffc41e6ef824a712fbf9368a78c`
- [English captions](../../course-assets/big-downside/big-downside.en.vtt) · SHA-256 `117d99f64ded4742bfcc59815e52fb7cdd3e38737586ddd1e8bffb485465a310`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/big-downside/Big-Downside-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/big-downside/big-downside.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/big-downside/big-downside.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
