# Where AI Works Best · v1 review

[Watch the web copy](../../output/work-with-ai-animated/where-ai-works-best/Where-AI-Works-Best-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/where-ai-works-best/Where-AI-Works-Best-v1.mp4) · [English captions](../../output/work-with-ai-animated/where-ai-works-best/Where-AI-Works-Best-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/where-ai-works-best/edit-manifest.json)

2:54 · 45 caption cues · 26 scenes. Shipped locally on 2026-12-22. Published and verified.

Compare a clean code example with a rough lesson draft, turn messy notes into a study guide and weigh where to use judgment. Captions correct “firsthand” and the closing quotation.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/where-ai-works-best/where-ai-works-best.mp4 from a5e127ef with SHA-256 f5150070b5b0dbe1c860417a7eda2218fdbb14738cc553d2274d1376144e78d4. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/where-ai-works-best/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 26 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 446–455 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1508–1517 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1724–1733 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2255–2264 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2799–2809 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3293–3302 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3903–3913 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4940–4949 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/where-ai-works-best/where-ai-works-best.mp4) · SHA-256 `04b6af20fe6e17466101fc32616f73bfbe1078ca792f0881d73e164517f5134f`
- [English captions](../../course-assets/where-ai-works-best/where-ai-works-best.en.vtt) · SHA-256 `28b5ce2dec2f5bf832f8f9411556cc4eea2efa0b3da5c2989f65a72643a2cf43`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/where-ai-works-best/Where-AI-Works-Best-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/where-ai-works-best/where-ai-works-best.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/where-ai-works-best/where-ai-works-best.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
