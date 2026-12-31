# Loudest Voices · What’s in your hands?

[Play the installed cut at 1:41](../../../index.html?lesson=36&revision=ef634946f2c4&at=101) · [Check the earlier pause](../../../index.html?lesson=36&revision=ef634946f2c4&at=85) · [Previous review](../narration-2/short-pause/REVIEW.md) · [Portrait credits](../REVIEW.md)

The approved 2:37 video shipped locally in `a11750bd` and queued for batch deployment. It retains the 0.99 second gap after “What do these two have in common?” and seven Narration-2 lines. The written lesson remains unchanged.

## Edit

The source is `output/editorial-review/navigate-the-future/updated/headlines/narration-2/short-pause/loudest-voices.mp4` with SHA-256 `606cdee808b4299b0d5b171692445d9e5dc3e506d989a1f388522f34baa1f4b9`. Removed the open mic introduction and its illustration at source 103.633–106.967. The narrator moves directly from “That’s where to put your energy” into the first comparison. Both sides remain in place for each example. One number identifies each pair, and the underline and movement shift to the student's choice.

| Start | Out of your hands | In your hands |
| --- | --- | --- |
| 1:44 | How AI changes future jobs | Go deeper in a subject you care about. |
| 1:53 | How quickly AI changes | Stay curious. Keep the tools that work. |
| 2:00 | How much work AI produces | Practice coming up with original ideas. |
| 2:07 | How other people use AI | Choose how you use AI and work with others. |
| 2:17 | What the next headline predicts | Start making something real. |

The closing begins at 2:25. The final message and silent URL hold are unchanged.

## Checks

Web SHA-256 `ef634946f2c4a629d4ac3ea3f95141859fad0d9eb0d9d27c2fdb57058c1eef50`. Master SHA-256 `e4f74aa196c4476793f67c12bac6e8035dd08b1417b77d5e729b12983ec00f8c`. English VTT SHA-256 `23bbb68eed83c0adbba95df95619337c39056d7d9901284fdc18b6e8feed615f`.

Both exports decoded with 4,708 frames and 43 matching English cues. Split the cues at the move from jobs to the pace of change and at the contrast between other people’s decisions and your own. All 40 transition checks passed. Inspected strips around the new scenes and closing. Listened at 100.65–112.63 including the new join. All other speech matches the prior listening records exactly in PCM outside the two 6 ms fades. The master shares the encoded web audio. No separate master listen or new uninterrupted screening of unchanged material. Scratch, alignment and proofs are in `tmp/nav-voyage/36/studio/hands`.

Run `build_pairs.py render` with the project video environment at the repository root, followed by this folder's `register.py`. Rebuild the parent illustrated and two narration edits first if their source files or PCM are missing.

At normal speed, both the desktop and phone tracker checks played the shorter question and the new sequence from 100.5 seconds to the end with captions, no dropped frames and no player errors. The earlier review mark and a test note were preserved separately.
