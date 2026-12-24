# Navigate the Future · animated lessons

[Play all nine videos](index.html) · [Watch the 1:46 preview](Navigate-the-Future-Preview.mp4) · [Portable review package](Navigate-the-Future-Review.zip)

**Published and verified** · 33:46 total · 490 timed captions. Includes the opener and eight lessons. Installed in the [local course](../../index.html) in `a53c072d` on 2026-12-22. Verified all nine movies and English caption files on the [public course](https://besmarterthanthetool.com/course) on 2026-12-22.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
| Navigate the Future | 2:21 | [Watch](navigate-the-future-opener/Navigate-the-Future-v1-720p.mp4) | [Master](navigate-the-future-opener/Navigate-the-Future-v1.mp4) | [Transcript](navigate-the-future-opener/script.txt) | [Notes](../../video-audit/navigate-the-future-opener-animated-2026-12-22/REVIEW.md) |
| Loudest Voices | 3:00 | [Watch](loudest-voices/Loudest-Voices-v1-720p.mp4) | [Master](loudest-voices/Loudest-Voices-v1.mp4) | [Transcript](loudest-voices/script.txt) | [Notes](../../video-audit/loudest-voices-animated-2026-12-22/REVIEW.md) |
| Pace of Change | 3:45 | [Watch](pace-of-change/Pace-of-Change-v1-720p.mp4) | [Master](pace-of-change/Pace-of-Change-v1.mp4) | [Transcript](pace-of-change/script.txt) | [Notes](../../video-audit/pace-of-change-animated-2026-12-22/REVIEW.md) |
| Big Downside | 4:44 | [Watch](big-downside/Big-Downside-v1-720p.mp4) | [Master](big-downside/Big-Downside-v1.mp4) | [Transcript](big-downside/script.txt) | [Notes](../../video-audit/big-downside-animated-2026-12-22/REVIEW.md) |
| Big Upside | 3:22 | [Watch](big-upside/Big-Upside-v1-720p.mp4) | [Master](big-upside/Big-Upside-v1.mp4) | [Transcript](big-upside/script.txt) | [Notes](../../video-audit/big-upside-animated-2026-12-22/REVIEW.md) |
| Where Will AI Land? | 4:25 | [Watch](where-will-ai-land/Where-Will-AI-Land-v1-720p.mp4) | [Master](where-will-ai-land/Where-Will-AI-Land-v1.mp4) | [Transcript](where-will-ai-land/script.txt) | [Notes](../../video-audit/where-will-ai-land-animated-2026-12-22/REVIEW.md) |
| AI Agents | 3:25 | [Watch](ai-agents/AI-Agents-v1-720p.mp4) | [Master](ai-agents/AI-Agents-v1.mp4) | [Transcript](ai-agents/script.txt) | [Notes](../../video-audit/ai-agents-animated-2026-12-22/REVIEW.md) |
| Work Changes | 4:14 | [Watch](work-changes/Work-Changes-v1-720p.mp4) | [Master](work-changes/Work-Changes-v1.mp4) | [Transcript](work-changes/script.txt) | [Notes](../../video-audit/work-changes-animated-2026-12-22/REVIEW.md) |
| Where AI Lives | 4:30 | [Watch](where-ai-lives/Where-AI-Lives-v1-720p.mp4) | [Master](where-ai-lives/Where-AI-Lives-v1.mp4) | [Transcript](where-ai-lives/script.txt) | [Notes](../../video-audit/where-ai-lives-animated-2026-12-22/REVIEW.md) |

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all nine videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 8 for the others. Each lesson.h contains the drawing and timing instructions.

    python prepare.py 0
    python render.py 0
    python qa.py 0
    python check_motion.py 0

Review the new audio, samples and flagged transitions before updating review notes. Then rebuild the preview and review package and check playback.

    python sampler.py
    python review.py
    node verify-player.cjs

The records.py script contains the pre-release v1 findings. Preserve the local shipping records separately before rerunning it. Revise those findings after reviewing any changed renders before regenerating records. Review files do not install videos into the course.
