# AI Course

## Narration and video review

- Start with existing transcripts, English VTT captions, timestamps and edit
  notes for the exact recording. Use local Python and FFmpeg for bulk analysis,
  alignment and comparisons. Return concise findings and time ranges to the
  conversation. Never load large batches of audio clips into context.
- When a decision requires listening, bring in only the shortest useful excerpt
  or comparison pair. Reuse earlier findings before requesting the same audio
  again. If context keeps compacting, stop sending clips and continue from
  saved notes instead of repeating the batch.
- Save intermediate results in the lesson's local working folder. Record the
  source path and version, time ranges, findings and what still needs listening.
  Check that the recording matches before reusing those notes across sessions.
- Follow [Narration Review](scripts/video/NARRATION-REVIEW.md) and the
  [video workflow](scripts/video/README.md). Preserve required listening checks
  for edits and the full final video. Clearly flag anything still unheard.
