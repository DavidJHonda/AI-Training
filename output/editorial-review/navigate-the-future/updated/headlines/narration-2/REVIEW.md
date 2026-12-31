# Loudest Voices · Narration-2

[Current review](../hands/REVIEW.md) · [Narration-2 before the cuts](loudest-voices.mp4) · [Previous voice](../loudest-voices.mp4) · [Illustration credits and edit history](../REVIEW.md)

This intermediate version uses the illustrated 2:42 cut with all eight temporary lines replaced by the owner's second Google AI Studio recording. The installed course copy remains unchanged.

## Source and timing

- Recording `Prompts/Loudest Voices Narration-2.wav`, SHA-256 `7100ba8256ec2b0668150912fde2d691cd84c95a008b3d522890e2c0c72d34b3`.
- Prior illustrated cut `output/editorial-review/navigate-the-future/updated/headlines/loudest-voices.mp4`, SHA-256 `19e0a4c751c9bc14c3ed2a9521b4cbdb22479a88cbd36d4f1ca9aa2b4c0dd573`.
- Web MP4 SHA-256 `dc4e3dea2d6c373275f29a9f1a41250d7a99d335f285ff0a003b10a9108f40d7`.
- Master MP4 SHA-256 `1ea277cd0561343039b099ef1cf6e319cec65b3f43642f0b2178407c674b717d`.
- English VTT SHA-256 `f4e1d71cbf4c0b17f19b59c58fbac259cfd5bb4d4027e7214140d626c94f3b4b`.

| Line | Donor seconds | Output seconds including fades |
| --- | --- | --- |
| First, what could go right? | 0.000–1.740 | 20.785–22.525 |
| Now, what could go wrong? Here’s Geoffrey Hinton. | 2.160–5.260 | 40.910–44.010 |
| Remember that prediction about medicine? Now listen to the very same person. | 5.350–9.740 | 65.940–70.330 |
| And Hinton thinks AI could help doctors spot cancer earlier and save lives. | 10.430–14.950 | 81.270–85.790 |
| What do these two have in common? | 15.270–17.170 | 86.115–88.015 |
| Both see enormous benefits. Both see serious risks. | 17.500–22.015 | 90.540–95.055 |
| And neither knows exactly where AI will be in ten years. | 22.015–25.640 | 95.055–98.680 |
| Imagine you’re making a poster for your school’s open mic night. | 26.370–29.087 | 105.980–108.697 |

The new lines retain their recorded pitch and speed. Gain was matched to the neighboring speech. The edit excludes a transient before “And Hinton thinks...” and cleans the lead-in to “Imagine.” The pause after the comparison question is about three seconds. The original “Instead of asking...” passage moves 0.44 seconds later to fit the longer comparison. The shorter poster introduction absorbs that shift. The original “It's out of your hands...” resumes on its existing clock at 109.06. No other narration moved. All original speech spans were compared sample for sample in the PCM assembly. See `tmp/nav-voyage/36/studio/full` for checks.

## Listening and verification

Listened to all eight inserts including both joins around each group. The review passes covered 18.21–24.56, 38.8–46, 64–72.1, 79.3–89.7 and 90.24–111.09 seconds. The final refinements were checked again at 79.8–88.6, 94.32–101.04 and 104.45–110.45. The new narrator sounds a little lower on some lines. The change is most audible returning to the original “Instead of asking...” line. The original speech uses the listening record of the hash-verified illustrated cut above. No independent master listen. The two new exports have identical encoded audio.

The web and master files each decoded through 4,868 frames at 30 fps. Both video streams match their earlier illustrated versions byte for byte. The 42 checked transition strips match the reviewed strips. The 42 embedded cues in both files match the new VTT. The wording is unchanged. The silent outro and both closing lines are preserved.

Rebuild from the repository root using the video environment. The raw audio input is `tmp/nav-voyage/36/audio.raw` from the parent illustrated build. Retain the donor in Prompts. Run this folder's `assemble.py`, then `register.py`. The tracker stores separate review marks and a link to the previous illustrated cut.

The tracker played the final export end to end at normal speed in a fresh desktop profile with no dropped frames. Mobile checks covered all eight lines, both closing captions and the silent URL hold. Both profiles loaded the 42 cues and retained a test note while keeping the new review checkmark separate.
