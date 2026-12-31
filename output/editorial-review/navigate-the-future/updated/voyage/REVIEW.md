# Lesson 35 · Navigate the Future · Tracker review

Opener shipped locally in `98e04bbd` and queued for batch deployment. [Continue with Loudest Voices](../../../index.html?lesson=36&at=0).

Source was the 2:10 tracker build at `output/editorial-review/navigate-the-future/updated/navigate-the-future-opener.mp4`, SHA-256 `fc10122979607bcb6e11733542aa564133d127d404505cd71418fc1ffd5361f7`. The live course and source file are unchanged.

[Review the illustrated opener](../../../index.html?lesson=35&revision=19f8a3d10cc1&at=0) · [Compare frames](../../../navigate-the-future-updated-visuals.html#lesson-35)

Review file is `output/editorial-review/navigate-the-future/updated/voyage/navigate-the-future-opener.mp4`, SHA-256 `19f8a3d10cc1f083b2bf645261b81ecbb0195c105f774ba09b19efab00112901`. Duration is 118.5 seconds at 30 fps.

## Narration

| Earlier tracker time | Review time | Change |
|---|---|---|
| 0.250–6.945 | 0.250 | Kept the short opening air and the direct question. |
| 59.400–64.733 | 52.705–58.038 | Restored the original explanation of the worrier's fears about jobs, systems and control. No splice within this passage. |
| 98.600–103.533 | 91.905 | Kept the direct transition to the three questions. |

Heard the revised MP4 from 49.1 to 62.9 seconds, including the restored sentence and the turn back to the optimist. Reused the earlier full listening record for 6cd95ee8beea. The retained audio matches at 1.000000 correlation before the restoration (0–52.5) and 0.999979 after (58.2–115.2) with the 160-frame offset. No separate uninterrupted viewing or independent master listen in this pass.

## Picture and export

Compared unbranded frames against What's an LLM?, Avoid Traps and Where AI Works Best. The compass leads to two forecasts on the same illustrated street. A single chart follows the route from uncharted water through both interpretations to the unexpected island. The three questions, closing wording and silent URL hold are preserved.

Both exports decoded through 3,555 frames. All 29 caption cues matched and all 30 transition checks passed. Checked representative scenes throughout and the phone layout with captions.

To rebuild from the project root, run the following after any rebuild of the earlier tracker.

```sh
dir=output/editorial-review/navigate-the-future/updated/voyage
.video-venv/bin/python "$dir/voyage.py" render
.video-venv/bin/python "$dir/inspect_cut.py"
.video-venv/bin/python "$dir/register.py"
```
