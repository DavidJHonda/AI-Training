# AI is Different • Animated v2

Narrow edit of the [original animated review copy](../ai-is-different-animated-2026-12-21/REVIEW.md). The [player](../../output/start-smarter-animated/index.html) and local review ZIP use v2. No change to the course lesson, installed movie or captions. No deployment. 

## Revised playlist example

The [sequence](../../output/start-smarter-animated/ai-is-different/v2/Playlist-comparison.mp4) covers 2:23.47–3:36.83. Both formats stay in place throughout. The handwritten note comes directly from the right panel of the on-page [lesson image](../../course-assets/ai-is-different/ai-is-different-playlist-formats.jpg). Its arrows, edits and handwriting remain visible from the start. The animated table has the same three songs and order as the page.

| Output | Treatment |
|---|---|
| 2:23 | Highlight rows and columns while the complete note remains visible. |
| 2:38 | Shift attention to the handwriting and connect its first and last cues with the corresponding rows. |
| 2:51 | After “make sense of it” go directly to “Notice that the song Shake It Off is just crossed out with a pen stroke.” Mark the strike and keep the follow-up question. |
| 3:00 | Mark the clues that support the explanation of learned patterns. |
| 3:13 | Keep both panels visible through the comparison with the password check. |
| 3:28 | Show a plausible mistake by adding the crossed-out song as a fourth entry. Draw attention to the mismatch and the last-song arrow. |
| 3:37 | Return to the unchanged record animation and required closing words. |

## Sound and checks

Kept the same source, Prompts/ai-is-different-v17.mp4. Removed v1 2:51.210–3:23.810, equivalent to source 175.000–207.600s. Duration saved 32.600s. [Removed dialogue and silence measurements](dialogue-cut.txt). The retained PCM matches v1 outside the two 10 ms join ramps. No inserted pause. FFmpeg silencedetect at −45 dBFS measured the natural gap across the join from 170.769 to 171.535s. Listened through the scene preview and checked the encoded web join in context. No clipped words or break heard. The [timed dialogue](../../output/start-smarter-animated/ai-is-different/v2/AI-is-Different-v2-720p.en.vtt) matches the earlier wording with only that block removed.

Both [exports](checks.json) decode to 6,777 frames at 30 fps and match the 68 English cues. Checked the header, nine-frame dissolve and 90 silent end frames. Inspected [sampled scenes](comparison.jpg) and [every boundary strip](cuts.jpg). This was targeted review of the change. The full unchanged sections were not re-auditioned. The [detector](transition-guard.md) passed 26 boundaries including the dialogue edit. Its six flags are the planned stripe wipes.

| Frames | Detector | Visual finding |
|---|---|---|
| 818–827 | Possible stale frame | Traditional software introduction, clean stripe wipe |
| 1376–1385 | Possible stale frame | Calculator example transition, clean stripe wipe |
| 2528–2537 | Possible stale frame | Learned patterns introduction, clean stripe wipe |
| 2871–2881 | Possible stale frame | Kitchen entry, clean stripe wipe |
| 4292–4301 | Possible stale frame | Kitchen to side-by-side playlist, clean stripe wipe |
| 6509–6518 | Possible stale frame | Playlist to closing record, clean stripe wipe |

## Local installation

David approved v2. Shipped locally in commit `404925de` and queued for batch deployment. No push or deployment. The course and build match the approved 720p MP4 and VTT byte for byte.

- Movie SHA-256 `d160f71ffa6801ff1c8daadff38f86eaa77686562febfec06133d8934e8a6336`
- English VTT SHA-256 `75eb652bd5cd4be41394006b6d2376d9fcb1ef51cd4a972ba58722600b379f12`
- The aivscode entry uses 20261221animated2, rounds 225.9 seconds to 3:46, credits Codex and NotebookLM and describes the revised fourth-track mistake.
- Migration hashes, asset verification, lesson layout, site build and distribution checks passed. Tested both this lesson and What Is AI? in the local built course using Chrome. Checked the source, credit, transcript, 68 captions, timing around the cut, final line and caption-free outro. Chrome can raise captions over the bottom row when playback controls are showing. The approved media is unchanged.
- The cleanup dry run found no eligible scratch files.
