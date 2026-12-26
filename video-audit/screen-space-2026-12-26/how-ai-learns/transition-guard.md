# Transition guard

- Result: FAIL
- Video: `output/editorial-review/screen-space/how-ai-learns.mp4`
- Decoded frames: 5968
- Short visual-island limit: 6 frames
- Manual every-frame strip review: REQUIRED

## Boundaries

- PASS — f1053 `gather` — [`boundary-001053-gather.jpg`](boundary-001053-gather.jpg)
- PASS — f1365 `phases` — [`boundary-001365-phases.jpg`](boundary-001365-phases.jpg)
- FAIL — f1770 `training-loop` — [`boundary-001770-training-loop.jpg`](boundary-001770-training-loop.jpg)
  - Possible stale visual: f1766 to f1767 (1 frames)
  - Possible stale visual: f1767 to f1768 (1 frames)
  - Possible stale visual: f1768 to f1769 (1 frames)
  - Possible stale visual: f1769 to f1771 (2 frames)
  - Possible stale visual: f1771 to f1772 (1 frames)
  - Possible stale visual: f1772 to f1773 (1 frames)
  - Possible stale visual: f1773 to f1774 (1 frames)
  - Possible stale visual: f1774 to f1775 (1 frames)
- PASS — f1872 `guess-loop` — [`boundary-001872-guess-loop.jpg`](boundary-001872-guess-loop.jpg)
- PASS — f2247 `guess` — [`boundary-002247-guess.jpg`](boundary-002247-guess.jpg)
- PASS — f2598 `weights` — [`boundary-002598-weights.jpg`](boundary-002598-weights.jpg)
- PASS — f5163 `correction` — [`boundary-005163-correction.jpg`](boundary-005163-correction.jpg)
- PASS — f5205 `wrong` — [`boundary-005205-wrong.jpg`](boundary-005205-wrong.jpg)
- PASS — f5286 `right` — [`boundary-005286-right.jpg`](boundary-005286-right.jpg)
- PASS — f5373 `fixed` — [`boundary-005373-fixed.jpg`](boundary-005373-fixed.jpg)
- PASS — f5461 `chat` — [`boundary-005461-chat.jpg`](boundary-005461-chat.jpg)
- PASS — f5658 `close` — [`boundary-005658-close.jpg`](boundary-005658-close.jpg)
- PASS — f5869 `outro` — [`boundary-005869-outro.jpg`](boundary-005869-outro.jpg)
- PASS — f5878 `hold` — [`boundary-005878-hold.jpg`](boundary-005878-hold.jpg)
