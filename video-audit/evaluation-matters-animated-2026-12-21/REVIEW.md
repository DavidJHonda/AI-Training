# Evaluation Matters · v1 review

[Watch the web copy](../../output/work-with-ai-animated/evaluation-matters/Evaluation-Matters-v1-720p.mp4) · [1080p master](../../output/work-with-ai-animated/evaluation-matters/Evaluation-Matters-v1.mp4) · [English captions](../../output/work-with-ai-animated/evaluation-matters/Evaluation-Matters-v1-720p.en.vtt) · [Scene map](../../output/work-with-ai-animated/evaluation-matters/edit-manifest.json)

3:54 · 57 caption cues · 38 scenes. Shipped locally on 2026-12-22. Published and verified.

Check a multiplication answer, recalculate ticket costs and weigh the consequences of a bad recommendation. Captions remove a spurious repeated sentence and correct “riding,” “you’re unsure an answer” and punctuation. The audio fades to silence from 229.190 to 229.245 seconds after the last word to remove ticking. The new ending was checked at normal speed.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/evaluation-matters/evaluation-matters.mp4 from a5e127ef with SHA-256 1d861ec8762e9756f17da06eef4f4505edd14de9f22b76039d29369ea7f2095d. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/work-with-ai-animated/evaluation-matters/timeline.json).

## Review evidence

The narration was reviewed at 1.65× with selected passages checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 38 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The pause from 116.3 to 122.3 seconds gives the viewer reading time.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 332–341 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 980–989 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1304–1313 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1754–1763 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2349–2359 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3016–3025 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3669–3678 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4580–4589 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5169–5179 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5615–5624 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 5903–5912 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 6644–6653 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping the eight Work With AI lesson videos. Commit `f4010955fdb2c465836bad42126d8679f59596bf` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. The separate opener retains its original video and transcript layout. Public deployment verified below.

- Installed [course movie](../../course-assets/evaluation-matters/evaluation-matters.mp4) · SHA-256 `97e2c271e81261b8c965d7012078515243609f1225c3076e48fd89cb9408e5a4`
- [English captions](../../course-assets/evaluation-matters/evaluation-matters.en.vtt) · SHA-256 `b12f2ccfc35f3ffa2793c3881d419600a9ed7b52dccdacc205b3f7a674b84f4c`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/work-with-ai-animated/evaluation-matters/Evaluation-Matters-v1-720p.mp4)

Narration verdict KEEP. The approved review package, course build and local release commit contain identical video and caption files. The listening and sampled visual checks above apply to these exact files. All eight videos played through without interruption in an automated accelerated Chrome check. Tested the course at 1366 and 390 pixels over loopback and 320 pixels from disk, including all 418 cues, transcript seeking, credits, displayed durations and browser end frames. The entire 90-frame hold matched the URL card. No unresolved joins or eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and local playback scripts `ship-test.cjs` and `full-play.cjs` in `output/work-with-ai-animated/work/`.

## Public release

Pushed `f4010955fdb2c465836bad42126d8679f59596bf` to origin/main. At 2026-12-22T16:42:35.312577+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/evaluation-matters/evaluation-matters.mp4?v=20261222work1) and [English captions](https://besmarterthanthetool.com/course-assets/evaluation-matters/evaluation-matters.en.vtt?v=20261222work1) matched the SHA-256 values in the local release record.
