# Context Matters · v1 review

[Watch the web copy](../../output/work-with-ai-animated/context-matters/Context-Matters-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/context-matters/Context-Matters-v1.mp4) · [English captions](../../output/work-with-ai-animated/context-matters/Context-Matters-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/context-matters/edit-manifest.json)

3:51 · 57 caption cues · 36 scenes. Shipped locally on 2026-12-22. Published and verified.

Luke and Nate ask the same question about buying a car. Watch preferences move into and out of the available context. Original caption text retained.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/context-matters/context-matters.mp4 from a5e127ef with SHA-256 e04c9278513c4a3b20d08816dbe8ff47decb425edbc5ff13806889730aa486ea. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/context-matters/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 36 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The pause from 101.7 to 109.0 seconds gives the viewer reading time.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 381–391 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1586–1595 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1987–1996 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2399–2408 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3488–3497 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3953–3962 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4409–4418 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4989–4999 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5867–5876 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6603–6613 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/context-matters/context-matters.mp4) · SHA-256 `898ce146614564cd17c955634c08ba30f50ac68995e11a5f23408f62259fd50d`
- [English captions](../../course-assets/context-matters/context-matters.en.vtt) · SHA-256 `ad1b282c8365191875f7c3bc60fea781bd716d101096cb66799c6f8f93045fc1`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/context-matters/Context-Matters-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/context-matters/context-matters.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/context-matters/context-matters.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
