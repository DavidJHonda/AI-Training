# How AI Learns • New sequence

**Shipped locally and queued for batch deployment.** David approved the 2:58 pacing revision. Local commit `9753627b48ca4c186c5612db6942e10871e4c6ad` installs the video, sidecar, offline captions, revised reading lesson and updated graphics. The [release record](release.json) identifies the exact video, captions and retained master.

Installed and built copies match the approved export byte for byte. Listened through the final encoded audio in consecutive excerpts. Checked the visual sequence using the frame samples and boundary strips, plus [phone playback samples](display.jpg). Desktop and phone playback, all 58 transcript and caption cues, duration, credit, silent URL, lesson reading layouts, asset migration checks and site build tests passed. The closed captions have their own space above the video. Paused player controls can temporarily overlap the lower labels.

Video SHA-256 `986c487a3eefba44ea54a3f1d8e992702c99997291f97a01aab394d34445e84c`

Caption SHA-256 `b38d4f6e33e7846f8b88e5aa224bf71a7197efc508effa8c8b4cc4a19ffa3493`

[Tracker](http://127.0.0.1:18974/output/editorial-review/index.html?lesson=19&at=0) · [Earlier candidate](../../output/how-ai-learns-animated/review-08735758/how-ai-learns.mp4) · [Master](../../output/how-ai-learns-animated/review-08735758/how-ai-learns-master-1080p.mp4) · [Transcript](../../output/editorial-review/transcripts/19.txt) · [Checksums](verification.json)

## Current pacing revision

[Review cut 986c487a](../../output/how-ai-learns-animated/review-986c487a/how-ai-learns.mp4) · [Verification](verification-986c487a.json) · [Changed scenes](pacing.jpg) · [Boundary results](transitions-986c487a.json)

The installed cut uses the same approved mix with these changes relative to the 3:02 version below.

- After “images, audio, and video” hold the examples for an extra second at 71.167.
- Remove 74.60–80.80, the recap of the three actions. The original demonstration and closing reminder remain. The phase introduction now leads directly to phase one.
- Add one second at source 157.40, now 152.20, to introduce the warning. “AI can sound right and still be wrong.” appears alone for 2.23 seconds before the question. Hold the heading as the answer appears and the correction replaces the mistaken result.

Both pauses add 48,000 silent samples each. Auditioned the new transitions in the finished review copy at normal speed. No full re-listen of the unchanged passages in this revision. Both exports have 5,334 frames at 30 fps, 58 matching cues, verified voice, slim footer and one silent URL outro. Inspected 43 boundary strips. Eight detector flags cover seven intended color wipes at frames 612, 1640, 2174, 2595, 3348, 3948 and 5032. The window at frame 2165 includes the beginning of the same wipe as 2174. No stray graphics appeared.

## Earlier full animation pass • 08735758

Use the live project in `output/understand-ai-animated/how-ai-learns` and the [approved WAV](../../output/how-ai-learns-animated/narration/How-AI-Learns.wav). The [source hashes](../../output/how-ai-learns-animated/narration/sources.json) cover the installed MP4 in course-assets/how-ai-learns and the two recordings in Prompts. The [audio edit list](../../output/how-ai-learns-animated/narration/edit.json) records source in/out times, pauses and levels. The [narration review](../../output/how-ai-learns-animated/narration/Review.md) describes the three paraphrases accepted with the mix.

- 0:00–0:20. Keep chemistry, code and the essay. Show the first shot hit the front of the rim and the second go through.
- 0:20–0:55. Move directly to the loop. Give students the phrase, the guess and finally the training example. Move the sliders and change the likelihood.
- 0:55–1:11. Pair the model with its examples. Label the examples “Training data.” The narrator describes the sources without saying that term.
- 1:11–1:32. Introduce the phases. Keep arrows for the loop and yellow circles for the phases.
- 1:32–2:38. Return to peanut butter for pretraining. Carry the three headings through the examples. Keep the study tips so students can compare instruction following and usefulness. Omit the second explanation of what changes between phases.
- 2:38–2:52. Correct the multiplication and freeze the same sample weights while the chat uses Spot’s name.
- 2:52–3:02. Match both spoken closing lines. Hold through 2:58.70, dissolve for nine frames and hold the silent URL card for 90 frames.

## Checks

The finished narration is KEEP against the approved cut. Listened through the full encoded audio at normal speed in consecutive excerpts, including every join and the silent ending. No extra pauses, new voice or music. Matched all 60 cues to the approved text and compared embedded timestamps to the sidecar in both exports. Verified identical audio packets between exports and a sample correlation above 0.9997 to the approved voice. Both files have 5,460 frames at 30 fps. The footer matched on all 5,361 teaching frames of both copies.

Reviewed [scene samples](scenes.jpg), the [phone player](phone.jpg) and the 25-frame strips around all 34 declared transitions. Visual review used samples and transition sequences, not uninterrupted real-time playback. The [detector](transitions.json) flagged seven planned wipes. At frames 612, 1640, 2144, 2751, 3504, 4104 and 5158 the colored bands move continuously into the loop, model and data, overview, three phase sections and takeaway respectively. Each settles on the intended scene with no intervening graphic. Other boundaries passed automatically. Tracker checks used a clean profile with saved sample notes, 14 scene jumps, synced captions, separate review status and desktop and phone layouts.

## Reproduction

Run from the repository root with the production fonts, local video environment and tracker server. The caption timing polish on the candidate was applied by remuxing the two exports. The final timings are included in the build source.

```sh
folder=output/editorial-review/understand-ai/numbers
.video-venv/bin/python "$folder/make.py" preview 19
.video-venv/bin/python "$folder/make.py" render 19
.video-venv/bin/python "$folder/make.py" verify 19
.video-venv/bin/python "$folder/learn_boundaries.py"
.video-venv/bin/python "$folder/update.py"
NODE_PATH=$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules node "$folder/verify_tracker.cjs"
```
