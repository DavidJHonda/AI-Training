# Build Your Skills · v1 review

[Watch the web copy](../../output/build-your-skills-animated/build-your-skills-opener/Build-Your-Skills-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/build-your-skills-opener/Build-Your-Skills-v1.mp4) · [English captions](../../output/build-your-skills-animated/build-your-skills-opener/Build-Your-Skills-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/build-your-skills-opener/edit-manifest.json)

1:38 · 23 caption cues · 11 scenes. Shipped locally on 2026-12-22. Published and verified.

A bicycle and an ice skate share the same balance skill. School, work and daily life show where practice carries over. The caption at 0:12 now reads “abandoned.”

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/build-your-skills-opener/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 Balance on a bicycle · RICH
- 0:15 Transfer to skating · TAUGHT
- 0:26 Practice builds the skill · RICH
- 0:36 Thinking, collaboration, creativity and curiosity · TAUGHT
- 0:49 Transfer to school, work and daily life · TAUGHT
- 1:01 Choices, questions and judgment · TAUGHT
- 1:12 Shared introduction and three questions · TAUGHT
- 1:29 The skills stay with you · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/build-your-skills-opener/build-your-skills-opener.mp4 from aa45968f with SHA-256 039500c58c0df40485b4031c6e171ec7a4a81538ffd9eec628c5bbf6a1b08334. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/build-your-skills-opener/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 11 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 470–479 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1082–1091 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1829–1838 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/build-your-skills-opener/build-your-skills-opener.mp4) · SHA-256 `833c0b8e848cf7802fdd8db5b0a3fc7d320d48408c4ba42905b75cd159c13648`
- [English captions](../../course-assets/build-your-skills-opener/build-your-skills-opener.en.vtt) · SHA-256 `86358a15da68e1a8ce7bbc794859dd7a62f40dbededa08fadbf49b6cfb07cab4`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/build-your-skills-opener/Build-Your-Skills-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/build-your-skills-opener/build-your-skills-opener.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/build-your-skills-opener/build-your-skills-opener.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
