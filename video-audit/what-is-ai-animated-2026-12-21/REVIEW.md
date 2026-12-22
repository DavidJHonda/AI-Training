# What Is AI? • Animated v1

Full original animation for review, 2 minutes 35.1 seconds. The existing llms entry, course video and captions are unchanged. No installation or deployment. The [scene plan](../../output/what-is-ai-animated/PLAN.md), [dialogue and caption timings](../../output/what-is-ai-animated/What-Is-AI-v1-720p.en.vtt) and [source selections](edits.json) document the whole cut. The current index.html reading, board content and CLOSE_BOARDS.llms supply the teaching and closing words.

## Narration verdict — KEEP

| Start | Teaching check | Finding |
|---|---|---|
| 0:00 | Project, desk, friend, AI | RICH. The question and “Nothing. It’s a desk.” land separately. The friend helps brainstorm and AI can list ideas in seconds. |
| 0:21 | All ten ideas | RICH. Each is spoken in order, including the Industrial Revolution. |
| 0:36 | Definition | RICH. “AI is software built to do things that used to take a human brain.” |
| 0:40 | Uses and limits | TAUGHT. The project demonstrates suggestion. The narrator covers understanding, summarizing and translating, then cautions against assuming human thought or ten good results. |
| 0:57 | Two familiar kinds | TAUGHT. “Two kinds you already use” avoids implying an exhaustive classification. |
| 1:03 | Recommendation | RICH. Rank existing choices, select the likely match, then Netflix, Spotify and Maps. |
| 1:20 | Generation | TAUGHT. Creating an output, prompt as question or instructions, and all six output forms are spoken. The example shows the input and result together. |
| 1:40 | Everyday uses | RICH. Recommendations, navigation, face recognition, voice assistants and chatbots, including the jobs and named examples. |
| 2:20 | Takeaway | TAUGHT. “AI was already part of your day before chatbots arrived.” Then “This course focuses on generative AI.” |
| 2:27 | Close | TAUGHT. “You’ve got a tool that can help. What can it help you do?” |

The source and dialogue agree on the required points. The visual additions connect one chosen history topic to a song and chat. The example selection belongs to the student. No outside footage, board JPG, music or additional audio cues. No LAB. The five app icons are the graphic mentioned in the narration.

## Audio sources and joins

Prompts/what-is-ai-5.mp4 supplies the conversational opening, full list, definition, distinctions, prompt, recap and course focus. Prompts/what-is-ai-v19.mp4 matched the local installed video byte for byte at production time. It supplies the five uses, takeaway and closing. SHA-256 identities are checked in [sources.py](../../output/what-is-ai-animated/sources.py). The earlier take restores the examples and course focus missing from the installed narration. Removed the old board directions, extra classification introduction, detour into learned patterns and unrelated forecasts. Kept the everyday overview to orient the viewer.

[Edit list](edits.json) times are in seconds. Added spaces after clips, in order, are 0.40, 0.25, 0.08, 0.03, 0.40, 0.60, 0.04, 0.21, 0.40, 0, 0 and 1.25 seconds, in addition to the retained natural pauses. The response to the desk comes about 1.3 seconds after the question. The final answer-free question ends about 1.6 seconds before the dissolve. Normal 32 ms clip edges measured below −55 dBFS RMS. The one intentional word edit replaces “could” with “can” from the same narrator’s preceding sentence at 149.361–149.493. Short ramps protect those speech edges. Listened to the entire encoded web soundtrack including those two joins, all source switches and the silence. No unreviewed audio seams. Both outputs measure −17.7 LUFS integrated, −1.4 dBTP. Reference animation measured −17.6 LUFS.

## Picture and release checks

Both exports decoded to 4,653 frames at 30 fps. Both embedded English tracks match the 64 timed cues in their sidecars. No caption gives away the desk response or runs into the outro. Checked the picture across the full web timeline at one-second intervals, selected larger frames, and all 25 frames around each of the 37 declared boundaries in condensed strips. This was sampled visual review, not continuous real-time playback. Verified header region throughout the lesson. The final question holds over the completed notebook. At frame 4554 the full frame dissolves over nine frames. The final 90 frames match the approved URL card with silent audio.

The [unaltered detector report](transition-guard.md) records 30 passes and seven flags. Each flagged interval shows the planned continuous diagonal stripe wipe with a fixed header. No old frame returns after the reveal. No threshold changes.

| Frames flagged | Manual finding |
|---|---|
| 424–434 | Desk to friend chat, clean wipe |
| 1075–1084 | Berlin Wall to definition, clean wipe |
| 1719–1728 | Notebook to two jobs, clean wipe |
| 2380–2390 | Recommendations to generative example, clean wipe |
| 2978–2987 | Song comparison to everyday overview, clean wipe |
| 4178–4187 | Chat to takeaway, clean wipe |
| 4389–4398 | Course focus to closing notebook, clean wipe |

See SHA256SUMS for the candidate identities. Course player and live-site checks belong to a later approved install.
