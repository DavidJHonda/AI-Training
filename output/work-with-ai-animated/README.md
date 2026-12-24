# Work With AI · animated lessons

[Play all eight lessons](index.html) · [Watch the 81-second preview](Work-With-AI-Preview.mp4) · [Portable review package](Work-With-AI-Review.zip)

**Published and verified** · 27:42 total · 418 timed captions. The separate section opener is unchanged. Installed in the [local course](../../index.html) in `f4010955` on 2026-12-22. Verified all eight movies and English caption files on the [public course](https://besmarterthanthetool.com/course) on 2026-12-22.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
| Where AI Works Best | 2:54 | [Watch](where-ai-works-best/Where-AI-Works-Best-v1-720p.mp4) | [Master](where-ai-works-best/Where-AI-Works-Best-v1.mp4) | [Transcript](where-ai-works-best/script.txt) | [Notes](../../video-audit/where-ai-works-best-animated-2026-12-21/REVIEW.md) |
| Your Home Base | 3:10 | [Watch](your-home-base/Your-Home-Base-v1-720p.mp4) | [Master](your-home-base/Your-Home-Base-v1.mp4) | [Transcript](your-home-base/script.txt) | [Notes](../../video-audit/your-home-base-animated-2026-12-21/REVIEW.md) |
| Questions Matter | 3:43 | [Watch](questions-matter/Questions-Matter-v1-720p.mp4) | [Master](questions-matter/Questions-Matter-v1.mp4) | [Transcript](questions-matter/script.txt) | [Notes](../../video-audit/questions-matter-animated-2026-12-21/REVIEW.md) |
| Prompting Matters | 3:29 | [Watch](prompting-matters/Prompting-Matters-v1-720p.mp4) | [Master](prompting-matters/Prompting-Matters-v1.mp4) | [Transcript](prompting-matters/script.txt) | [Notes](../../video-audit/prompting-matters-animated-2026-12-21/REVIEW.md) |
| Context Matters | 3:51 | [Watch](context-matters/Context-Matters-v1-720p.mp4) | [Master](context-matters/Context-Matters-v1.mp4) | [Transcript](context-matters/script.txt) | [Notes](../../video-audit/context-matters-animated-2026-12-21/REVIEW.md) |
| Evaluation Matters | 3:54 | [Watch](evaluation-matters/Evaluation-Matters-v1-720p.mp4) | [Master](evaluation-matters/Evaluation-Matters-v1.mp4) | [Transcript](evaluation-matters/script.txt) | [Notes](../../video-audit/evaluation-matters-animated-2026-12-21/REVIEW.md) |
| Beyond the First Answer | 3:50 | [Watch](beyond-the-first-answer/Beyond-the-First-Answer-v1-720p.mp4) | [Master](beyond-the-first-answer/Beyond-the-First-Answer-v1.mp4) | [Transcript](beyond-the-first-answer/script.txt) | [Notes](../../video-audit/beyond-the-first-answer-animated-2026-12-21/REVIEW.md) |
| When You Need More | 2:51 | [Watch](when-you-need-more/When-You-Need-More-v1-720p.mp4) | [Master](when-you-need-more/When-You-Need-More-v1.mp4) | [Transcript](when-you-need-more/script.txt) | [Notes](../../video-audit/when-you-need-more-animated-2026-12-21/REVIEW.md) |

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all eight lessons, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For lesson 0 run these commands in order, substituting 1 through 7 for the others. Each lesson.h contains the drawing and timing instructions.

    python prepare.py 0
    python render.py 0
    python qa.py 0
    python inspect.py 0

Review the new audio, samples and flagged transitions before updating review notes. Then rebuild the preview and review package and check playback.

    python sampler.py
    python review.py
    node verify-player.cjs

The records.py script contains the pre-release v1 findings. Preserve local shipping records before rerunning it. Revise those findings after reviewing any changed renders before regenerating records. Review files do not install videos into the course.
