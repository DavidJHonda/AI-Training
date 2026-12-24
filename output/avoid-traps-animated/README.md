# Avoid Traps · animated lessons

[Play all eight videos](index.html) · [Watch the 1:36 preview](Avoid-Traps-Preview.mp4) · [Portable review package](Avoid-Traps-Review.zip)

**Published and verified** · 24:39 total · 363 timed captions. Includes the opener and seven lessons. Installed in the [local course](../../index.html) in `aa45968f` on 2026-12-22. Verified all eight movies and English caption files on the [public course](https://besmarterthanthetool.com/course) on 2026-12-22.

**Content note** · Support Trap includes a discussion of suicide beginning at 1:59. Fake Trap ends with text-only guidance on reporting explicit images of minors. The short preview avoids those passages.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
| Avoid Traps | 1:55 | [Watch](avoid-traps-opener/Avoid-Traps-v1-720p.mp4) | [Master](avoid-traps-opener/Avoid-Traps-v1.mp4) | [Transcript](avoid-traps-opener/script.txt) | [Notes](../../video-audit/avoid-traps-opener-animated-2026-12-22/REVIEW.md) |
| Hallucination | 3:02 | [Watch](hallucination/Hallucination-v1-720p.mp4) | [Master](hallucination/Hallucination-v1.mp4) | [Transcript](hallucination/script.txt) | [Notes](../../video-audit/hallucination-animated-2026-12-22/REVIEW.md) |
| Training Bias | 2:39 | [Watch](training-bias/Training-Bias-v1-720p.mp4) | [Master](training-bias/Training-Bias-v1.mp4) | [Transcript](training-bias/script.txt) | [Notes](../../video-audit/training-bias-animated-2026-12-22/REVIEW.md) |
| Document Trap | 2:56 | [Watch](document-trap/Document-Trap-v1-720p.mp4) | [Master](document-trap/Document-Trap-v1.mp4) | [Transcript](document-trap/script.txt) | [Notes](../../video-audit/document-trap-animated-2026-12-22/REVIEW.md) |
| Trust Trap | 2:31 | [Watch](trust-trap/Trust-Trap-v1-720p.mp4) | [Master](trust-trap/Trust-Trap-v1.mp4) | [Transcript](trust-trap/script.txt) | [Notes](../../video-audit/trust-trap-animated-2026-12-22/REVIEW.md) |
| Flattery Trap | 4:18 | [Watch](flattery-trap/Flattery-Trap-v1-720p.mp4) | [Master](flattery-trap/Flattery-Trap-v1.mp4) | [Transcript](flattery-trap/script.txt) | [Notes](../../video-audit/flattery-trap-animated-2026-12-22/REVIEW.md) |
| Support Trap | 3:58 | [Watch](support-trap/Support-Trap-v1-720p.mp4) | [Master](support-trap/Support-Trap-v1.mp4) | [Transcript](support-trap/script.txt) | [Notes](../../video-audit/support-trap-animated-2026-12-22/REVIEW.md) |
| Fake Trap | 3:21 | [Watch](fake-trap/Fake-Trap-v1-720p.mp4) | [Master](fake-trap/Fake-Trap-v1.mp4) | [Transcript](fake-trap/script.txt) | [Notes](../../video-audit/fake-trap-animated-2026-12-22/REVIEW.md) |

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all eight videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 7 for the others. Each lesson.h contains the drawing and timing instructions.

    python prepare.py 0
    python render.py 0
    python qa.py 0
    python check_motion.py 0

Review the new audio, samples and flagged transitions before updating review notes. Then rebuild the preview and review package and check playback.

    python sampler.py
    python review.py
    node verify-player.cjs

The records.py script contains the pre-release v1 findings. Preserve local shipping records before rerunning it. Revise those findings after reviewing any changed renders before regenerating records. Review files do not install videos into the course.
