# What’s an LLM? · NotebookLM voice review

Shipped locally in `5ac988fd` and queued for batch deployment. See the [release review](../../video-audit/whats-an-llm-notebook-voice-2026-12-21/REVIEW.md).

- Definition-preview.mp4 covers 10.500–40.667 in the full video, from opening a website through the introduction to training.
- Definitions.wav contains the 15.920-second replacement at 20.380–36.300, mono PCM, 24-bit, 48 kHz.
- Whats-an-LLM-NotebookLM.mp4 and Whats-an-LLM-NotebookLM-720p.mp4 contain the approved 1080p and 720p video streams, respectively. Both use Whats-an-LLM-NotebookLM.en.vtt.

## Recording choices

Neither of the two uploads contains the entire passage. These are edited NotebookLM readings. The word “billions” gives a typical scale for the internal settings. The existing on-screen wording “a huge number” is more general. The Language examples are in the same order as the animation. The Model wording follows the revised lesson exactly.

| Source in Prompts | Passage used |
| --- | --- |
| narration-1.mp4 | “billions of internal settings” and “to predict” |
| narration-2.mp4 | “a mathematical” and “what comes next” |
| whats-an-llm-1.mp4 | “Large means” and “And model” |
| whats-an-llm-2.mp4 | “training” |
| whats-an-llm-3.mp4 | full Language passage |
| does-ai-think-v15.mp4 | “learned during” |
| how-ai-learns-2.mp4 | “system that” |
| what-is-ai-3.mp4 | “uses learned patterns” |

## Rebuild and checks

Run from this directory with the project video environment. The original work/source files and work/cues-only.wav are in the sibling whats-an-llm-animated directory. To regenerate the two raw WAVs and word transcripts, run locate.py with the cached small.en model. The original export.py checks for the pre-release course video. After shipping, use the preserved pre-release copy in whats-an-llm-animated as the baseline in a separate working copy if rebuilding. Source identifiers in mix.py are a and b for the uploads, 1–3 for the earlier LLM recordings, t for Does AI Think, h for How AI Learns, and w for What Is AI. Edit tuples give source, start and stop in seconds, gain in dB, and optional tempo ratio. Numbers between tuples are gaps in seconds.

Playback was checked across the definition edits in the encoded preview. export.py compares the picture streams, embedded captions, audio before and after the edit, replacement audio, duration, and silent ending. The course video is read only as a baseline.
