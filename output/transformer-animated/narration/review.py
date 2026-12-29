import json,re,pathlib
from pathlib import Path
def stamp(t):
 t=round(t);return f'{t//60}:{t%60:02}'
def clean(s):return re.sub('[^a-z0-9]','',s.lower())
edit=json.load(open('edit.json'))
S=edit['segments']
raw=[json.load(open(f'transformer-{i}.json')) for i in (7,8,9)]
hard=[s.strip('“”') for s in Path('../../../gemini-notebook/transformer/PROMPT.txt').read_text().splitlines() if s.startswith('“')]
assert len(hard)==12
text=' '.join(c['text'] for c in S)
for line in hard: assert clean(line) in clean(text),line
out=['''# Transformer · narration review

**Recommendation — use the 3:24 audition.** Earlier take 3 defines context, 4 introduces the pronoun examples and 5 brings the listener back to both examples. Take 8 carries the explanation. Take 7 supplies the clean cat reading and the shorter second step. Take 9 supplies the opening question and two transitions. The current course recording supplies the definitions, the first step, the suitcase clue, the starting embeddings and the close. The edit uses recorded speech only. The master runs 203.99 seconds before a visual outro.

**Source QA — PASS.** Checked against the current Transformer lesson in index.html, the upload lesson and the recording brief. Keep the eight-word gap and describe a possible loss of context. The word-order example uses the lesson’s simplified whole-word tokens. The video should keep that convention explicit. No additional lesson text needed.

**Listening.** Reviewed all three timecoded transcripts, sampled their pictures and checked selected audio, including the questionable readings. Heard the assembled audition throughout and rechecked revised joins. The raw comparison quotes below use automatic transcripts with approximate ranges and selected corrections by ear. They can contain transcription errors. Only the selected audio has had a complete listening pass. No final picture or caption review yet.

## Individual recordings

### transformer-7.mp4 · 4:34 · REPAIR

The rainstorm reading and learned-patterns explanation are clear. Around 1:27 the model simply misses the reference. Use 8’s conditional wording and question instead. Around 2:28 the two steps need a link to the paper. The position example omits the actual numbers. Cut the extension after 4:19 about machines comprehending true meaning. No additional lesson material recommended.

### transformer-8.mp4 · 4:44 · REPAIR

Best on both opening puzzles, the running summary, the paper and the two-step transition. Replace the garbled “fell asleep” at 1:40 with both sentences from 7. Omit the absolute claim at 1:15, the “omniscient” claim at 2:30 and the certainty about deducing intent at 3:37. Around 3:24 the lead-in stumbles and “Empty means not heavy” gives the wrong impression. Keep the clean “turn on” line and use the current suitcase explanation. Drop the extra ending. No additional lesson material recommended.

### transformer-9.mp4 · 4:12 · REPAIR

Useful conversational questions. The pronoun examples lose the full clues. At 1:17 the model invariably forgets. At 2:01 the speaker claims the change permanently solved the problem. Use only the return to the cat ahead of this claim. The training explanation needs learned patterns, the order example needs positions and the close changes both lines. No additional lesson material recommended.

## Best-of plan

Each row compares the source passages and identifies the selected audio. The times below are source times. The final edit list follows the comparison.
''']
rows=[
('Opening, tokens, starting numbers and whole words','TTS',[(0,4),(0,3),(0,5)],'9’s question and the current plain-language definitions.'),
('Context and both meanings of light','TRS',[(7,8),(7,11),(8,10)],'3 explains how surrounding text shapes meaning. Go directly to the two readings of light in 8 without announcing a list.'),
('Both pronoun examples and the takeaway','TRS',[(8,11),(12,17),(11,13)],'4 introduces pronouns without a numbered label. 8 makes both referents explicit.'),
('One word at a time and the running summary','TRT',[(12,14),(19,20),(14,16)],'8 has the exact explanation.'),
('Rainstorm and what fell asleep','TST',[(14,15),(22,25),(18,19)],'7 for the pair of sentences, then 8 for the question and answer.'),
('Why details can fade','WRW',[(16,19),(27,28),(20,23)],'8 preserves “could” twice.'),
('2017, eight Google researchers, paper, T and importance','RRS',[(20,22),(30,32),(24,26)],'8 explains the significance immediately.'),
('Reading together and the eight intervening words','TTT',[(23,26),(34,35),(27,29)],'9 returns to the same cat. 8 makes the direct link.'),
('Limits of the improvement','SWW',[(25,25),(36,36),(30,31)],'Omit sweeping claims about memory.'),
('From the paper to two steps','SRS',[(27,28),(37,38),(32,33)],'8 directly connects both ideas.'),
('Attention and mixing the cat clue','TTS',[(28,30),(39,40),(34,35)],'Current first step, then 8’s cat example.'),
('Transformation, trained patterns and summary','RRW',[(30,32),(41,42),(36,39)],'7 gives two short sentences and the exact summary.'),
('Turn on and empty','TST',[(33,34),(47,49),(40,42)],'5 introduces the return with “Let’s return to our examples.” Cut at the end of “examples” before the technical explanation. 8 for brightness, current for weight.'),
('Who was thirsty and what the cat drank','TRS',[(35,35),(50,53),(43,43)],'8 asks both questions and answers them.'),
('Sarcasm and idioms','STT',[(36,38),(45,45),(46,47)],'8 after the concrete examples.'),
('Why order matters','TTR',[(40,41),(55,56),(48,49)],'9 poses the question and the current track answers it.'),
('Same starting embeddings and two events','SSS',[(42,43),(57,59),(51,53)],'Current track explicitly names both tokens and embeddings.'),
('Positional encoding and 1, 2, 3','SRS',[(44,45),(60,62),(54,57)],'8 counts each word, then current gives the exact takeaway.'),
('Closing pair and clean ending','TTS',[(46,48),(66,70),(59,60)],'Current version ends cleanly after the approved wording.')]
for point,grades,ranges,choice in rows:
 out.append(f'### {point}\n\n{choice}\n')
 for i,(g,(a,b)) in enumerate(zip(grades,ranges)):
  seg=raw[i]['segments'][a:b+1]
  q=' '.join(c['text'].strip() for c in seg).replace('main rainstorm','May rainstorm').replace('to way surrounding','to weigh surrounding')
  if i==1 and a==22:q=q.replace('fell asleep.','fell [unclear].')
  out.append(f'- {7+i} · {dict(T="TAUGHT",R="RICH",S="THIN",W="WRONG")[g]} · {stamp(seg[0]["start"])}–{stamp(seg[-1]["end"])} · “{q}”')
 out.append('')
out.append('## Required wording\n\nTimes refer to the containing passage. The final pair must also end the track. Both 7 and 8 continue speaking after it.\n\n|Line|7|8|9|Audition|\n|---|---|---|---|---|')
for line in hard:
 answer=[]
 for roll in raw:
  seg=roll['segments']
  hit=next((k for k in range(len(seg)) if (line not in hard[-2:] or seg[k]['start']>230) and clean(line) in clean(' '.join(c['text'] for c in seg[k:k+3])) and clean(line) not in clean(' '.join(c['text'] for c in seg[k+1:k+3]))),None)
  answer.append('MISSED' if hit is None else 'MET '+stamp(seg[hit]['start']))
 out.append('|'+line+'|'+'|'.join(answer)+'|MET '+stamp(next(c['at'] for c in S if clean(line) in clean(c['text']) and (line not in hard[-2:] or c['at']>180)))+'|')
out.append('''

## Audition edit list

The table gives precise assembly times, including the quiet edges. The one-second gap after “meant the cat” runs from 83.94 to 84.94 seconds at a −45 dB threshold. The recording includes a breath before the paper. No retiming or generated words. All source changes sit under course animation. See edit.json for the gains and extra silence.

|Start|Source|In–out (seconds)|Spoken passage|
|---|---|---|---|''')
for c in S:out.append(f'|{c["at"]:.2f}|{c["source"]}|{c["start"]:.2f}–{c["end"]:.2f}|{c["text"]}|')
out.append('''
## Proposed picture treatment

Keep the existing numbered animation and slim footer. The new recordings supply audio. Still samples only for the visual comparison. The sequential drawing in 7 around 1:30 is a useful reference. Its two panels around 2:31 would reveal both steps early. The technical schematic in 8 around 2:01, the red failure graphic in 9 around 1:30 and mathematical notation around 2:31 in 9 distract from the spoken example. No imported footage proposed.

- **0:00–0:58** Move from message to tokens to a row of numbers. Introduce context through the words around “light.” Skip problem labels and numbered headings here. Show the complete light examples, then both pronoun examples. Keep the clues for the return.
- **0:58–1:25** Move a reading marker over the full sentence. A small running summary can gradually lose “cat” as the words advance. Restore it on the answer. Hold the final frame for the measured pause.
- **1:25–1:53** Give the paper title and year a distinct moment. Return to the same full sentence and connect “it” to “cat” across eight words.
- **1:53–2:19** Keep the sentence in its white panel. Show circle 1 with Attention and circle 2 with Transformation as each step arrives. Show the information from cat changing the row for it, then the refinement.
- **2:19–2:42** Bring back the original sentences as the narrator says “Let’s return to our examples.” Reveal “turn on,” “empty,” “thirsty” and the milk as each line lands. Use a brief contextual example for sarcasm or idiom.
- **2:42–3:16** Keep the two word orders visible together. Show the same initial rows moving with their words. Reveal the three stamps on the count. Avoid implying that the numerical stamps are actual embedding values.
- **3:16–end** Match the two spoken lines and follow with the standard silent URL outro. Rebuild captions and tracker timing after picture lock.

All picture changes remain proposed. Neither the current animation nor the course video has been replaced.
''')
Path('Review.md').write_text('\n'.join(out))
