# Understand AI · v1 review

[Watch the web copy](../../output/understand-ai-animated/understand-ai-opener/Understand-AI-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/understand-ai-opener/Understand-AI-v1.mp4) · [English captions](../../output/understand-ai-animated/understand-ai-opener/Understand-AI-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/understand-ai-opener/edit-manifest.json)

1:15 · 19 caption cues · 12 scenes. Shipped locally on 2026-12-22. Published and verified.

Compare a strong calculus answer with an elementary arithmetic slip. Lift the hood on the machine and introduce the three questions that guide the section.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/understand-ai-opener/understand-ai-opener.mp4 from a5e127ef with SHA-256 c88c63ca307c713aa7d037238918462a5c5e4c92a64260e82053c9e5ac1c92ac. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/understand-ai-opener/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 12 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 632–641 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1644–1654 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/understand-ai-opener/understand-ai-opener.mp4) · SHA-256 `5f1267c76a3b0cb296e9afa050d8ad130f7c9c86ad6458b4dbd5e412c639bfa6`
- [English captions](../../course-assets/understand-ai-opener/understand-ai-opener.en.vtt) · SHA-256 `581cf4d2549380c8156a60c5b39b9ffe95955883a36f681a0bcb074261fac0c7`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/understand-ai-opener/Understand-AI-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/understand-ai-opener/understand-ai-opener.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/understand-ai-opener/understand-ai-opener.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
