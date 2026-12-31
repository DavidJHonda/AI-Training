# Avoid Traps · Two questions

[Review from 0:51](../../../index.html?lesson=27&revision=55ff895cd6ae&at=51)

The two-question opener shipped locally in `94336a12` and is queued for batch deployment. The previous 5dde1878b569 copy remains in the parent folder. The review file here is 55ff895cd6ae, 2,177 frames at 30 fps, with 22 embedded and sidecar English cues. See manifest.json for the complete hashes.

The source is ../avoid-traps-opener.mp4. The build reuses its original PCM and frame clock under tmp/avoid-update/27. The exact source checks and timing are in revise.py. Run revise.py and then register.py with the project video environment from the repository root.

At 0:54, the first edit (40b629bef97a) carried a trace of the next consonant from “too much.” The repair uses the natural transition in “two specific terms” from the course Work Changes recording at 138.570–138.946 seconds. The saved stereo 48 kHz float excerpt contains the word “two” and the beginning of the /s/. Its source hash and timing are in manifest.json. The remainder of “specific questions” is the opener narrator. The 62.133–67.533 cut removes the question about fakes, and the second question leads to the closing message at 62.347.

Heard the new review MP4 at 51.61–58.41 seconds including the entire changed line and the transition into the first question. The previous review covered 51.38–68.98. The retained opening uses the original release listening record. No separate full listen or master listen on this audio-only pass. Verified both files decoded fully, with all video and subtitle packets identical to 40b629bef97a. The only 78 changed audio packets start between 53.995 and 55.637. The earlier two color-wipe boundary checks remain applicable.

Approved release 94336a1233aa6c864dc9373ad46669497dba9555 is installed locally and queued for batch deployment.

Web MP4 course-assets/avoid-traps-opener/avoid-traps-opener.mp4 SHA-256 55ff895cd6ae3008d04ae9b12a648b4ce37ea745a9246d8ffea371ca221417b0
English VTT SHA-256 5a86f2bee45f6c344d2ac85bf83f245f773878359e390efab7381dd13c78aa7c
The export, course asset, built site and Git copies match. The previous review copy remains at output/editorial-review/avoid-traps/updated/avoid-traps-opener.mp4.

Narration KEEP. Heard the complete web narration in sequential spans, including the previously checked 51.61–58.41 seconds on this exact hash. The ending continues through 72.57 seconds with a silent outro. No separate listening pass on the retained 1080p master. The two flagged boundaries at frames 339 and 1590 are intentional color wipes.

Desktop full playback passed with zero dropped frames. Phone playback of the ending, both layouts, 22 English cues, transcript navigation, production credit, closing and outro passed. Course asset checks, layout tests, site build and site tests passed.
