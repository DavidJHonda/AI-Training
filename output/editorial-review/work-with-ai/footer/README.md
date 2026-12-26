# Work With AI · Slim footer review

[Start with the opener](../../index.html?lesson=8&revision=space&at=0) or [compare the previous and revised frames](../../work-footer-visuals.html). All nine slim footer videos shipped locally in `87082f07` and have been verified on the public site.

Each scene moves up 56 px on the 1280 × 720 design canvas. The old header was 80 px high, so 24 px of the original artwork becomes visible above the composition. The footer stays in place through transitions and the narrated close. Only the silent URL card fills the entire picture. The tracker opens room above the picture when captions are enabled.

The opening camera comparison and chat follow the approved edit clocks. Where AI Works Best retains the 292-frame opening cut. Beyond the First Answer uses the installed centered chat. Thinking & Research starts with the previous review that reveals each prompt a sentence at a time.

## Rebuild locally

Run from the project root with the original Mac animation projects, development tools, course fonts and video environment installed.

```sh
folder=output/editorial-review/work-with-ai/footer
.video-venv/bin/python "$folder/work_render.py" 8 9 10 11 12 13 14 15 16
.video-venv/bin/python "$folder/work_verify.py"
.video-venv/bin/python "$folder/work_review.py"
```

The render uses the original animation projects plus the previous MP4 audio and subtitle streams. The verifier checks each teaching frame on the 1080p master and 720p review copy, compares timing and caption data, and checks the URL card. The original tracker preparation script is for use before installation. The installed release is documented in the [release record](../../../../video-audit/work-with-ai-footer-2026-12-26/RELEASE.md). Keep all previous exports in place for the comparison links.
