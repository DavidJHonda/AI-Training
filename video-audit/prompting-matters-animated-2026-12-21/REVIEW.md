# Prompting Matters · v1 review

[Watch the web copy](../../output/work-with-ai-animated/prompting-matters/Prompting-Matters-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/prompting-matters/Prompting-Matters-v1.mp4) · [English captions](../../output/work-with-ai-animated/prompting-matters/Prompting-Matters-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/prompting-matters/edit-manifest.json)

3:29 · 53 caption cues · 33 scenes. Shipped locally on 2026-12-22. Published and verified.

Follow four prompting moves with an essay, lacrosse trophy and Space Race thesis. Captions correct “Move two” and “Common App.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/prompting-matters/prompting-matters.mp4 from a5e127ef with SHA-256 22f72b3820d15c29f2b2c64fa626ae9d06fa14fffe2079aef633e6cfc2fb0b77. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/prompting-matters/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 33 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 398–407 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 710–719 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1182–1192 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1613–1622 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1916–1925 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2432–2441 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3038–3047 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3614–3623 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4208–4217 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4823–4832 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5171–5180 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5945–5954 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/prompting-matters/prompting-matters.mp4) · SHA-256 `abea9143d26728e83944d34ed7b299bd1ef0b0e2f7acc91857dac8619371e5ab`
- [English captions](../../course-assets/prompting-matters/prompting-matters.en.vtt) · SHA-256 `2af1452682ba525996f3364cbd889fcbd5ed6bba8f7a3f208676e95aaecb4426`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/prompting-matters/Prompting-Matters-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/prompting-matters/prompting-matters.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/prompting-matters/prompting-matters.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
