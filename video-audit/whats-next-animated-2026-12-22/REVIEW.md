# What’s Next? · v1 review

[Watch the web copy](../../output/build-your-skills-animated/whats-next/Whats-Next-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/whats-next/Whats-Next-v1.mp4) · [English captions](../../output/build-your-skills-animated/whats-next/Whats-Next-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/whats-next/edit-manifest.json)

3:01 · 46 caption cues · 18 scenes. Shipped locally on 2026-12-22. Published and verified.

Basketball practice leads to a career decision. A teacher, an electrician and a graphic designer illustrate how tasks in the same job can change differently. Four moves give students a place to start.

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/whats-next/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 Practice and joining a league · RICH
- 0:29 Careers are collections of tasks · TAUGHT
- 0:45 Teaching · RICH
- 1:02 Electrical work · TAUGHT
- 1:17 Graphic design · TAUGHT
- 1:33 Transferable skills and exploring possibilities · TAUGHT
- 1:54 Learn from people working in the field · TAUGHT
- 2:07 Develop depth · TAUGHT
- 2:21 Make something real and keep proof · TAUGHT
- 2:33 Take responsibility · TAUGHT
- 2:45 Judgment, learning and action · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/whats-next/whats-next.mp4 from aa45968f with SHA-256 6f63a81571523de73159699b083c64d0b99217812deb0795ac093d9bd2f4f573. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/whats-next/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 18 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 477–487 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1344–1353 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2775–2784 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3419–3428 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4212–4221 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4938–4947 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/whats-next/whats-next.mp4) · SHA-256 `e7cc1df42a80a63cd4ced46200ea0d3ed673cba1a56a27baebc75fdd4467b21b`
- [English captions](../../course-assets/whats-next/whats-next.en.vtt) · SHA-256 `6d0c5b30082c2ff834a06e4b13598e2141e81b6cb4ce78cb2ff6cc8cdabbe74b`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/whats-next/Whats-Next-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/whats-next/whats-next.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/whats-next/whats-next.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
