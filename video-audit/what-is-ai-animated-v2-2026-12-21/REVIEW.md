# What Is AI? • Version 2

Narrow timing and narration edit to the [first animation](../what-is-ai-animated-2026-12-21/REVIEW.md). The owner requested a faster visual list in place of the ten spoken examples. The change applies only to this cut. No installation or publishing.

The progress indicator starts filling at 18.64 seconds and finishes before the list. The ten illustrated rows enter at frames 597 through 696, eleven frames apart. The original wipe into the definition now centers at 24.36 seconds. The definition and everything afterwards advance 348 frames. No change to the later choice of topic.

The [edit list](edits.json) uses the same recordings as the first cut. The speech ends with “a list in seconds” and resumes at “AI is software.” The new 2.79 seconds of inserted silence sit between retained source pauses. The two 40 ms edges measured −75.7 and −81.8 dBFS RMS. The clean voice track matches v1 sample for sample through 21.32 seconds and from 24.40 seconds to the end, accounting for the offset. Listened to the edited web copy from 16.3 through 29.3 seconds. Both joins sound clean. The unaffected remainder was compared programmatically, without another full listening pass.

Both encodes decoded to 4,305 frames. Both 56-cue subtitle tracks match their English sidecars. The question and definition captions leave the list clear. The end card still holds in silence for 90 frames after the nine-frame dissolve. Compared web frames before and after the affected sequence against v1 at 160 × 90. Maximum frame mean absolute difference was 0.77 on the 0–255 scale.

Inspected the encoded list and condensed strips from all 36 [transition checks](transition-guard.md). The detector flagged only the seven intentional stripe wipes. Manual findings follow.

| Flagged frames | Visual result |
|---|---|
| 424–434 | Desk to chat, clean wipe |
| 727–736 | Completed list to definition, clean wipe |
| 1371–1380 | Notebook to two jobs, clean wipe |
| 2032–2042 | Recommendation to generation, clean wipe |
| 2630–2639 | Song comparison to apps, clean wipe |
| 3830–3839 | Chat to takeaway, clean wipe |
| 4041–4050 | Course focus to notebook, clean wipe |

## Local installation

David approved the shorter version. Installed locally in commit `29f1432a` and queued for batch deployment. No push or deployment.

- The installed and built copies match `output/what-is-ai-animated-v2/What-Is-AI-v2-720p.mp4` byte for byte. SHA-256 is `ff1a4205a6aec67a5fa7f4d9e9c1b9e8b8dd8c4258b47c83d968f9ea809bb3cd`.
- The sidecar matches the approved cues with the final blank line removed. Its installed SHA-256 is `8bc78ea5ad71f036944883581ef1517263e7be175120400bd6edbf1d407d4122`.
- The llms entry uses cache key 20261221animated2, shows 2:24 for 143.5 seconds, and credits OpenAI Codex and NotebookLM. The transcript describes the unspoken list separately.
- Asset verification with migration hashes, video layout, site build and built-file tests passed. Chrome played the local built lesson, loaded 56 captions, showed no spoken cue during the list or silent end card, and displayed the definition and closing question at the expected times. Checked the complete transcript against the approved VTT and played through the ending.
