# Build Your Skills · animated lessons

[Play all nine videos](index.html) · [Watch the short preview](Build-Your-Skills-Preview.mp4) · [Portable review package](Build-Your-Skills-Review.zip)

**Published and verified** · 25:47 total · 382 timed captions. Includes the Work With AI opener, the Build Your Skills opener and all seven skills lessons. Installed in the [local course](../../index.html) in `24ca5019` on 2026-12-22. Verified all nine movies and English caption files on the [public course](https://besmarterthanthetool.com/course) on 2026-12-22.

In Where’s the Line? the original voice supplies a corrected “predict” at 1:46. All nine tracks use the existing NotebookLM narration without added music.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
| Work With AI | 1:45 | [Watch](work-with-ai-opener/Work-With-AI-v1-720p.mp4) | [Master](work-with-ai-opener/Work-With-AI-v1.mp4) | [Transcript](work-with-ai-opener/script.txt) | [Notes](../../video-audit/work-with-ai-opener-animated-2026-12-22/REVIEW.md) |
| Build Your Skills | 1:38 | [Watch](build-your-skills-opener/Build-Your-Skills-v1-720p.mp4) | [Master](build-your-skills-opener/Build-Your-Skills-v1.mp4) | [Transcript](build-your-skills-opener/script.txt) | [Notes](../../video-audit/build-your-skills-opener-animated-2026-12-22/REVIEW.md) |
| Critical Thinking | 3:36 | [Watch](critical-thinking/Critical-Thinking-v1-720p.mp4) | [Master](critical-thinking/Critical-Thinking-v1.mp4) | [Transcript](critical-thinking/script.txt) | [Notes](../../video-audit/critical-thinking-animated-2026-12-22/REVIEW.md) |
| Honesty & Privacy | 3:50 | [Watch](honesty-and-privacy/Honesty-and-Privacy-v1-720p.mp4) | [Master](honesty-and-privacy/Honesty-and-Privacy-v1.mp4) | [Transcript](honesty-and-privacy/script.txt) | [Notes](../../video-audit/honesty-and-privacy-animated-2026-12-22/REVIEW.md) |
| Where’s the Line? | 3:22 | [Watch](wheres-the-line/Wheres-the-Line-v1-720p.mp4) | [Master](wheres-the-line/Wheres-the-Line-v1.mp4) | [Transcript](wheres-the-line/script.txt) | [Notes](../../video-audit/wheres-the-line-animated-2026-12-22/REVIEW.md) |
| People Skills | 2:22 | [Watch](people-skills/People-Skills-v1-720p.mp4) | [Master](people-skills/People-Skills-v1.mp4) | [Transcript](people-skills/script.txt) | [Notes](../../video-audit/people-skills-animated-2026-12-22/REVIEW.md) |
| Creative Thinking | 3:08 | [Watch](creative-thinking/Creative-Thinking-v1-720p.mp4) | [Master](creative-thinking/Creative-Thinking-v1.mp4) | [Transcript](creative-thinking/script.txt) | [Notes](../../video-audit/creative-thinking-animated-2026-12-22/REVIEW.md) |
| Curiosity | 3:05 | [Watch](curiosity/Curiosity-v1-720p.mp4) | [Master](curiosity/Curiosity-v1.mp4) | [Transcript](curiosity/script.txt) | [Notes](../../video-audit/curiosity-animated-2026-12-22/REVIEW.md) |
| What’s Next? | 3:01 | [Watch](whats-next/Whats-Next-v1-720p.mp4) | [Master](whats-next/Whats-Next-v1.mp4) | [Transcript](whats-next/script.txt) | [Notes](../../video-audit/whats-next-animated-2026-12-22/REVIEW.md) |

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all nine videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at aa45968f by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 8 for the others. Each lesson.h contains the drawing and timing instructions.

    python prepare.py 0
    python render.py 0
    python qa.py 0
    python check_motion.py 0

Review the new audio, samples and flagged transitions before updating review notes. Then rebuild the preview and review package and check playback.

    python sampler.py
    python review.py
    node verify-player.cjs

The records.py script contains the pre-release v1 findings. Preserve local shipping records before rerunning it. Revise those findings after reviewing any changed renders before regenerating records. Review files do not install videos into the course.
