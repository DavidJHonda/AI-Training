# When You Need More · v1 review

[Watch the web copy](../../output/work-with-ai-animated/when-you-need-more/When-You-Need-More-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/when-you-need-more/When-You-Need-More-v1.mp4) · [English captions](../../output/work-with-ai-animated/when-you-need-more/When-You-Need-More-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/when-you-need-more/edit-manifest.json)

2:51 · 42 caption cues · 28 scenes. Shipped locally on 2026-12-22. Published and verified.

Compare processing time and research effort with video editing schedules and college choices. Captions restore the spoken driving question from Dallas to Texas A&M and UT Austin and correct “and am.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/when-you-need-more/when-you-need-more.mp4 from a5e127ef with SHA-256 8ae33c72486e5bfaaf8b2fe554a6fabec725c52374b3263b1e8325f0173f11e6. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/when-you-need-more/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 28 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 362–371 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 849–859 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1377–1387 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1857–1867 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2340–2350 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2837–2846 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3210–3220 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3482–3491 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4008–4018 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4237–4246 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4851–4860 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/when-you-need-more/when-you-need-more.mp4) · SHA-256 `0d68886f56dffe9886878b40fe0832011069eb7e8e19aee3b0f2a001325c9eb3`
- [English captions](../../course-assets/when-you-need-more/when-you-need-more.en.vtt) · SHA-256 `f1733a7810e00acdacf135b6db54b17578bace6718d984355b2dfeb03c767bd2`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/when-you-need-more/When-You-Need-More-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/when-you-need-more/when-you-need-more.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/when-you-need-more/when-you-need-more.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
