# Start Smarter · Numbered teaching points

[Review the first change](../../index.html?lesson=1&revision=space&at=48) · [Compare frames](../../start-numbers-visuals.html) · [Checks](manifest.json)

[What Is AI?](../../index.html?lesson=1&at=48) shipped locally in `f5eddac5` and is queued for batch deployment. [Release record](../../../../video-audit/what-is-ai-2026-12-28/RELEASE.md)

[Why Learn AI?](../../index.html?lesson=2&at=67) shipped locally in `88aba8d7` and is queued for batch deployment. [Release record](../../../../video-audit/why-learn-ai-2026-12-28/RELEASE.md)

The poster editor has no top strip. Its two examples and question move up together. All 4,246 frames retain their timing and the audio and captions match the baseline. All five numbering updates are installed locally.

[AI is Different](../../index.html?lesson=3&at=132) shipped locally in `76770938` and is queued for batch deployment. [Release record](../../../../video-audit/ai-is-different-2026-12-28/RELEASE.md)

In **AI is Different**, the [spreadsheet](../../index.html?lesson=3&at=132) starts centered and moves left at [2:26](../../index.html?lesson=3&at=146) as the handwritten note slides in. The comparison heading appears once both formats are visible. The [cooking comparison](../../index.html?lesson=3&at=90) and the [playlist check](../../index.html?lesson=3&at=182) keep their previous edits.

In **Does School Matter?**, the [launch examples](../../index.html?lesson=6&at=46) use the standard numbered headings, starting with Sales projections. The [recap](../../index.html?lesson=6&at=85) keeps the three row numbers under a single heading. Shipped locally in `2ede31e9` and queued for batch deployment. [Release record](../../../../video-audit/does-school-matter-2026-12-28/RELEASE.md)

In **Learn with AI**, the [four moves](../../index.html?lesson=7&at=130.9) use the same centered headings throughout the example. Review the [complete prompt](../../index.html?lesson=7&at=158) and [citation demonstration](../../index.html?lesson=7&at=165) without the extra controls. Shipped locally in `c0ed2dab` and queued for batch deployment. [Release record](../../../../video-audit/learn-with-ai-2026-12-28/RELEASE.md)

Lessons 1, 2, 3, 6 and 7 use one primary numbered set at a time. The
[production guideline](../../../../scripts/video/EDIT-SPEC.md#number-connected-teaching-points)
and the tracker use the same hierarchy. The slim footer exports are the
baseline. Keep those files in place for comparison. The player loads a
separate review copy and uses its own completion checkmark for each lesson.

Use the course video environment, original artwork, fonts and Apple toolchain
on the production Mac. From the repository root, run these commands before
installation. Preview sheets go into `tmp/ss-numbers`. The first two scripts
also accept a list of lesson numbers after the operation.

```sh
folder=output/editorial-review/start-smarter/numbers
.video-venv/bin/python "$folder/build.py" preview
.video-venv/bin/python "$folder/build.py" render
.video-venv/bin/python "$folder/verify_numbers.py"
.video-venv/bin/python "$folder/update_numbers.py"
```

The renderer uses the original animation clock and the published audio,
embedded subtitles and VTT. The verifier checks both resolutions against the
baseline before the tracker refresh. To test playback, the scene buttons,
caption counts and review state, run `verify_tracker.cjs` with Node and
Playwright while the local screening room is running on port 18974.
