# Curiosity · v1 review

[Watch the web copy](../../output/build-your-skills-animated/curiosity/Curiosity-v1-720p.mp4) · [1080p master](../../output/build-your-skills-animated/curiosity/Curiosity-v1.mp4) · [English captions](../../output/build-your-skills-animated/curiosity/Curiosity-v1-720p.en.vtt) · [Scene map](../../output/build-your-skills-animated/curiosity/edit-manifest.json)

3:05 · 47 caption cues · 17 scenes. Shipped locally on 2026-12-22. Published and verified.

Replay the blocked play to find a new opening. The feedback example turns vague criticism into a useful question. The last example makes a new control appear in an otherwise familiar interface. Removed a duplicate fragment in the caption about narrowing a feed.

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script](../../output/build-your-skills-animated/curiosity/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

- 0:00 Defended play and replay · RICH
- 0:24 Interest and lifelong learning · TAUGHT
- 0:35 Check persuasive claims and explore everyday systems · RICH
- 1:08 Ask questions about feedback · TAUGHT
- 1:26 Explore and learn as you live · TAUGHT
- 1:47 Choose relevant changes · TAUGHT
- 2:04 Regular use, occasional checks, a reliable source and other people · TAUGHT
- 2:55 Keep asking questions · TAUGHT

## Sound and timing

The spoken performance runs continuously. The source was course-assets/curiosity/curiosity.mp4 from aa45968f with SHA-256 c818f39e5c28364fe9eaf18fd88cadeeb514171e5e174c3113710a5a189d76e2. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/build-your-skills-animated/curiosity/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 17 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. 

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide](../../output/build-your-skills-animated/README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

- Frames 702–711 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 1051–1060 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 2580–2589 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3189–3198 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 3828–3837 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4512–4521 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `24ca50193a95ed07de5f5cb159373ae5d72983c8` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment verified below.

- Installed [course movie](../../course-assets/curiosity/curiosity.mp4) · SHA-256 `5eb2891c53490e210a6639071fe0b5aeef2265a54f8ebc94484612c257f6b185`
- [English captions](../../course-assets/curiosity/curiosity.en.vtt) · SHA-256 `5bc991ff6eba30a72bb3ebc4486fe2a023889541fe4d9a29bce6d7c7d9b81045`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/curiosity/Curiosity-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.

## Public release

Pushed `24ca50193a95ed07de5f5cb159373ae5d72983c8` to origin/main. At 2026-12-22T17:42:50.947857+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/curiosity/curiosity.mp4?v=20261222skills1) and [English captions](https://besmarterthanthetool.com/course-assets/curiosity/curiosity.en.vtt?v=20261222skills1) matched the SHA-256 values in the local release record.
