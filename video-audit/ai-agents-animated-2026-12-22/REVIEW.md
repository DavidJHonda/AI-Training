# AI Agents · v1 review

[Watch the web copy](../../output/navigate-the-future-animated/ai-agents/AI-Agents-v1-720p.mp4) · [1080p master](../../output/navigate-the-future-animated/ai-agents/AI-Agents-v1.mp4) · [English captions](../../output/navigate-the-future-animated/ai-agents/AI-Agents-v1-720p.en.vtt) · [Scene map](../../output/navigate-the-future-animated/ai-agents/edit-manifest.json)

3:25 · 50 caption cues · 30 scenes. Shipped locally on 2026-12-22. Published and verified.

The layout mockup moves the transcript next to the lesson. The four-step diagram shows a failed check returning to planning. Captions restore “through” and remove a duplicate “you.” At 2:37 the opening of “dissects” was unclear in the recording. The first syllable now uses 120 ms from “digital” at 2:44 in the same take. No timing moved. The repaired phrase was also checked at normal speed.

## Sound and timing

The original voice and narration timing are preserved. The source was course-assets/ai-agents/ai-agents.mp4 from a5e127ef with SHA-256 bc7038ea35c1a1e8b7554445f879f10e6d94030d52528f2a75fd2e365e38856c. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record](../../output/navigate-the-future-animated/ai-agents/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the 30 boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. The low-motion interval from 122.3 to 129.0 seconds keeps the material visible during the explanation. The low-motion interval from 154.0 to 161.0 seconds keeps the material visible during the explanation. The low-motion interval from 161.7 to 168.0 seconds keeps the material visible during the explanation. The low-motion interval from 168.7 to 175.7 seconds keeps the material visible during the explanation. The low-motion interval from 177.0 to 183.0 seconds keeps the material visible during the explanation.

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

- Frames 1785–1794 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.
- Frames 4275–4284 · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.

## Local release · 2026-12-22

David approved shipping all nine Navigate the Future videos. Commit `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` installs the approved 720p movie and matching English track with a fresh cache key, current duration, credit, visual description and synchronized transcript. Public deployment verified below.

- Installed movie [in course](../../course-assets/ai-agents/ai-agents.mp4) · SHA-256 `074d72ed104e89060803c6da9075358f11fc4a73272725bacc3b3268315d8c3a`
- [English captions](../../course-assets/ai-agents/ai-agents.en.vtt) · SHA-256 `82693838398b8fe1cf4221101cd188492c70dc7133cdb70185331ce2f040876c`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/navigate-the-future-animated/ai-agents/AI-Agents-v1-720p.mp4)

Narration verdict KEEP. The reviewed files match the local release commit and site build byte for byte. The earlier listening and sampled visual review apply to those exact files. All nine movies played from start to finish in Chrome at accelerated speed in an automated check. The course playback tests checked 490 cues, transcript seeking, duration and credit at 1366 and 390 pixels in the built course and 320 pixels from disk. Browser end frames matched the standard URL card. No unresolved joins. No eligible audit scratch remained.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs` and local Playwright checks in `output/navigate-the-future-animated/work/` using `ship-test.cjs` and `full-play.cjs`.

## Public release

Pushed `a53c072d1d6ad98e5029b341ec5cfd61e7a84875` to origin/main. At 2026-12-22T16:29:55.094469+00:00 the [course](https://besmarterthanthetool.com/course) served the approved lesson reference. The complete [video](https://besmarterthanthetool.com/course-assets/ai-agents/ai-agents.mp4?v=20261222animated1) and [English captions](https://besmarterthanthetool.com/course-assets/ai-agents/ai-agents.en.vtt?v=20261222animated1) matched the SHA-256 values in the local release record.
