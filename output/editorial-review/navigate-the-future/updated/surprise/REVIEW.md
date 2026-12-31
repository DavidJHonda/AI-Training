# Where Will AI Land? · Two forecasts

[Watch from the start](../../../index.html?lesson=40&at=0) · [AI tutor](../../../index.html?lesson=40&at=129.32) · [Prior review](../where-will-ai-land.mp4) · [English captions](where-will-ai-land.en.vtt)

Both forecasts can be plausible and still miss a use that a student invents. A student asks a tutor for one deliberate mistake, finds the discount error and explains the answer. The third route represents practice spotting errors. The tutor is playing a role in this exercise.

The recording plan is in tmp/nav-revision/40/rolls/REVIEW.md. The video script is lessons/where-will-ai-land-video.md. David accepted the conversational wording of the three takes. The prior reading, including GPS, stays intact. The video uses texting and a single Houston commute to make room for the tutor. The approved 3:20 cut shipped locally in `52bc13e5` and queued for batch deployment.

| Output | Recording | What to check |
|---|---|---|
| 0:00–0:18 | Take 2 | The opener’s coastline and two forecasts return. The boat heads off between them. |
| 0:18–0:43 | Take 1 | Follow the exchange, the assumption, the tally and the rat without a tail. |
| 0:43–1:25 | Take 3 | The payout and the breeding incentive explain the surprise. The unnecessary phrase about a rigid incentive is cut. A voicemail alert sets up texting. |
| 1:25–2:03 | Take 2 | A reply turns the alert into a conversation. Watch the road fill, then compare the morning and afternoon changes for one commute. |
| 2:03–2:57 | Take 2 | The predictions stay together. Read the whole prompt. The tutor gives $55 before the student shows the correct price. The arrow reverses. |
| 2:57–3:10 | Take 2 | The original chart adds a third use. Both predictions could be right and still miss this. |
| 3:10–3:20 | Previous tracker | Both closing lines match the voice. Standard silent outro. |

Recordings are Prompts/where-ai-lands-{1,2,3}.mp4 and the previous tracker export 68cb3531b8b8. The manifest lists exact source hashes, gains, source times and output times. Original speed and pitch throughout, with 10 ms edge fades. Rebuild with surprise.py prepare compile render verify from the project environment, then register.py for the tracker. The local working directory is tmp/nav-revision/40/surprise.

## Review checks

KEEP for the 200.4-second review. Listened to all narration and the silent ending at normal speed with sampled visuals, including all 12 joins. No clipped words or unreviewed voice edits. The price gets 1.31 seconds of space after the narrator says $55. The final line comes from the prior cut and sounds slightly softer. The edit leaves the narrator’s natural pace intact. The final caption pass split the price from the discount and matched the spoken “20 bucks.” Both encoded picture and sound streams are byte-identical to the reviewed versions. See digest.txt and gaps.txt in the working folder.

Both exports passed frame timing, 6,012 decoded frames, and 69 English cues. For review 9912ef0976d9 the automated transition guard checked 124 boundaries. Frames 532–596 triggered motion alerts during the single pan from the street into the sewer. Manual pass after inspecting frames 516–631 in order including both settled endpoints. The street moves continuously upward as the sewer appears. No flash, stale insert or unexpected cut. Detector flags are retained in manifest.json. Inspected the remaining transitions including the closing dissolve. See guard/, pan.jpg, settled.jpg, planned.jpg and cuts.jpg in the working folder.

Verified the local tracker on 390 px and 1366 px Chrome layouts. Both preserved a test note, reopened this revision for review, loaded the right media, reached all 17 jump points, matched the 69 captions and transcript entries, sought by transcript and deep link, and played through the silent outro. Checked phone frames with captions and controls on the predictions, prompt, correction, third route, final message and URL. No remaining unheard narration.
