# Pace of Change · Animation review

[Review the full cut](../../output/editorial-review/index.html?lesson=37&revision=7161bfae9de2&at=0) · [Listen to the new transition](../../output/editorial-review/index.html?lesson=37&revision=7161bfae9de2&at=101) · [Previous video](../../output/editorial-review/navigate-the-future/updated/pacing/pace-of-change.mp4) · [Compare scenes](../../output/editorial-review/navigate-the-future-updated-visuals.html#lesson-37)

This is a targeted revision to the tracker video. The published lesson and video are unchanged. Awaiting David’s review.

## Sources and timing

The previous tracker copy was `output/editorial-review/navigate-the-future/updated/pacing/pace-of-change.mp4` with SHA-256 `8791e1ad58308de9e869fa59d48d6baedbd6385824f6b6a3823c89a08bb89435`. The edit uses the corresponding 48 kHz stereo mix in `tmp/nav-revision/37/pacing/audio.raw` with SHA-256 `8be3bcfb110e6d68558504a401a72be446abb59b62bc8c7c22f303d63d35cec7`. The two previews use the animation in [demo.h](../../output/editorial-review/navigate-the-future/updated/pacing/demo.h). The build checks source digests before rendering. See [manifest](../../output/editorial-review/navigate-the-future/updated/pacing/motion/manifest.json) for candidate hashes and frame boundaries.

Source 0:00–1:44.400 retains its timing. Source 1:44.400–1:49.500 is removed. Source 1:49.500 through the end moves 5.1 seconds earlier. The earlier cut of the repeated third reason is preserved at 2:29.800. No new narration or changes to the written lesson.

| Review time | What students can see |
| --- | --- |
| 0:09.4 | The same Enter key produces an immediate answer in 2023 and a worked comparison in 2026. |
| 0:25 | The original dog comparison stays in place. |
| 0:42 | Older pages fall out as new ones arrive. A larger context window holds a complete series. |
| 1:04.7 | A flight recommendation becomes a booking with approval. Code appears and an error is fixed. |
| 1:19 | Competing companies race as release months change. |
| 1:36 | A sign changes from PRKA to PARK, a stopwatch advances and a stack of coins shrinks. |
| 1:44.4 | “Why so fast?” follows operating cost. |
| 1:49.6 | Spot the wrong label before Cat changes to Dog. |
| 2:01.3 | Pull back from a processor to a rack, then the whole data center. |
| 2:17.7 | A developer requests coding help and a human checks the result. |
| 2:29.8 | The question about AI running the loop itself bridges to the unchanged future concepts. |

## Checks

Both copies decoded to 6,359 frames at 30 fps. All 52 embedded English cues match the updated WebVTT. Reviewed strips at 16 boundaries with no guard warnings. The consecutive high differences on frames 1013–1031 are the previously reviewed dog slide. The source animation and its frame timing are unchanged. The closing and silent URL hold are retained.

The uncompressed audio matches the prior mix outside the removed interval and two 6 ms fades. Listened to the exported transition at 1:44.4 at normal speed. About 0.69 seconds of low-level sound separate “run” and “Why so fast?” with no clipped words. The earlier splice at 2:29.8 has the same mix and spacing as the [previous listening check](../../output/editorial-review/navigate-the-future/updated/pacing/REVIEW.md). The full candidate still needs an end-to-end listening pass before release.

Checked playback and seeking in the tracker at 390 and 1366 px, with and without captions and controls. The transcript has 52 entries, saved notes persist, and the new review checkmark starts unchecked. Supporting frame strips and screenshots are in `tmp/nav-revision/37/pacing/motion`.
