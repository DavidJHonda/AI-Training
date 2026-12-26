# Start Smarter · Slim footer reviews

These seven cuts keep the published edit timelines, audio and English captions. Review them in the [tracker](../../index.html?lesson=1&revision=space&at=0) or [compare matching frames](../../start-footer-visuals.html). All seven shipped locally in `e0dba499` and have been verified on the public site.

## Rendering

From the project root on a Mac with the course fonts, Apple developer tools, the original artwork and the video environment, run the following commands. The first command takes one or more lesson numbers.

```sh
folder=output/editorial-review/start-smarter/footer
.video-venv/bin/python "$folder/produce.py" 1 2 3 4 5 6 7
.video-venv/bin/python "$folder/verify.py"
.video-venv/bin/python "$folder/review_start.py"
```

- The renderer draws each lesson from its original animation project and the approved editorial inserts. It uses the previous detail exports for the audio, embedded English track, sidecar captions and frame count. Keep those files in place.
- On the 1280 × 720 design canvas, the 56 px course footer replaces the 80 px header. Move each scene up 56 px, allowing the top 24 px of original artwork to become visible. Extend the app backgrounds to the top edge and recenter the toolbar text. The lunch-order sequence in What’s an LLM? also moves up 19 px before its three-step summary, and the last label moves up 20 px. Preserve the full-screen URL outro.
- The verifier checks the footer and frame clock on both exports, compares audio and subtitle packets and validates the URL card. The original tracker preparation script checks the pre-install baseline. Keep the current installed status when refreshing an approved release. It preserves earlier notes and gives the new review its own checkmark.
- In the tracker, enabling captions opens space just above the picture. Turning captions off restores the regular 16:9 player. The MP4 frame stays 16:9 throughout.
