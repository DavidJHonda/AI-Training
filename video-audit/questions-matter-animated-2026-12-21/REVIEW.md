# Questions Matter · v1 review

[Watch the web copy](../../output/work-with-ai-animated/questions-matter/Questions-Matter-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/questions-matter/Questions-Matter-v1.mp4) · [English captions](../../output/work-with-ai-animated/questions-matter/Questions-Matter-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/questions-matter/edit-manifest.json)

3:43 · 57 caption cues · 34 scenes. Shipped locally on 2026-12-22. Published and verified.

Move from a library to search results and an AI chat, then compare questions about basketball practice and debate. Captions correct “55 minutes” and “weak one.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/questions-matter/questions-matter.mp4 from a5e127ef with SHA-256 2b568f4786b71d170d0f8dfa8d12d52cb76c604b2ac87df9485cde1a653fe348. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/questions-matter/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 34 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The pause from 76.0 to 82.0 seconds gives the viewer reading time.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 566–575 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 941–950 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1331–1340 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1712–1721 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2558–2568 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3337–3347 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3979–3988 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4454–4463 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5036–5045 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5450–5459 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6086–6095 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6375–6385 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/questions-matter/questions-matter.mp4) · SHA-256 `bcb3ec118519e6d68ac2649cc56416ce9a962853f739f7e1e3cf9c7da29651ce`
- [English captions](../../course-assets/questions-matter/questions-matter.en.vtt) · SHA-256 `355100401ca6a28f1cda3aa1eb3976d0382e7a1c1aad98f3b4f70023607587e9`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/questions-matter/Questions-Matter-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/questions-matter/questions-matter.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/questions-matter/questions-matter.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
