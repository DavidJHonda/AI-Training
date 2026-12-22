# What’s an LLM? • The Lunch Counter

The final animation runs 2 minutes 25.8 seconds. The lesson box has the revised wording. The 720p export and English captions were installed in the local course in commit `17c50cac`.

- [1080p master](Whats-an-LLM-final-outro.mp4)
- [720p web copy](Whats-an-LLM-final-outro-720p.mp4)
- [English captions](Whats-an-LLM-final-outro.en.vtt) are also embedded in both files as a selectable track.

## Editorial notes

The opening gives viewers a chance to complete the phrase before the answer appears. The lunch counter returns when a banana changes the next prediction, and again when an order slip fills in one word at a time. The alternate endings illustrate what can vary even with exactly the same starting text. The lesson follows the reading’s introductory use of whole words. The separate Tokens lesson explains the smaller units.

All illustrations, motion, music, and effects were created for this version. The three definitions at 0:20–0:36 use a second AI voice generated locally with Kokoro (equal parts af_heart and af_sarah). The other narration is edited from the three existing NotebookLM recordings in the project. The audio is assembled from source passages, with a timed opening pause and room before the close. No voice was cloned. The 48 kHz recording in `Definitions.wav` is the 15.92-second insert, including the pauses. The uploaded example informed the pacing and use of a viewer challenge. No footage or audio was taken from it.

The approved navy title bar appears throughout the lesson. The illustrated peanut and grape labels are drawn by `labels.h`. The familiar phrases form a single prediction exercise. The final mix keeps the opening countdown and phone cues with no background music. At 2:22.50 the animation dissolves into the shared full-screen course outro. The silent card holds from 2:22.80 through 2:25.80.

## Editing

- `bar.png` contains the approved title bar at double size. To update it, run `node bar.cjs` from `branding/` with `@napi-rs/canvas` available and copy `work/bar.png` back to the animation directory.

- `voice.py` lists each narration selection by source number, start, end and trailing gap in seconds. The assembler writes a timed edit list in `work/edits.json`.
- `film.cpp` draws the artwork using Core Graphics and Core Text. `scenes.h` choreographs each scene in seconds. `render.h` handles the 30 fps frame buffer. The scene coordinates use a 1280 × 720 canvas rendered at 1.5× for the master.
- `score.py` builds the earlier scored mix. `cues_only.py` uses its opening countdown and combines the voice with phone cues. `export_final.py` renders the animation directly with that music-free WAV and the shared outro.
- `captions.txt` supplies reviewed caption starts and line breaks. The optional `align.py` writes a word timing reference using a locally cached speech recognition model. If narration timing changes, retime the corresponding scenes, cues, and captions before exporting.

## Rebuild on this Mac

Run these commands from this directory in the original repository. The project’s video environment and Apple command line developer tools are required. The source recordings are `Prompts/whats-an-llm-1.mp4`, `-2.mp4`, and `-3.mp4`. The following commands replace the final exports in this directory. The original videos and v2 remain available separately. Make a versioned copy before trying a different edit.

```sh
mkdir -p work
py=../../.video-venv/bin/python
"$py" inspect_audio.py
"$py" voice.py
"$py" score.py
"$py" render.py
"$py" finish.py
"$py" webcopy.py
"$py" cues_only.py
"$py" export_final.py
"$py" check_release.py
```

For quick scene previews, run `sh compile` and then `"$py" preview.py 3 7 16 45 88 115`. The contact sheet is written to `work/sheet.jpg`. Use `check_release.py` for the 4,374-frame final cut. The older `check.py` checks the pre-outro exports.
