# Tokens · v1 review

[Watch the web copy](../../output/understand-ai-animated/tokens/Tokens-v1-720p.mp4) · [1080p master](../../output/understand-ai-animated/tokens/Tokens-v1.mp4) · [English captions](../../output/understand-ai-animated/tokens/Tokens-v1-720p.en.vtt) · [Scene map](../../output/understand-ai-animated/tokens/edit-manifest.json)

3:22 · 49 caption cues · 30 scenes. Shipped locally on 2026-12-22. Published and verified.

Split unbelievable into the three chunks from the course and show their IDs. The address, leading spaces and eight web address tokens follow the lesson. The new mix fades out after math to remove the repeated sound in the old tail.

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was course-assets/tokens/tokens.mp4 from a5e127ef with SHA-256 2eee4b7c2519091fe63c759f9873c93b7bde242161c7875c3121b9bb79ff7433. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/understand-ai-animated/tokens/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 30 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 692–701 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1382–1391 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3422–3431 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4067–4076 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4733–4742 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Understand AI opener and nine lessons. Commit `991c25fd1599cf20a7c36f02d4061342e319a221` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/tokens/tokens.mp4) · SHA-256 `7149b77616a186b7a9f364116d4ff7a76bd9416781320d7279fc1b46da0ed989`
- [English captions](../../course-assets/tokens/tokens.en.vtt) · SHA-256 `cf2497dc35f16963ecf00c2365556974a13e92ae4314f305e39bd25c510aee67`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/understand-ai-animated/tokens/Tokens-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All ten movies played through in an accelerated automated Chrome test. Tested transcript seeking, 456 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Layers activity was left unchanged. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs` and the local Playwright checks in `output/understand-ai-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `991c25fd1599cf20a7c36f02d4061342e319a221` to origin/main. At 2026-12-22T16:53:32.626337+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/tokens/tokens.mp4?v=20261222understand1) and [English captions](https://besmarterthanthetool.com/course-assets/tokens/tokens.en.vtt?v=20261222understand1) matched the SHA-256 values in the local release record.
