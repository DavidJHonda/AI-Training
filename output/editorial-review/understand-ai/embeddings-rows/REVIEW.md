# Embeddings · Row comparison

[Tracker](../../index.html?lesson=21&revision=rows) · [New video](embeddings.mp4) · [Earlier cut](../embeddings-detail/embeddings.mp4) · [Captions](embeddings.en.vtt) · [Transcript](../../transcripts/21.txt) · [Source hashes and timing](manifest.json)

Shipped locally in `034e03da855c768729b61da798f6092a937528f7` and queued for batch deployment. Runtime 3:03. This revision starts with the original unspliced “AI converts text into tokens” and retains the earlier pause correction. The opening consonant of the preceding word stays out of the edit. The original AI vowel starts approximately a quarter second after playback begins.

At 1:49, the cat example stands alone so “That row is called an embedding” points to a single row. At 1:57.47 the edit skips the comparison-table sentence, joining two quiet handles. Coke appears with “One row per drink.” At 2:00, “One row per token” joins it. The next scenes handle dimensions, learned values and named traits separately.

Both renders decoded all 5,482 frames and matched all 45 English cues. Heard the new opening and the full transition from the definition through both examples. This was a focused review of the revised passages. A continuous full-length watch was outside this edit.

[Transition detector](guard/transition-guard.md) passed 13 boundaries and flagged two planned wipes. Inspected each strip. Frames 3281–3290 show a continuous wipe from drinks to cat. Frames 4783–4792 show the same wipe from the two rows to the word fragments. Both passed manual review. No stray frames were present.

Use the project Python environment from the repository root for build.py and check.py in this folder. Run transitions.sh with Bash. Refresh the tracker and comparison using the sibling second/tracker.py and second/compare.py. The retained master is output/understand-ai-animated/embeddings/review-v4.mp4. The tracker positions optional captions with captionLines. The installed course player uses the same positions. Installed movie SHA-256 `10beb4abc7a2f5958d7b06a0f66c19d48926e3f436d49e9c930077615befc408`.
