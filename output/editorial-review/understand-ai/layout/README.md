# Understand AI screen space reviews

Transformer shipped locally in `a72e5bcf` and is published and verified. Layers shipped locally in 8f9c35ac and is also published. The [revised Vector Space cut](../vector-cut/README.md) supersedes the export here. The [revised How AI Answers cut](../answers-cut/README.md) supersedes the export here. The [revised Why Answers Vary cut](../vary-cut/README.md) is installed locally. Each uses the timing, audio, embedded subtitles and English WebVTT file from the corresponding cut in `../second/`. Only the picture and on-screen caption placement change.

To regenerate all five on the production Mac, run these commands from the repository root.

```sh
folder=output/editorial-review/understand-ai/layout
.video-venv/bin/python "$folder/build.py" 22 23 24 25 26
.video-venv/bin/python "$folder/check.py"
.video-venv/bin/python "$folder/review.py"
```

For a single lesson, pass just its number to the build. Use `p22` for a still-frame preview of Transformer. Run the full check before refreshing the tracker so the manifest covers all five videos.

The tracker links to `../../understand-layout-visuals.html` for 48 comparisons. The earlier review remains available for each lesson. Transformer keeps its `transformerFooterDone` checkbox. Layers uses `layersBoxDone` for the revised example. The revised Vector Space cut uses `vectorMapDone`. How AI Answers uses `answersStepsDone`. Why Answers Vary uses `varyPauseDone`. The earlier notes and decisions are preserved.

When installing approved cuts, carry over the caption placement ranges in `manifest.json`. They match the cue start time in seconds, including the lower bound and excluding the upper bound. The third value is the vertical position as a percentage of the video height.

## Transformer detail review

Only lesson 22 changes in this pass. The approved narration, captions, timing and silent outro come from the same second cut as the first screen space review. The animation uses source time. The tracker and comparisons use playback time.

- At 1:51 the wipe leads directly from the research paper to parallel reading. The shortened source timeline used to reveal a partial network graphic before and after the cut. Both parts now draw the destination scene.
- From 2:13 to 2:33 the chart uses shorter bars with more room above and below them. The complete example and explanation stay on screen through attention and transformation.
- From 2:37 to 3:17 each sentence begins at reading size, then makes room for the highlighted clues and the answer. Each pair stays together for the spoken comparison.
- At 4:08 the closing graphic follows the two spoken sentences in order, including the words “AI uses relationships between words to help interpret your message.”

Transition check at 30 fps for review 290a6987f405. The detector flagged three of eleven windows at the default threshold. Frame inspection cleared both intentional color wipes.

| Frame window center | Detector spikes | Frame review |
| --- | --- | --- |
| 3330 | 3326–3335 | The wipe covers the paper and reveals the parallel reading title directly. |
| 3342 | 3330–3335 | The same wipe finishes before the time edit. Frames 3336–3349 hold the destination title, then the words appear together. |
| 4594 | 4590–4593 and 4595–4599 | The wipe leads from transformation to the magnifying glass. |

Frames 3988, 4001, 4311, 4705, 5244, 5932, 6477 and 7444 passed both checks. The web render decodes to 7,773 frames. Audio and subtitle packets match the source review at both sizes. The tracker was tested at 390 and 1366 pixels with captions and playback controls visible.

### Transformer example at 2:15

Review 4a3cb34a6636 keeps the two sentences in a single white box through both steps. The numbered step and bars sit lower, with space above them. The caption beginning at 2:33.173 stays above the magnifying glass scene in the tracker. Carry this placement forward with the other caption ranges.

The transition detector passed frames 3988, 4001, 4311 and 4705. It flagged frames 4590–4593 and 4595–4599 around frame 4594. Frame inspection confirmed the existing wipe goes directly from the boxed example to the magnifying glass. The web and master copies preserve the previous audio, subtitle packets and frame counts.

### Transformer spacing adjustment

Review 611462667ca0 raises the white box and increases the spacing on both sides of the numbered step. For the cues starting between 2:13 and 2:33, the tracker places captions below the box at 38.6%. Carry the revised manifest ranges forward when installing this cut.

The detector passed frames 3988, 4001, 4311 and 4705. It flagged frames 4590–4593 and 4595–4599. Frame inspection confirmed the same intentional color wipe into the magnifying glass. Both renders preserve audio, subtitle packets and frame counts. Checked the player with captions and controls visible at 390 and 1366 pixels.

## Transformer footer review

Review 0bc5817d87c8 uses the shared [slim course footer](../../../../scripts/video/EDIT-SPEC.md#slim-course-footer) on every teaching frame. The exact preceding review is stored in `transformer-header.mp4` for comparisons. The other four projects now use the same footer in their review copies.

The source asset is `transformer-footer.png`. To reproduce the asset, run the [footer recipe](../../../../scripts/video/TECHNICAL-RECIPES.md#animated-lesson-production) with the title “Transformer” and a fresh output file. The renderer reads the 2560×112 PNG and draws it at the bottom before the full-screen outro.

The frame check verified the footer on all 7,674 teaching frames at both sizes, including the wipes and narrated close. The web and master exports have 7,773 frames. The audio, subtitle packets and WebVTT match the earlier cut. The tracker places nine previously automatic captions above the examples in the area freed by the old header. Use the latest manifest placement ranges during installation.

## Slim footers from Layers through Why Answers Vary

Each lesson has its own `-footer.png` asset built with the shared renderer and the lesson title. The `-header.mp4` files retain the original header versions for comparison. The [tracker](../../index.html?lesson=23&revision=space) opens the footer cuts. The [before and after page](../../understand-layout-visuals.html#lesson-23) links matching moments. Layers, Vector Space and How AI Answers are installed. The [revised Why Answers Vary cut](../vary-cut/README.md) is installed locally.

The 720p and 1080p copies were decoded and checked for footer placement through all teaching frames. The previous audio and subtitle packets, frame counts and English WebVTT text match. Captions that previously used automatic placement now use the open space above the examples. Use `manifest.json` for delivery hashes and the precise caption placement ranges.

## Layers sentence box

[Installed cut at 1:40](../../index.html?lesson=23&revision=space&at=100). The same drawing routine in `boxed-passage.h` now draws the rainstorm example in Transformer and Layers. The card opens for the second sentence, then holds steady above the values. Captions stay above the card throughout this example. The [comparison](../../understand-layout-visuals.html#lesson-23) uses `layers-before-box.mp4` for the earlier slim footer cut.
