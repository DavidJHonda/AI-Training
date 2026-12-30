# Lesson 35 · Navigate the Future · Tracker review

Source was the 2:10 tracker build at `output/editorial-review/navigate-the-future/updated/navigate-the-future-opener.mp4`, SHA-256 `fc10122979607bcb6e11733542aa564133d127d404505cd71418fc1ffd5361f7`. The live course and source file are unchanged.

Review file is `output/editorial-review/navigate-the-future/updated/voyage/navigate-the-future-opener.mp4`, SHA-256 `6cd95ee8beeab26e27eaac3700efc1576e0e825e82be0b333df503c1098b4e99`. Check the hash before reusing listening notes. Duration is 113.167 seconds at 30 fps.

## Narration

| Source seconds removed | Review seconds | Result |
|---|---|---|
| 0.250–6.945 | 0.250 | Kept the opening air and started on “The question almost everyone is arguing about right now.” |
| 59.400–64.733 | 52.705 | Removed “They picture a technology…” and joined “modern monsters” to “Meanwhile…” |
| 98.600–103.533 | 86.572 | Removed “That doesn’t mean it keeps…” and moved from “AI is here to stay” to the three questions. |

Heard the new review MP4 at 0–65.7 and 84.4–90.35. All three cut points sound natural with intact words. Completed the remaining listening spans of 65.7–84.4 and 90.35–113.167 in short segments. The coast reveal, three questions, closing lines and silent URL hold are intact. No unheard ranges remain in the review copy. The 1080p master was checked technically without a separate listening pass.

## Picture and export

A spinning compass leads to two futures on one street. An antique chart opens, a sea serpent takes shape and storm gives way to calm. The ship enters fog, discovers a coast and the chart gains new detail. The questions lead to the two-line purple close without a boat.

Inspected sampled scenes and transition frames. The transition checks found no stray frames. Both the 720p review and the 1080p master have 28 embedded cues matching the English VTT. The last 90 frames hold the URL in silence. The local review server returned HTTP 206 for byte ranges.

To rebuild from the project root, run the following after any rebuild of the earlier tracker.

```sh
dir=output/editorial-review/navigate-the-future/updated/voyage
.video-venv/bin/python "$dir/voyage.py" render
.video-venv/bin/python "$dir/inspect_cut.py"
.video-venv/bin/python "$dir/register.py"
```
