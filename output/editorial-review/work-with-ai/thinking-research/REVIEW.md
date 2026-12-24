# Thinking & Research

[Review cut](thinking-and-research.mp4) · [Tracker](../../index.html?lesson=16&revision=thinking) · [Transcript](../../transcripts/16.txt) · [Captions](thinking-and-research.en.vtt)

The 2:22 cut uses the approved NotebookLM audio in output/thinking-and-research-animated/narration/audition/two-cuts.wav. It omits the human-thought aside and the spoken label after the schedule. The More Thinking label stays visible through the schedule. The Research example moves from drive times to physics programs and follows a source link. All four requests remain unanswered. No background music. The last 99 frames are the silent course outro.

## Review checks

- Decoded 4,259 frames at 30 fps. All 46 English caption cues match the embedded text. Checked the master audio against the approved PCM and listened through the review copy.
- Inspected the [transition strips](wipes.jpg). The detector flagged the animated color wipes into Research and the closing. The bands move continuously across each cut with no stray scenes. The first narration edit and the outro passed the detector.
- Tested tracker playback, caption display, transcript count, review state, saved feedback, earlier cuts and scene navigation at 1366 and 375 pixels. Checked the [phone samples](phone.jpg) with captions enabled. Tested the reading at 1366, 390 and 320 pixels.
- Shipped locally and queued for batch deployment. The tracker keeps the previous video for comparison.

## Build

Use the project video environment and run film.py here to render both sizes, then qa.py. The 1080p master and the 720p tracker copy share the same audio and caption track. The one-time tracker migration in update.py expects the old tracker state.

## Approved local release · 2026-12-24

Commit `7ee8eeb4b4b00ec40bdf7b7e04c4f16ac435850f` installs `course-assets/thinking-and-research/thinking-and-research.mp4` and its matching English captions. SHA-256 `e8807b1e965453355f519daea5f27281880858872fedb6abc2a5cb3c6aa08df8`. The master remains here. Narration verdict KEEP. The two cuts, schedule, source link and ending were reviewed in the approved export. The narration project records the NotebookLM inputs in sources.json and edit.json.

The staged snapshot passed the layout, asset integrity, site build and public-file checks. The built MP4 and VTT match the approved files byte for byte. Course playback, transcript navigation, credit, duration and silent ending passed in Chrome at 1366 and 390 pixels. The repository-wide filename check flagged two missing historical recordings for Why Answers Vary (v1 and v12). Neither belongs to this release.
