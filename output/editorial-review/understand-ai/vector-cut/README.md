# Vector Space video review

[Open the revised video](../../index.html?lesson=24&revision=space&at=0) · [Compare matching scenes](../../understand-layout-visuals.html#lesson-24)

Installed in f958d232 and verified on the public site. The lesson reading and interactive drink exercise are unchanged.

The [previous 3:24 review](../layout/vector-space.mp4) supplies the voice track and English captions. The cut removes frames 2204 through 4474 inclusive from that review, including the prediction pause in the drink exercise. The original source clock had no such pause. The cut keeps the end of “more than two numbers” and joins at a quiet point before “AI uses this idea.” The new runtime is 3,862 frames at 30 fps, including the shared 99-frame ending.

- At 0:32 the lesson’s existing U.S. map and Albers projection place the cities and both mystery points. A zoom and line reveal the closest city.
- At 1:08 the Dallas coordinates give way to an example vector. The narration moves directly to AI.
- At 1:33 the sentence box shared with Transformer and Layers appears above the simplified meaning map. The moving point for “It” stays distinct from “cat.”
- At 1:58 the closing message follows the spoken wording.

To reproduce this review on the production Mac, start in the repository root. The previous layout folder must remain available. The final step updates lesson 24 in the tracker and its comparison page, transcript and review index. Run it after any earlier section-wide tracker refresh, before installation only.

```sh
folder=output/editorial-review/understand-ai/vector-cut
.video-venv/bin/python "$folder/vector_cut.py"
.video-venv/bin/python "$folder/verify_cut.py"
.video-venv/bin/python "$folder/update_tracker.py"
```
