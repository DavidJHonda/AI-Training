# Start Smarter caption corrections

Shipped locally in `27bf0954`, pending batch deployment. The [caption repair](../../output/start-smarter-caption-fixes/repair.py) preserves the prior exports and generates new copies from them. The web player uses the same cache key `20261221captions1` for the updated captions and movie in each lesson.

| Lesson | Start | Correction |
|---|---|---|
| What Is AI? | 1:02.230 | Break after “every day” at 1:03.250. “When you get” now appears with the Netflix example. Reading speed fell from 26.1 to 21.6 characters per second on the first cue. |
| What’s an LLM? | 0:04.120 | Extend “You automatically fill in the blank” from 1.41 to 1.50 seconds. The following cue starts at 0:05.650. |
| What’s an LLM? | 0:44.760 | Preserve the star reveal and extend it from 0.92 to 1.02 seconds. “Once upon a time” begins at 0:45.810. |
| What’s an LLM? | 2:02.370 | Wrap the 43-character caption after “predict” without changing timing. |

The installed and built movies and sidecars match the corrected 720p exports byte for byte. Both sizes retain the approved audio and video streams, verified by separate stream hashes and full decoding. What Is AI? has 4,305 frames and 56 captions. What’s an LLM? has 4,374 frames and 59 captions. The embedded English subtitles match the sidecars. No words changed.

- What Is AI? web SHA-256 `8f391f19d0c49a9beb03bdbf831699f6c30b0efd03ddb3cd5cf8d829fbcbd405`
- What’s an LLM? web SHA-256 `38b656d6e1bf34a7ab2d1e33622daeddecb1d94a9e4015b9f7db1d6dfb85e6cf`

Listened around all four changes. The built course passed targeted checks of active captions and matching highlighted lines, playback through the caption-free ending, the 400 Start Smarter cues, asset integrity, video-first layout and site tests. The Chrome accessibility walkthrough passed at 1440 and 390 pixels across 57 destinations and 53 videos. The test uses integer milliseconds to avoid misclassifying “Nothing.” at exactly 990 ms and waits for the group exercise URL before inspecting a new tab. The 990 ms minimum, 24 characters per second limit and 42 characters per line limit remain in force.
