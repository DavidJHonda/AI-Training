# Understand AI · Numbered teaching points

[Review Transformer](../../index.html?lesson=22&at=0) · [Compare matching frames](../../understand-numbers-visuals.html) · [Verification results](manifest.json)

[Understand AI](../../../../video-audit/understand-ai-opener-2026-12-28/RELEASE.md) shipped locally in `21f14112`. [Tokens](../../../../video-audit/tokens-2026-12-28/RELEASE.md) shipped locally in `e2d1aca6`. [How AI Learns](../../../../video-audit/how-ai-learns-repair-2026-12-28/REVIEW.md) shipped locally in `9753627b`. [How AI Answers](../../../../video-audit/how-ai-answers-2026-12-28/RELEASE.md) shipped locally in `63fda987`. [Why Answers Vary](../../../../video-audit/why-answers-vary-numbering-2026-12-28/RELEASE.md) shipped locally in `2ae2925b`. [Transformer](../../../../video-audit/transformer-repair-2026-12-28/RELEASE.md) shipped locally in `7259c318`. All six are queued for batch deployment.

Six revised copies use the [course numbering guideline](../../../../scripts/video/EDIT-SPEC.md#number-connected-teaching-points). Tokens drops 112 frames from the recap. The retained audio packets are unchanged and the captions and transcript follow the new timing. How AI Learns uses the [approved audio edit](../../../how-ai-learns-animated/narration/edit.json). Transformer uses the [approved narration](../../../transformer-animated/narration/Transcript.md) with a one-second pause before the paper. Why Answers Vary adds one second after the overview and one second after “temperature.” The other two lessons retain their original timing. Each review has a separate checkmark. Earlier notes and scene links remain available.

| Lesson | What to watch |
| --- | --- |
| [Understand AI](../../index.html?lesson=17&at=55) | Watch the three question marks and the numbered cards appear in time with the narration, as in the Work With AI opener. |
| [How AI Learns](../../index.html?lesson=19&at=0) | The shot leads into the loop. The model and training data appear together. The three phases follow without a second loop explanation. Check [the transition to the phases](../../index.html?lesson=19&at=69) and [the warning before the math](../../index.html?lesson=19&at=150). |
| [Tokens](../../index.html?lesson=20&at=128) | The question and [When AI Responds](../../index.html?lesson=20&at=149.6) use verified cl100k_base IDs. The token “ name” is 836 in both. Spaces count in the lookup, with the visible markers confined to the earlier explanation. |
| [Transformer](../../index.html?lesson=22&at=0) | Context leads into two examples. Compare the [fading connection](../../index.html?lesson=22&at=75) with the [direct link](../../index.html?lesson=22&at=107.79). The paper leads into two numbered steps. [Return to the examples](../../index.html?lesson=22&at=138.81) and watch the clues appear. [Positional encoding](../../index.html?lesson=22&at=184.11) counts only the words in “dog bites man” after the two sentences have been compared. |
| [How AI Answers](../../index.html?lesson=25&at=20.3) | The four headings carry the numbers. The numbers under the words mark positions. The demonstration begins with “Follow the last token.” |
| [Why Answers Vary](../../index.html?lesson=26&at=32) | Keep the labels beneath Token choice unnumbered. [Sampling](../../index.html?lesson=26&at=36) starts a separate pair. Compare [both definitions](../../index.html?lesson=26&at=123) and [Temperature beside the dial](../../index.html?lesson=26&at=130). Both pauses remain. |

Probability & Prediction, Embeddings, Layers and Vector Space use numbers for data or examples. Their current cuts remain in the tracker.

## Rebuild the review copies

Run from the project root on the production Mac with the installed course fonts, retained source projects and prior exports. Append one or more lesson numbers to limit preview, render or verification. Review copies are separate from the course assets. For How AI Learns and Transformer, keep the approved narration WAVs in their project folders. The update checks all six records before refreshing the tracker.

```sh
folder=output/editorial-review/understand-ai/numbers
.video-venv/bin/python "$folder/make.py" preview
.video-venv/bin/python "$folder/make.py" render
.video-venv/bin/python "$folder/make.py" verify
.video-venv/bin/python "$folder/update.py"
node "$folder/verify_tracker.cjs"
```

The last check uses Playwright and the tracker server on port 18974. It runs in a fresh Chrome profile. The review player uses its upper caption area for all six cuts. Keep that placement for Transformer and Why Answers Vary when installing those revisions. Phone controls can briefly cover lower text when paused.
