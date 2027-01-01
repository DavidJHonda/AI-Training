# Curiosity video preparation

For the current animation use the [complete Google AI Studio script](../../scripts/video/kits/curiosity-narration.txt)
and [scene plan](../../scripts/video/kits/BUILD-YOUR-SKILLS-VIDEO-KITS.md#curiosity-curiosity).
The following notes apply only to an alternate NotebookLM generation.

## Lesson arc

1. Isaac Newton’s question about a falling apple leads to gravity and the Moon’s orbit. See the [Royal Society account](https://www.royalsociety.org/blog/2012/02/newtons-apple-tree/).
2. George de Mestral examined burrs and saw hooks that inspired Velcro. See the [National Inventors Hall of Fame account](https://www.invent.org/blog/inventors/walk-in-the-woods-velcro).
3. Define curiosity and connect the examples to four everyday benefits.
4. **Why Be Curious:** teach It’s Your Armor, It Kills Boredom, It Helps You Grow, and Learn as You Live, with every question and instruction from the current board.
5. **As AI Changes:** models, tools, and ways of working keep appearing. You do not need to chase every feature; pay attention to changes that could matter to you.
6. **Be AI Curious:** teach Use AI Regularly, Check What Changed, Follow One Reliable Source, and Compare with Others, with all examples and qualifiers.
7. Close with “Curiosity keeps you growing.” followed by “Keep asking questions. Keep learning as you live.” End there.

The first board explains why curiosity matters throughout life. The second applies that habit to AI. Neither is a recap of the other. The prose bridges stay outside the board teaching sections. The boards are four parallel cards, read left to right across the top row, then the bottom row; there are no process arrows or causal diagrams to invent.

## Current wording and source handling

Check the current reading in `BeCuriousSection` and the exact close in `CLOSE_BOARDS.becurious` in `index.html`. Use `lessons/curiosity.md` for the alternate upload. Keep the Follow Your Curiosity lab on the page. The prompt requires the definition and both closing lines verbatim.

Do not imply that curious people are immune to manipulation, that students must choose a career now, or that keeping up with AI requires constant monitoring or many sources.

## Upload handling

Upload only the four files in `upload/`:

- `curiosity.md`
- `curiosity-why-faceless.jpg`
- `curiosity-ai-faceless.jpg`
- `curiosity-close.jpg`

Paste `PROMPT.txt` into the video customization field. Do not upload it, these notes, the README, or the asset manifest.

The two teaching boards show photographic people with visible faces. Under the preparation guide, their upload versions are text-only layouts with the same titles, card copy, colors, order, and canvas dimensions. They are rendered from the current board definitions by `scripts/video/prepare_curiosity_reroll.py`. The source manifest records their hashes and the canonical board hashes. No photographic asset is edited by this renderer.

In the finished edit, replace the upload versions with the current canonical Dallas Stars boards:

- Why Be Curious: `course-assets/curiosity/curiosity-stay-curious.jpg` (1600 × 1461).
- Be AI Curious: `course-assets/curiosity/curiosity-ai-habits.jpg` (1600 × 1379).
- Close: `course-assets/curiosity/curiosity-close.jpg` (1656 × 597), uploaded directly.

The prompt's restriction on photographic imagery applies to Notebook-generated scenes. It does not replace the approved photographic boards used in the final edit. Use relevant drawn scenes around the prose; assess their teaching value during the later narration and visual review. Do not infer a footage selection or approved edit from this preparation.

## Generation and review handoff

Save the next raw roll as `Prompts/curiosity-reroll.mp4`, or the next unused numbered reroll name. Preserve existing raw rolls and the previous video. Review the complete timestamped narration against the source before selecting a base or planning cuts, highlights, and pauses.

Rebuild and check the bundle with:

```sh
.video-venv/bin/python3 scripts/video/prepare_curiosity_reroll.py
.video-venv/bin/python3 scripts/video/sync_gemini_notebook.py --lesson curiosity
.video-venv/bin/python3 scripts/video/sync_gemini_notebook.py --lesson curiosity --check
```

Verify the three verbatim lines, complete eight-card teaching, upload filenames and dimensions, source hashes, and exclusion of the lab before generation. Sync verifies the assembled bundle; it does not certify narration from a video that has not yet been generated.
