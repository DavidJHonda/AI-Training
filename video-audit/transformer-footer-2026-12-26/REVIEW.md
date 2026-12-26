# Transformer · Slim footer release

David approved the complete review cut. Shipped locally in `a72e5bcff945ace83f5b87dc62d89c47f4d701de` on December 26, 2026. Queued for batch deployment.

[Approved export and rebuild instructions](../../output/editorial-review/understand-ai/layout/README.md) · [Checksums and caption positioning](../../output/editorial-review/understand-ai/layout/manifest.json) · [Transition report](guard/transition-guard.md)

The course and build copies of `course-assets/transformer/transformer.mp4` and the English sidecar match the review. The previous published video is retained under `output/editorial-review/understand-ai/second/published/`. The 1080p master stays with the project.

- MP4 SHA-256 `0bc5817d87c8f30a45f4fa431b677423779257d6caae60b07b15c14d42c90915`
- English WebVTT SHA-256 `a6b06f8273167369874d8d3bf556d6ef23d7c96921a0adde39abbec46ef0b4a7`
- 7,773 frames at 30 fps, 4:19 on the lesson page, 59 English cues. The footer is present for all 7,674 teaching frames. The 99-frame ending includes a nine-frame dissolve and three seconds of silent URL card. The final decoded three seconds have zero peak amplitude.
- Audio and embedded subtitle packets match the previous header review. No further narration edits or new full listening pass during installation.
- Nine of twelve transition windows passed automatically. The detector flagged frames 3326–3329 and 3331–3335 around frame 3330, frames 3331–3335 in the overlapping frame 3342 window, and frames 4590–4593 and 4595–4599 around frame 4594. Frame inspection confirmed two continuous intentional color wipes with no stray graphic.
- Passed the asset migration hash check, video-first layout test, site build, site build tests and local captions test. Chrome at 390 and 1366 pixels verified file playback, credit, runtime, cue placement, transcript, seeking and the ending. The cleanup dry run found no render scratch to delete.

The other four Understand AI footer cuts are for review only.
