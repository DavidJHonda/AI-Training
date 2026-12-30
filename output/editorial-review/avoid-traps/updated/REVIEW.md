# Avoid Traps · Review copies

[Start with the opener](../../index.html?lesson=27&revision=traps&at=0) · [Compare scenes](../../avoid-traps-updated-visuals.html)

Seven active lessons remain in this section. The opener shipped locally in `620123c5` and is queued for batch deployment. It uses a continuous take of the opening sentence and a new line about spotting hidden rip currents. Hallucination shipped locally in `4321d0fd` and is queued for batch deployment. It uses take 9 for the explanations and verification steps. Flattery Trap uses take 4 through the introduction to the three moves, then the previous cut from Move 1 through the closing line. Support Trap introduces three numbered situations, illustrates Sophie’s story without recreating any messages and adds a spoken prompt to get help now. The U.S. numbers remain visible throughout the first move. The live videos are unchanged. Document Trap shipped locally in `fba6262a` and is queued for batch deployment. Its four tips and closing message match the lesson. Trust Trap shipped locally in `4affb9c0` and is queued for batch deployment. Training Bias shipped locally in `b6043eaf` and is queued for batch deployment. Support Trap shipped locally in `f209a409` and is queued for batch deployment. Flattery Trap shipped locally in `3e244db2` and is queued for batch deployment. Earlier drafts are still available from the tracker. Each new cut has a separate review checkmark.

**[Avoid Traps](../../index.html?lesson=27&revision=traps&at=0)** · 1:18  
Listen to the new read of the opening sentence. The circle moves from the rip current to the 18% claim. After “Your goal is to spot them before you get pulled in,” the waves stay on screen for one second before the three questions.

**[Hallucination](../../index.html?lesson=28&revision=traps&at=0)** · 2:44  
Take 9 explains why 18% can fit the sentence without evidence. Follow the student through three checks. Identify the claim, ask AI for a citation and link, then open the link and verify the fact. The playlist offer stays on screen through a one-second pause.

**[Training Bias](../../index.html?lesson=29&revision=traps&at=0)** · 2:13  
The science teacher example now comes before the definition. Watch for the repeated advice and the missing work shift. The first clue leads into ten real founders. The second move returns to that list and asks who else might be on it.

**[Document Trap](../../index.html?lesson=30&revision=traps&at=0)** · 2:28  
Listen for a one-second pause after the tournament answer and another after Tip 4. The transition now says “The document trap goes beyond basketball.” The lease, contract and aid letter stay in view through the explanation.

**[Trust Trap](../../index.html?lesson=31&revision=traps&at=0)** · 2:18  
At 0:23, the notebook stays on screen beside Mom’s point. “Being somewhere you’ll ask for help matters.” The narration and timing are unchanged.

**[Flattery Trap](../../index.html?lesson=32&revision=traps&at=0)** · 3:04  
At 1:05, follow the underline in the AI response as the narrator explains the topic, missing position and thesis question. The essay stays unmarked. At 2:02, the training explanation leads straight into the three moves. The rubric comes in Move 3.

**[Support Trap](../../index.html?lesson=33&revision=traps&at=0)** · 3:17  
The three situations are numbered on teal. Watch how the student practices talking to Mom. Navy starts with Danger. Sophie’s story uses a turned photo frame and a phone with no readable messages. Listen for “If someone may be in danger, get help now.” The U.S. numbers stay through the first move, followed by the counselor’s door and a reminder about safety and secrecy.

Review ID 34 is retired. The original Fake Trap materials are preserved for reference.

## Production notes

The following commands document the historical build, including the retired lesson. Use lesson IDs 27 through 33 for new work. The original course files must still match the source hashes. The renderer uses the original animation projects, slim course footer and silent URL outro. Training Bias follows a new timeline assembled from takes 4 and 5, the third bridge recording and the earlier course audio. Fake Trap uses the original female narration, the preserved three-checks line, take 3 for the group chat and help request, and take 2 for the different weeks. The export includes a 1080p master, a 720p review copy and matching English captions for each video.

```sh
dir=output/editorial-review/avoid-traps/updated
.video-venv/bin/python "$dir/build.py" render
.video-venv/bin/python "$dir/check.py" allchecks
.video-venv/bin/python "$dir/tracker.py"
node "$dir/verify.cjs"
```

For the last step, serve the tracker on port 18974 with Playwright and Chrome available. The test uses isolated browser contexts. The manifest includes frame counts, source and export hashes, audio correlations, caption counts and edit boundaries. Cuts and holds use the original timeline. The review marks in the tracker use the revised timeline. Flagged wipes are checked frame by frame before the tracker is updated.
