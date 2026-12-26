# Embeddings · Local detail review

[Cut and scene guide](../../output/editorial-review/understand-ai/embeddings-detail/REVIEW.md) · [Transition report and frame strips](../../output/editorial-review/understand-ai/embeddings-detail/guard/transition-guard.md) · [Manifest](../../output/editorial-review/understand-ai/embeddings-detail/manifest.json)

This is a targeted revision awaiting review. The earlier review SHA-256 is `df007fe430209f67d6e923da5b364a7cc207a664e8db5baf71157df222f96e63`. The new review SHA-256 is `22ec0873e7f007ee42c45726d7e03c5e9602703b802eee46da2240584242308d`. The installed lesson remains unchanged.

Both 30 fps files decoded through frame 5,659. All 46 embedded English cues agree with the sidecar and revised transcript. The edit retains the narrator and uses the approved word edit at 0:01 and a 16 ms blend within the added silence at 1:28.90. Heard both edits in context and both closing lines. The ending matches the lesson. The last three seconds are silent. A continuous full-length listening review was outside this repair.

The detector passed 13 of 15 boundaries. Inspected the frame strips including the two flagged wipes. No stale frames appeared. The automatic report retains both flags.

- Frames 3322–3331. The original diagonal color wipe moves continuously from the three drinks to the single Coke row. Manual pass.
- Frames 4961–4970. The original diagonal color wipe moves continuously from the two examples to “unbelievable.” Manual pass.

Checked the tracker in Chrome at 390 and 1366 pixels, including playback, transcript, earlier-cut links, the closing cue and paused controls. Caption placement in these scenes is a tracker setting. Carry it into the course player when approved for release. The tracker keeps a separate optional cut at 1:58 for review.

## Superseding review cut

The [3:03 revision](../../output/editorial-review/understand-ai/embeddings-rows/REVIEW.md) supersedes the 3:09 cut above. It uses the intact voice from “AI converts,” removes the comparison-table sentence and presents one row per drink, then one row per token. The tracker retires the resolved 1:58 note and links to the earlier review. Verified both desktop and phone playback, 45 caption cues, the transcript and the updated scene links. David approved this cut.

## Local release

Shipped locally in `034e03da855c768729b61da798f6092a937528f7` and queued for batch deployment. The installed 3:03 movie and VTT match the approved review and local build byte for byte.

- Movie SHA-256 `10beb4abc7a2f5958d7b06a0f66c19d48926e3f436d49e9c930077615befc408`
- English captions SHA-256 `dab3d439e06102e50f5261af9e5856d9510490b8c8261130a0e7b3709496cab6`
- Asset, layout, build and public-file checks passed. Chrome at 390 and 1366 pixels loaded all 45 cues, grouped into 43 transcript buttons with identical words. Verified cue placement against the tracker, seeking, credit, duration and playback through the silent URL card. The paused player places the captions between the examples.
