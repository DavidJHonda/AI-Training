# Understand AI · Visual revision

The [scene guide](REVIEW.md) links to each local review copy. This is a revision of the 10 published animation projects with the 18 visual changes from the Work With AI style review. No course assets are installed by these scripts.

- The source of the artwork and title strip is each matching project under `output/understand-ai-animated`. The source checks use the published MP4 hashes in the [first review manifest](../manifest.json). The C++ files here override selected scenes. The shared drawing changes remove the checker strip and reveal each line of written text together.
- Each frame uses the original project clock. The saved cut points and prediction pauses map that clock to the first review soundtrack. Only the voice and subtitle streams from that review MP4 are copied. The revision uses the existing English sidecar and transcript. There are no new spoken lines.
- The live version, earlier review copy, title art, timeline and earlier WebVTT must be available locally. MP4 renders are local files. Run the commands below from the repository root on the production Mac with the video environment and course fonts.
- A bare number builds the 1080p master at `output/understand-ai-animated/<lesson>/review-v2.mp4`, the 720p review copy here and a verification record. The `p` prefix previews the storyboard, `f` samples the final file and `q` rechecks a completed lesson. Frame samples in `checks.json` use the review timeline in seconds.
- Run the tracker and frame comparison steps only after all ten renders pass. They update local review pages. The player keeps its browser storage key and uses a new checkbox for this round.

```sh
folder=output/editorial-review/understand-ai/second
.video-venv/bin/python "$folder/rebuild.py" 17 18 19 20 21 22 23 24 25 26
.video-venv/bin/python "$folder/compare.py"
.video-venv/bin/python "$folder/tracker.py"
```

At review time use the individual scene buttons to compare the motion with the voice. The tracker retains the separate Tokens narration note about whether the example ID could vary across tokenizers.
