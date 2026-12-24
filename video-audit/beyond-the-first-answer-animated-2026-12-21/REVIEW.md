# Beyond the First Answer · v1 review

[Watch the web copy](../../output/work-with-ai-animated/beyond-the-first-answer/Beyond-the-First-Answer-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/beyond-the-first-answer/Beyond-the-First-Answer-v1.mp4) · [English captions](../../output/work-with-ai-animated/beyond-the-first-answer/Beyond-the-First-Answer-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/beyond-the-first-answer/edit-manifest.json)

3:50 · 58 caption cues · 40 scenes. Shipped locally on 2026-12-22. Published and verified.

Try different jobs, subtract expenses from revenue using $50 tiles and revise a business plan. Captions correct “in versions” and “I’ll serve.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/beyond-the-first-answer/beyond-the-first-answer.mp4 from a5e127ef with SHA-256 4c9afcdcb9f2c37cd072d4133006b0d9eccc1984783ba79c9ee1bd45ccc86ce9. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/beyond-the-first-answer/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 40 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 257–266 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 677–686 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 941–950 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1361–1370 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1754–1763 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2652–2661 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3039–3049 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3431–3440 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4001–4010 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4565–4574 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5207–5216 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5666–5675 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6035–6044 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6593–6602 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/beyond-the-first-answer/beyond-the-first-answer.mp4) · SHA-256 `1326de5be8358480e78c00cf3beeed0c9667f7d32810f98f8e7cecef66e832d3`
- [English captions](../../course-assets/beyond-the-first-answer/beyond-the-first-answer.en.vtt) · SHA-256 `06d4fc93bc37174c5d9c3c600cbb78f3255012ada7e7e7b255ca7b3083458e8d`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/beyond-the-first-answer/Beyond-the-First-Answer-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/beyond-the-first-answer/beyond-the-first-answer.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/beyond-the-first-answer/beyond-the-first-answer.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
