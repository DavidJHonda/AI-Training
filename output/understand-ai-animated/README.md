# Understand AI · animated lessons

[Play all ten videos](index.html) · [Watch the 1:49 preview](Understand-AI-Preview.mp4) · [Portable review package](Understand-AI-Review.zip)

**Published and verified** · 31:27 total · 456 timed captions. Includes the opener and nine lessons. Installed in the [local course](../../index.html) in `991c25fd` on 2026-12-22. Verified all ten movies and English caption files on the [public course](https://besmarterthanthetool.com/course) on 2026-12-22.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
| Understand AI | 1:15 | [Watch](understand-ai-opener/Understand-AI-v1-720p.mp4) | [Master](understand-ai-opener/Understand-AI-v1.mp4) | [Transcript](understand-ai-opener/script.txt) | [Notes](../../video-audit/understand-ai-opener-animated-2026-12-21/REVIEW.md) |
| Probability & Prediction | 2:43 | [Watch](probability-and-prediction/Probability-and-Prediction-v1-720p.mp4) | [Master](probability-and-prediction/Probability-and-Prediction-v1.mp4) | [Transcript](probability-and-prediction/script.txt) | [Notes](../../video-audit/probability-and-prediction-animated-2026-12-21/REVIEW.md) |
| How AI Learns | 3:24 | [Watch](how-ai-learns/How-AI-Learns-v1-720p.mp4) | [Master](how-ai-learns/How-AI-Learns-v1.mp4) | [Transcript](how-ai-learns/script.txt) | [Notes](../../video-audit/how-ai-learns-animated-2026-12-21/REVIEW.md) |
| Tokens | 3:22 | [Watch](tokens/Tokens-v1-720p.mp4) | [Master](tokens/Tokens-v1.mp4) | [Transcript](tokens/script.txt) | [Notes](../../video-audit/tokens-animated-2026-12-21/REVIEW.md) |
| Embeddings | 3:12 | [Watch](embeddings/Embeddings-v1-720p.mp4) | [Master](embeddings/Embeddings-v1.mp4) | [Transcript](embeddings/script.txt) | [Notes](../../video-audit/embeddings-animated-2026-12-21/REVIEW.md) |
| Transformer | 4:30 | [Watch](transformer/Transformer-v1-720p.mp4) | [Master](transformer/Transformer-v1.mp4) | [Transcript](transformer/script.txt) | [Notes](../../video-audit/transformer-animated-2026-12-21/REVIEW.md) |
| Layers | 2:56 | [Watch](layers/Layers-v1-720p.mp4) | [Master](layers/Layers-v1.mp4) | [Transcript](layers/script.txt) | [Notes](../../video-audit/layers-animated-2026-12-21/REVIEW.md) |
| Vector Space | 3:22 | [Watch](vector-space/Vector-Space-v1-720p.mp4) | [Master](vector-space/Vector-Space-v1.mp4) | [Transcript](vector-space/script.txt) | [Notes](../../video-audit/vector-space-animated-2026-12-21/REVIEW.md) |
| How AI Answers | 3:39 | [Watch](how-ai-answers/How-AI-Answers-v1-720p.mp4) | [Master](how-ai-answers/How-AI-Answers-v1.mp4) | [Transcript](how-ai-answers/script.txt) | [Notes](../../video-audit/how-ai-answers-animated-2026-12-21/REVIEW.md) |
| Why Answers Vary | 3:05 | [Watch](why-answers-vary/Why-Answers-Vary-v1-720p.mp4) | [Master](why-answers-vary/Why-Answers-Vary-v1.mp4) | [Transcript](why-answers-vary/script.txt) | [Notes](../../video-audit/why-answers-vary-animated-2026-12-21/REVIEW.md) |

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all ten videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 9 for the others. Each lesson.h contains the drawing and timing instructions.

    python prepare.py 0
    python render.py 0
    python qa.py 0
    python check_motion.py 0

Review the new audio, samples and flagged transitions before updating review notes. Then rebuild the preview and review package and check playback.

    python sampler.py
    python review.py
    node verify-player.cjs

The records.py script contains the pre-release v1 findings. Preserve local shipping records before rerunning it. Revise those findings after reviewing any changed renders before regenerating records. Review files do not install videos into the course.
