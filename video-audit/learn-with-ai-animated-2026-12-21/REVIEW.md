# Learn with AI • Animated v1

Full original animation, 212.03 seconds. [Watch](../../output/start-smarter-animated/learn-with-ai/Learn-with-AI-v1-720p.mp4) · [Dialogue](../../output/start-smarter-animated/learn-with-ai/Learn-with-AI-v1-720p.en.vtt) · [Source timings](../../output/start-smarter-animated/learn-with-ai/timeline.json) · [Scene code](../../output/start-smarter-animated/learn-with-ai/lesson.h). Review copy only. No course changes, commit or deployment.

## Narration verdict — KEEP

The current course reading in [index.html](../../index.html) and [lesson source](../../lessons/learn-with-ai.md) inform the selection. The narration teaches the main points and keeps the required close. The examples use original motion graphics throughout. No board inserts, outside footage, score or new sound effects.

| Approximate start | Teaching and picture | Review |
|---|---|---|
| 0:00.00 | A planner fills up. The clock cannot add four hours. An always-available practice partner can offer another explanation. | TAUGHT |
| 0:45.00 | Compare a standard chat, studying class material in Gemini Notebook and coaching with ChatGPT Study mode or Gemini Guided Learning. | TAUGHT |
| 1:31.00 | Verify with class materials and ask a teacher. Gather the notes, slides and sources for a specific test. | TAUGHT |
| 1:51.00 | Sources build on the left and study aids on the right. The result includes quizzes, flashcards, guides, overviews and mind maps. | TAUGHT |
| 2:11.00 | Keep subjects separate and add all relevant materials. A math question intrudes into a history quiz to show why this matters. | TAUGHT |
| 2:29.00 | Quiz yourself before seeing answers. The ten-question prompt builds in order. Follow the citation from the press example to the class notes. | TAUGHT |
| 2:53.00 | Show where you are stuck, try a step and request a hint or a new explanation. The algebra diagram shows subtracting six on each side and leaves the rest to the learner. | TAUGHT |
| 3:14.00 | The learner does the thinking. AI helps identify the next step. | TAUGHT |
| 3:20.00 | Use AI to learn, not to skip the learning. Practice. Ask questions. Explain it yourself. | MET · spoken close |

## Audio edit

The NotebookLM narration comes from `Prompts/learn-with-ai-v15.mp4`, SHA-256 `9bb337a8add7b13288f5a0f28e5640b88f74058b0ca8def9b1c553c278f9aac7`. This matched the installed course MP4 at assembly. Kept the original performance and natural pauses. No added silence between phrases. The retained audio ends at source 229.70s before the old ending. The table records actual gaps around each join in the edited voice, measured in 10 ms windows below −47 dBFS RMS. A word boundary may have no quiet window. The linked timed transcript gives the exact resulting dialogue.

| Output join | Removed source seconds | Quiet before + after | Reason |
|---|---|---|---|
| 0:25.28 | 25.28–29.40 | 450 + 220 ms | Removed a superlative about effectiveness |
| 0:55.81 | 59.93–63.41 | 380 + 400 ms | Removed the board preview |
| 1:50.80 | 118.40–122.03 | 260 + 130 ms | Removed the graphic preview |
| 2:11.59 | 142.82–149.32 | 30 + 70 ms | Removed the technical introduction to the four moves |
| 3:05.05 | 202.78–203.66 | 240 + 180 ms | Trimmed the unclear connector before “Attempt” |
| 3:20.35 | 218.96–221.32 | 410 + 240 ms | Removed the closing board direction |

One additional same-voice repair restores “Move one” at 2:11.59. “Move” from 180.52–180.76s in the source replaces the clipped word at 149.32–149.56s. Output span 131.59–131.83s. The corrected caption follows the spoken phrase. At 3:05.05 the next instruction starts with “Attempt to answer the questions it asks you.”

## Playback and picture

Listened to the complete 720p soundtrack, including the joins and the silent ending. No remaining audible break identified. Checked the [picture at one-second intervals](seconds.jpg), selected larger frames and [25-frame strips](cuts.jpg) around the declared boundaries. This was sampled visual review. Continuous real-time viewing remains for owner review. The full-resolution master was machine checked. Reviewed the English captions, examples and final words.

Both sizes decoded to 6361 frames at 30 fps. Both English tracks match the 64 cues in the sidecars. The navy course header stays above the action until frame 6262, where the nine-frame dissolve begins. The URL card holds for 90 silent frames. [File hashes and checks](checks.json).

The [raw detector report](transition-guard.md) includes 30 passes and 12 flags. Each flagged interval was reviewed against the planned stripe transition. No unexplained flash or returning frame found.

| Frames | Detector | Visual finding |
|---|---|---|
| 451–460 | Possible stale image | Planned diagonal wipe settles cleanly |
| 871–880 | Possible stale image | Planned diagonal wipe settles cleanly |
| 1312–1322 | Possible stale image | Planned diagonal wipe settles cleanly |
| 1785–1795 | Possible stale image | Planned diagonal wipe settles cleanly |
| 2727–2736 | Possible stale image | Planned diagonal wipe settles cleanly |
| 2938–2947 | Possible stale image | Planned diagonal wipe settles cleanly |
| 3851–3861 | Possible stale image | Planned diagonal wipe settles cleanly |
| 4199–4208 | Possible stale image | Planned diagonal wipe settles cleanly |
| 4454–4464 | Possible stale image | Planned diagonal wipe settles cleanly |
| 4862–4871 | Possible stale image | Planned diagonal wipe settles cleanly |
| 5180–5189 | Possible stale image | Planned diagonal wipe settles cleanly |
| 5805–5814 | Possible stale image | Planned diagonal wipe settles cleanly |

## Local release

Approved and shipped locally in commit `5ac988fd`, pending batch deployment. No push or public deployment. Installed and built copies match the approved v1 720p export and its matching English VTT byte for byte. Installed MP4 SHA-256 is `6e1f611459d9a20403a5b5e3e16a4780c1ee1d7496865c34b61ba92132000930`. Both files use key `20261221animated1`. Runtime displays as 3:32.

Verified 6,361 decoded frames, embedded captions, silent ending and all 90 hold frames. The migration hash, player layout, site build and public file tests passed. Verified playback in the local built course with Chrome, including credit, runtime, all 64 captions, complete transcript and visual description, Move one, closing caption, caption-free URL card and end of playback. No eligible render scratch.
