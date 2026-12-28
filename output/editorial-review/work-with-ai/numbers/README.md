# Work With AI · Numbered teaching points

[Beyond the First Answer](../../index.html?lesson=15&at=32) · [Compare frames](../../work-numbers-visuals.html#lesson-15) · [Verification records](manifest.json)

[Work With AI](../../../../video-audit/work-with-ai-opener-2026-12-28/RELEASE.md) shipped locally in `5df550f1`. [Where AI Works Best](../../../../video-audit/where-ai-works-best-2026-12-28/RELEASE.md) shipped locally in `ccbe42a2`. [Your Home Base](../../../../video-audit/your-home-base-2026-12-28/RELEASE.md) shipped locally in `e9ee1170`. [Questions Matter](../../../../video-audit/questions-matter-2026-12-28/RELEASE.md) shipped locally in `cc85f943`. [Prompting Matters](../../../../video-audit/prompting-matters-2026-12-28/RELEASE.md) shipped locally in `599d63a6`. [Context Matters](../../../../video-audit/context-matters-2026-12-28/RELEASE.md) shipped locally in `2e7675dd`. [Evaluation Matters](../../../../video-audit/evaluation-matters-2026-12-28/RELEASE.md) shipped locally in `65d16fe6`. [Beyond the First Answer](../../../../video-audit/beyond-the-first-answer-2026-12-28/RELEASE.md) shipped locally in `74ae0293`. All eight are queued for batch deployment.

The eight revised copies keep the published narration, captions, runtime, slim footer and URL card. They follow the [numbered teaching points guideline](../../../../scripts/video/EDIT-SPEC.md#number-connected-teaching-points). The tracker keeps earlier notes and uses a new review checkmark for each revised video.

| Lesson | What to check |
| --- | --- |
| [Work With AI](../../index.html?lesson=8&at=6) | The computer zooms in and splits into C and A+ screens. The camera example leads back to the student chats at 0:51. The three question marks at 1:03 introduce the original cards. |
| [Where AI Works Best](../../index.html?lesson=9&at=35) | Four strengths carry through the examples. Arrows and checks distinguish the supporting actions. |
| [Your Home Base](../../index.html?lesson=10&at=53) | The three design choices get numbers. The apps remain unranked. |
| [Questions Matter](../../index.html?lesson=11&at=51) | The time comparison names each source. Numbering begins with Open-minded. |
| [Prompting Matters](../../index.html?lesson=12&at=139) | The examples sit lower under the four fixed headings. Check the essay at 0:59, lacrosse caption at 1:59 and Cold War paper at 2:19. |
| [Context Matters](../../index.html?lesson=13&at=81) | The five sources feed the diagram. Personalization is the first of three optional tools. |
| [Evaluation Matters](../../index.html?lesson=14&at=35) | The overview and headings use one sequence. Read, Understand and Validate stay in the checklist. |
| [Beyond the First Answer](../../index.html?lesson=15&at=32) | The four move numbers stay with the headings as the examples change. |

[Thinking & Research](../../index.html?lesson=16&at=20) keeps its published cut. Thinking and Research are options for different tasks.

## Rebuild before installation

Keep the [previous exports](../footer/README.md) in place. Use the production Mac with the original course fonts and development tools. The build checks the installed media before rendering. For a single video, append its lesson number to the preview, render and verification commands. Refresh the tracker after all eight checks pass.

```sh
folder=output/editorial-review/work-with-ai/numbers
.video-venv/bin/python "$folder/build.py" preview
.video-venv/bin/python "$folder/build.py" render
.video-venv/bin/python "$folder/verify_numbers.py"
.video-venv/bin/python "$folder/update_numbers.py"
```

With the local review server running on port 18974 and Playwright available to Node, run `node "$folder/verify_tracker.cjs"`. This uses a temporary browser profile to test playback, scene shortcuts, captions, notes, completion state and comparisons.
