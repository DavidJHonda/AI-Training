# Using the full frame

All six videos from `996ee3c8` are live. Their video and English caption files match the approved copies.

[Compare all six videos](../space-revisions-visuals.html) · [Start in the tracker](../index.html?lesson=3&revision=space&at=11) · [Verification records](manifest.json)

| Video | Review from | What to check |
| --- | --- | --- |
| AI is Different | [0:11](../index.html?lesson=3&revision=space&at=11) | The first point moves up to make room for the second. |
| What’s an LLM? | [0:59](../index.html?lesson=4&revision=space&at=59) | The first example starts lower. Pause at 1:06 to check the balance of the full stack above the footer. |
| Learn with AI | [3:15](../index.html?lesson=7&revision=space&at=195.5) | The question starts centered and moves up for the answer. |
| Context Matters | [0:53](../index.html?lesson=13&revision=space&at=53) | Follow Nate’s circled clue into the truck reveal. |
| Evaluation Matters | [1:48](../index.html?lesson=14&revision=space&at=108) | The example starts large under the fixed Dig Deeper heading. |
| Embeddings | [0:43](../index.html?lesson=21&revision=space&at=43) | Watch both rows fill in and pause at 1:13 to check Fizz and 10. |

The installed baseline is commit `13a7a6c2`. Each review uses the matching local animation project and previous 1080p master. The renderer copies the original video packets outside the affected keyframe ranges. Both exports use the installed audio, subtitle packets and English VTT.

## Rebuild and review

Run from the repository root on macOS with the local production assets and original installed files. The renderer checks the baseline before drawing. Scene edits are expressed in source time. Tracker links are in playback time.

```sh
folder=output/editorial-review/space-revisions
for id in 3 4 7 13 14 21; do
  .video-venv/bin/python "$folder/render.py" "$id" || exit 1
  .video-venv/bin/python "$folder/check.py" "$id" || exit 1
done
.video-venv/bin/python "$folder/update.py"
node "$folder/verify.cjs"
```

The browser check uses Playwright and the local review server on port 18974. It tests separate review checkmarks, notes, time links, playback, captions and the comparison page in temporary desktop and phone profiles.

## Publication checks

The [public course](https://besmarterthanthetool.com/course) matched [the release](https://github.com/DavidJHonda/AI-Training/commit/996ee3c8f9827ec4270969a3ee63e785714acf3c) at 2026-12-29 01:09:39 UTC. All six video files and all six English caption files matched the SHA-256 values in [the verification records](manifest.json).

| Video | English captions | Duration |
| --- | --- | --- |
| [AI is Different](https://besmarterthanthetool.com/course-assets/ai-is-different/ai-is-different.mp4?v=20261228-c65a9990) | [VTT](https://besmarterthanthetool.com/course-assets/ai-is-different/ai-is-different.en.vtt?v=20261228-c65a9990) | 3:34 |
| [What’s an LLM?](https://besmarterthanthetool.com/course-assets/whats-an-llm/whats-an-llm.mp4?v=20261228-a0923193) | [VTT](https://besmarterthanthetool.com/course-assets/whats-an-llm/whats-an-llm.en.vtt?v=20261228-a0923193) | 2:28 |
| [Learn with AI](https://besmarterthanthetool.com/course-assets/learn-with-ai/learn-with-ai.mp4?v=20261228-4993b6d3) | [VTT](https://besmarterthanthetool.com/course-assets/learn-with-ai/learn-with-ai.en.vtt?v=20261228-4993b6d3) | 3:34 |
| [Context Matters](https://besmarterthanthetool.com/course-assets/context-matters/context-matters.mp4?v=20261228-ca100f76) | [VTT](https://besmarterthanthetool.com/course-assets/context-matters/context-matters.en.vtt?v=20261228-ca100f76) | 3:35 |
| [Evaluation Matters](https://besmarterthanthetool.com/course-assets/evaluation-matters/evaluation-matters.mp4?v=20261228-f2b1c939) | [VTT](https://besmarterthanthetool.com/course-assets/evaluation-matters/evaluation-matters.en.vtt?v=20261228-f2b1c939) | 3:28 |
| [Embeddings](https://besmarterthanthetool.com/course-assets/embeddings/embeddings.mp4?v=20261228-4a7ae311) | [VTT](https://besmarterthanthetool.com/course-assets/embeddings/embeddings.en.vtt?v=20261228-4a7ae311) | 3:03 |
