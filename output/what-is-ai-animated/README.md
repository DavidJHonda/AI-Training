# What Is AI? • The blank page

[Watch the candidate](What-Is-AI-v1-720p.mp4) · [1080p master](What-Is-AI-v1.mp4) · [English captions](What-Is-AI-v1-720p.en.vtt)

The student starts with an empty history notebook. The ten suggested topics lead to a choice, the moon landing. The same subject becomes a song prompt and comes back in a chat and the final notebook. The song comparison is visual. The only sound is the edited narration.

[Scene plan](PLAN.md) · [Timed dialogue](captions.txt) · [Production review](../../video-audit/what-is-ai-animated-2026-12-21/REVIEW.md)

## Make another cut on this Mac

Make a versioned project copy before changing the edit. The export command replaces both local movies and their caption files in the working directory. It leaves the website alone.

```sh
mkdir -p work
py=../../.video-venv/bin/python
"$py" export_final.py
"$py" check_release.py
"$py" review.py
"$py" guard.py
```

- The shared video environment, Apple command line tools, installed fonts, two original recordings in Prompts and scripts/video are required.
- sources.py verifies the recordings. voice.py cuts 48 kHz audio and writes work/edits.json. The optional align.py uses the cached small.en model to regenerate word timing estimates. Timing changes also need corresponding updates in scenes.h, guard.py, captions.txt and the duration checks.
- film.cpp contains the drawing utilities adapted from the LLM project. scenes.h draws this lesson. render.h places bar.png above the animation. Use the shared render_title_bar.cjs with “What Is AI?” for any replacement title strip.
- For a quick preview run `sh compile && "$py" preview.py 10 26 70 86 117 150`. Inspect work/sheet.jpg.
- export_final.py applies the measured level correction and the standard course outro. remix.py documents the audio-only adjustment on the original render. The export already includes it.
- guard.py writes the original detector findings, including the planned wipes. Inspect the strips after every edit. The review covers this version only.
