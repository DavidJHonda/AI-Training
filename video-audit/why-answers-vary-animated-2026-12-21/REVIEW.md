# Why Answers Vary · v1 review

[Watch the web copy](../../output/understand-ai-animated/why-answers-vary/Why-Answers-Vary-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/why-answers-vary/Why-Answers-Vary-v1.mp4) · [English captions](../../output/understand-ai-animated/why-answers-vary/Why-Answers-Vary-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/why-answers-vary/edit-manifest.json)

3:05 · 42 caption cues · 21 scenes. Shipped locally on 2026-12-22. Published and verified.

Show five draws from one distribution and compare all three temperature settings. Spot has a starting probability of 22%, low-temperature probability of 36% and high-temperature probability of 16%. Captions correct “100 tries.”

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/why-answers-vary/why-answers-vary.mp4 from a5e127ef with SHA-256 dac4a6939ee3985fa15f9c1777a603634eebb8647194ff90373f3a7869fa9ddc. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/why-answers-vary/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 21 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 1037–1046 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2820–2829 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3704–3713 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/why-answers-vary/why-answers-vary.mp4) · SHA-256 `3ae4fb0a3ea784411e23fd1210d8a10ea27d30ff37935cd3ca645c7d218c7477`
- [English captions](../../course-assets/why-answers-vary/why-answers-vary.en.vtt) · SHA-256 `12b0d12fa24a129add4c8d618a7cfb426d1cab284a21b4285f002e54bcf52314`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/why-answers-vary/Why-Answers-Vary-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/why-answers-vary/why-answers-vary.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/why-answers-vary/why-answers-vary.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
