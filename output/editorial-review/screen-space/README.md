# Screen space review

[Compare 25 moments](../screen-space-visuals.html) or [open the tracker](../index.html?lesson=17&revision=space). These are the approved layouts for the Understand AI opener, Probability & Prediction, How AI Learns, Tokens and Beyond the First Answer. The Understand AI opener shipped locally in `a2b01233`. The remaining four shipped locally in `f120dd97`. The slim footer versions superseded these layouts before deployment.

## Rebuild from the installed cuts

Run these commands at the repository root with the local animation projects available. The renderer uses macOS Core Graphics and Core Text.

```sh
.video-venv/bin/python output/editorial-review/screen-space/build.py 17 18 19 20 15
.video-venv/bin/python output/editorial-review/screen-space/check.py
.video-venv/bin/python output/editorial-review/screen-space/review.py
```

Use a single number to rebuild one film or prefix it with `p` for a preview sheet under `tmp/understand-second`. Build before replacing the installed originals. The manifest records the SHA-256 of each original, the 1080p master, the review copy and the English VTT. The checks compare the audio and subtitle packets and timestamps, decode the review frames, and sample the silent outro.

## Review and installation

The tracker keeps previous notes, review decisions and edit history. The layout review has a separate checkbox. Scene buttons and the comparison page use the installed clock. The revised positions of English captions belong to the player. The VTT and embedded subtitles are unchanged.

When a cut is approved, use its `captionLines` from the manifest in the course player, as for Embeddings. Each entry gives the inclusive first cue start, exclusive upper limit in seconds and line position as a percentage. Retire that film’s `spaceReview` flag when updating the tracker status. Check the result with captions and controls at phone width.
