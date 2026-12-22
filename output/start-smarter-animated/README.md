# Start Smarter • Animated review copies

[Watch the five lessons](index.html) · [Offline review bundle](Start-Smarter-Review.zip)

The player uses the 720p files. Expand Transcript and select any line to jump to that part of the video. For a portable copy, extract the whole ZIP and open index.html inside Start Smarter. The full-resolution masters stay in the production folders.

| ID | Lesson | Master | Timed dialogue | Edit log |
|---|---|---|---|---|
| 0 | [Why Learn AI?](why-learn-ai/Why-Learn-AI-v1-720p.mp4) | [1080p](why-learn-ai/Why-Learn-AI-v1.mp4) | [English](why-learn-ai/Why-Learn-AI-v1-720p.en.vtt) | [Review](../../video-audit/why-learn-ai-animated-2026-12-21/REVIEW.md) |
| 1 | [AI is Different](ai-is-different/v3/AI-is-Different-v3-720p.mp4) | [1080p](ai-is-different/v3/AI-is-Different-v3.mp4) | [English](ai-is-different/v3/AI-is-Different-v3-720p.en.vtt) | [Review](../../video-audit/ai-is-different-animated-v3-2026-12-21/REVIEW.md) |
| 2 | [Does AI Think?](does-ai-think/v2/Does-AI-Think-v2-720p.mp4) | [1080p](does-ai-think/v2/Does-AI-Think-v2.mp4) | [English](does-ai-think/v2/Does-AI-Think-v2-720p.en.vtt) | [Review](../../video-audit/does-ai-think-animated-v2-2026-12-21/REVIEW.md) |
| 3 | [Does School Matter?](does-school-matter/v2/Does-School-Matter-v2-720p.mp4) | [1080p](does-school-matter/v2/Does-School-Matter-v2.mp4) | [English](does-school-matter/v2/Does-School-Matter-v2-720p.en.vtt) | [Review](../../video-audit/does-school-matter-animated-v2-2026-12-21/REVIEW.md) |
| 4 | [Learn with AI](learn-with-ai/Learn-with-AI-v1-720p.mp4) | [1080p](learn-with-ai/Learn-with-AI-v1.mp4) | [English](learn-with-ai/Learn-with-AI-v1-720p.en.vtt) | [Review](../../video-audit/learn-with-ai-animated-2026-12-21/REVIEW.md) |

[Watch only the revised scenes](Start-Smarter-Revised-Scenes.mp4)

The review reel starts with the Chinese Room, then shows the change to the personal experience comparison at 0:42, the kitchen at 0:49, the coworkers at 1:36 and the request for help at 2:07. Only the five current review copies are in this playlist. What Is AI? and What’s an LLM? already use action and neutral icons. Those two installed movies are unchanged.

## Rebuilding on this Mac

Use a new versioned copy for revisions. From this folder, use the shared video environment, Apple command line tools, installed fonts and the shared scripts/video assets. Current visual repairs preserve the previous AAC and captions. Their original graphics, timeline and sound sources must remain available. Each lesson.h uses the source recording clock, with clock.h mapping the edited timeline.

```sh
py=../../.video-venv/bin/python
"$py" visual_repair.py build 1 2 3
"$py" highlights.py
"$py" review.py
```

For Why Learn AI? or Learn with AI, use prepare.py, render.py and qa.py in order with the corresponding ID, then run review.py. The initial project.py import has already been done. Do not repeat it against a changed installation. Inspect the revised frames and transition strips after each export. Each audit applies only to the named files.
