# What Is AI? • Version 2

[Web video](What-Is-AI-v2-720p.mp4) · [1080p master](What-Is-AI-v2.mp4) · [English captions](What-Is-AI-v2-720p.en.vtt)

This version shortens the opening of the [first cut](../what-is-ai-animated/README.md). The last spoken words before the list are “a list in seconds.” Ten illustrations and rows arrive in order from 19.90 through 23.20 seconds, 11 frames apart. The full list settles before the original wipe into the definition. All subsequent scenes, cues and the end card run 348 frames earlier. Duration is 2 minutes 23.5 seconds.

The original project remains separate. The same two local recordings, fonts and rendering tools are required. The commands below regenerate only the version 2 outputs. The comparison check also needs the first cut and its clean voice track.

```sh
mkdir -p work
py=../../.video-venv/bin/python
"$py" export_final.py
"$py" check_release.py
"$py" verify_edit.py
"$py" guard.py
```

The illustration timings are in scenes.h. The audio selections are in voice.py and the matching timed dialogue is in captions.txt. The [edit review](../../video-audit/what-is-ai-animated-v2-2026-12-21/REVIEW.md) documents the change and checks.
