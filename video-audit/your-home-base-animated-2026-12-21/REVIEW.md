# Your Home Base · v1 review

[Watch the web copy](../../output/work-with-ai-animated/your-home-base/Your-Home-Base-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/your-home-base/Your-Home-Base-v1.mp4) · [English captions](../../output/work-with-ai-animated/your-home-base/Your-Home-Base-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/your-home-base/edit-manifest.json)

3:10 · 49 caption cues · 32 scenes. Shipped locally on 2026-12-22. Published and verified.

Pull apart a cheeseburger to explain the app and its model, then compare travel budgets. Captions correct In-N-Out, “choices” and possessive “its.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/your-home-base/your-home-base.mp4 from a5e127ef with SHA-256 01d5d8d75c4c3d571a1d29dcb77b6a29bcc0eebae91007934b8d9957d8f5c4f9. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/your-home-base/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 32 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 624–633 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1400–1409 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2044–2053 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2711–2720 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3236–3245 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3749–3758 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4481–4490 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5357–5366 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/your-home-base/your-home-base.mp4) · SHA-256 `ae400977fdf3c358ebd7e9a9d20e9dff66aa4cdeb1c89bca63860ba148f59e06`
- [English captions](../../course-assets/your-home-base/your-home-base.en.vtt) · SHA-256 `9ba99fde9b8f087b5a1bccb15fb5f498f95066b60b7c3e831b19176465458dec`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/your-home-base/Your-Home-Base-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/your-home-base/your-home-base.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/your-home-base/your-home-base.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
