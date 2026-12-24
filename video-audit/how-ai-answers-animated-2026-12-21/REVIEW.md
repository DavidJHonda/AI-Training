# How AI Answers · v1 review

[Watch the web copy](../../output/understand-ai-animated/how-ai-answers/How-AI-Answers-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/how-ai-answers/How-AI-Answers-v1.mp4) · [English captions](../../output/understand-ai-animated/how-ai-answers/How-AI-Answers-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/how-ai-answers/edit-manifest.json)

3:39 · 54 caption cues · 40 scenes. Shipped locally on 2026-12-22. Published and verified.

Animate the change in the question mark vector, compare two uses of “and” and build the reply one token at a time. Captions restore the repeated token “You” and correct dog names.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/how-ai-answers/how-ai-answers.mp4 from a5e127ef with SHA-256 d1509c90d2cc2d38c71a0e5efe7d93bcf2e3cdbd632bc1c74b77abebcdfe179e. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/how-ai-answers/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 40 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 594–604 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1849–1858 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2731–2740 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3681–3691 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/how-ai-answers/how-ai-answers.mp4) · SHA-256 `328d8a4bc210edc7b0dee3c6e42f278d185f0ea3dd5055e81ac6022b6ee08859`
- [English captions](../../course-assets/how-ai-answers/how-ai-answers.en.vtt) · SHA-256 `7ea2bc9bc5eb164e2bebdf6f0e64451c96f1e4c2db8c0cf6e21bcf3981622452`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/how-ai-answers/How-AI-Answers-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/how-ai-answers/how-ai-answers.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/how-ai-answers/how-ai-answers.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
