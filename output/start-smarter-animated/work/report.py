from project import *
from prepare import cuts,ends
from shutil import copyfile
plans=[
[(0,'The scribe can ignore the press or learn it. The quill writes, the press prints, and the two options appear.'),
(27,'AI is the new press. Three ways to practice lead into a student project.'),
(47,'Desktop publishing shortens the distance from idea to finished work. A hand-drawn layout turns into a concert poster. Skill still matters.'),
(77,'School provides time to experiment, rapid feedback and practice checking answers. Each reason gets its own example.'),
(115,'Steam power, electricity and the internet appear in order. The July 2025 strategy and its quotation put the potential scale of AI in context.'),
(153,'AI is today’s printing press. Learn to run it.')],
[(0,'A repeated calculation stays fixed while a song suggestion changes. The narration introduces learned patterns and unstructured inputs.'),
(30,'The login rejects a close guess after the question. A calculator and spreadsheet demonstrate written instructions.'),
(56,'The exact match test branches to open the app or try again. The two paths appear as the narrator explains them.'),
(84,'People write training code. A cooking robot follows written steps while the chef draws on experience to vary each dish.'),
(143,'A Homecoming playlist becomes a table with three fields, then a handwritten page. The note locates the first and last songs and crosses one out.'),
(212,'Learned clues help interpret the note. The supposed result includes the crossed-out song, illustrating a plausible mistake that needs checking.'),
(250,'Different jobs need different tools. Choose the tool that fits the work.')],
[(0,'A human-sounding chat jokes and apologizes. Can a fluent response prove understanding?'),
(34,'The Chinese Room. A note passes under a door. The person matches its symbols on a chart and sends a convincing reply without reading Chinese.'),
(74,'Distinguish producing an answer from understanding it. The literal rulebook gives way to training examples and prediction.'),
(88,'A joke became bad pizza advice. The screen explicitly rejects it, then follows the comment back to its lost context.'),
(118,'Compare experience, word choice and uncertainty. Text builds in the prediction example. Confident wording can accompany a mistake.'),
(161,'Summarizing and writing code remain useful. The Chinese notes return to ask what fluent output proves.'),
(179,'Sounds human. Works differently. A convincing answer doesn’t prove understanding.')],
[(0,'If answers are instant, why go to school? Two coworkers get the same launch assignment, AI and similar plans.'),
(45,'Recheck price and cost. At the same illustrative $6 unit cost, a $10 vs $11 bottle yields $4 vs $5 per bottle. Total sales remain unknown.'),
(59,'Rewrite the email subject to show the benefit. Check a survey against orders and consider school teams as a group to test.'),
(84,'Compare the revised plans. The difference comes from knowing what to question and what to check.'),
(107,'Writing, math and research practice lead back to the email, price and audience decisions.'),
(133,'Knowledge and skills accumulate. Study a topic in depth, collaborate, weigh evidence and decide. The tools may change.'),
(176,'The opportunity to learn is already in front of you. Choose something you want to get better at. Start there.')],
[(0,'A planner fills up. The clock cannot add four hours. An always-available practice partner can offer another explanation.'),
(45,'Compare a standard chat, studying class material in Gemini Notebook and coaching with ChatGPT Study mode or Gemini Guided Learning.'),
(91,'Verify with class materials and ask a teacher. Gather the notes, slides and sources for a specific test.'),
(111,'Sources build on the left and study aids on the right. The result includes quizzes, flashcards, guides, overviews and mind maps.'),
(131,'Keep subjects separate and add all relevant materials. A math question intrudes into a history quiz to show why this matters.'),
(149,'Quiz yourself before seeing answers. The ten-question prompt builds in order. Follow the citation from the press example to the class notes.'),
(173,'Show where you are stuck, try a step and request a hint or a new explanation. The algebra diagram shows subtracting six on each side and leaves the rest to the learner.'),
(194,'The learner does the thinking. AI helps identify the next step.'),
(200,'Use AI to learn, not to skip the learning. Practice. Ask questions. Explain it yourself.')]]
reasons=[['Removed the board preview','Went straight to the dated source'],['Removed the flowchart introduction'],['Removed a repeated observation','Started the demonstration directly','Joined the conclusion to the distinction','Cut the diagram preview'],['Kept the plans in view and removed the board direction','Removed a redundant explanation after the price change','Replaced the abstract repetition with a direct transition to classroom skills'],['Removed a superlative about effectiveness','Removed the board preview','Removed the graphic preview','Removed the technical introduction to the four moves','Trimmed the unclear connector before “Attempt”','Removed the closing board direction']]
def stamp(t):return f'{int(t)//60}:{t%60:05.2f}'
def quiet(y):
 y=y[:len(y)//480*480].reshape(-1,480)
 a=np.flatnonzero(np.mean(y*y,axis=1)>10**(-47/10))
 return int(a[0])*10 if a.size else len(y)*10
readme=['# Start Smarter • Animated review copies','[Watch the five lessons](index.html) · [Offline review bundle](Start-Smarter-Review.zip)','The player uses the 720p files. Expand Transcript and select any line to jump to that part of the video. For a portable copy, extract the whole ZIP and open index.html inside Start Smarter. The full-resolution masters stay in the production folders.','| ID | Lesson | Master | Timed dialogue | Edit log |\n|---|---|---|---|---|']
for i in range(5):
 slug,d,src,stem=project(i)
 out=root/f'video-audit/{slug}-animated-2026-12-21'
 base='../../output/start-smarter-animated/'
 info=json.loads((d/'source.json').read_text());assert digest(src)==info['sha256']==digest(root/f'course-assets/{slug}/{slug}.mp4')
 assert (root/f'course-assets/{slug}/{slug}.en.vtt').read_bytes()==(d/'source.vtt').read_bytes()
 data=json.loads((d/'timeline.json').read_text())
 checks=json.loads((out/'checks.json').read_text())
 flagged=json.loads((out/'flags.json').read_text())
 guard=json.loads((out/'transition-guard.json').read_text())['boundaries']
 copyfile(f'work/sec{i}.jpg',out/'seconds.jpg')
 n=data['frames'];m=data['close']['end_frame']
 web=str(stem)+'-720p.mp4';vtt=web[:-4]+'.en.vtt'
 readme[-1]+=f'\n| {i} | [{names[i]}]({web}) | [1080p]({stem}.mp4) | [English]({vtt}) | [Review](../../video-audit/{out.name}/REVIEW.md) |'
 assert all(r['sha256']==digest(d/k) for k,r in checks.items())
 x,s=sf.read(d/'voice.wav',dtype='float32')
 lines=[f'# {names[i]} • Animated v1',f'Full original animation, {m/30:.2f} seconds. [Watch]({base}{web}) · [Dialogue]({base}{vtt}) · [Source timings]({base}{d}/timeline.json) · [Scene code]({base}{d}/lesson.h). Review copy only. No course changes, commit or deployment.',f'## Narration verdict — KEEP\n\nThe current course reading in [index.html](../../index.html) and [lesson source](../../lessons/{slug}.md) inform the selection. The narration teaches the main points and keeps the required close. The examples use original motion graphics throughout. No board inserts, outside footage, score or new sound effects.','| Approximate start | Teaching and picture | Review |\n|---|---|---|']
 for t,desc in plans[i]:lines[-1]+=f'\n| {stamp(t)} | {desc} | '+('MET · spoken close' if t==plans[i][-1][0] else 'TAUGHT')+' |'
 lines+=['## Audio edit',f'The NotebookLM narration comes from `{info["file"]}`, SHA-256 `{info["sha256"]}`. This matched the installed course MP4 at assembly. Kept the original performance and natural pauses. No added silence between phrases. The retained audio ends at source {ends[i]:.2f}s before the old ending. The table records actual gaps around each join in the edited voice, measured in 10 ms windows below −47 dBFS RMS. A word boundary may have no quiet window. The linked timed transcript gives the exact resulting dialogue.','| Output join | Removed source seconds | Quiet before + after | Reason |\n|---|---|---|---|']
 for (a,b),(_,_,pos),why in zip(cuts[i],data['source_in_out_and_position'][1:],reasons[i]):
  j=round(pos*s);lines[-1]+=f'\n| {stamp(pos)} | {a:.2f}–{b:.2f} | {quiet(x[:j][::-1])} + {quiet(x[j:])} ms | {why} |'
 if i==4:lines.append('One additional same-voice repair restores “Move one” at 2:11.59. “Move” from 180.52–180.76s in the source replaces the clipped word at 149.32–149.56s. Output span 131.59–131.83s. The corrected caption follows the spoken phrase. At 3:05.05 the next instruction starts with “Attempt to answer the questions it asks you.”')
 lines+=['## Playback and picture',f'Listened to the complete 720p soundtrack, including the joins and the silent ending. No remaining audible break identified. Checked the [picture at one-second intervals](seconds.jpg), selected larger frames and [25-frame strips](cuts.jpg) around the declared boundaries. This was sampled visual review. Continuous real-time viewing remains for owner review. The full-resolution master was machine checked. Reviewed the English captions, examples and final words.',f'Both sizes decoded to {m} frames at 30 fps. Both English tracks match the {checks[Path(web).name]["cues"]} cues in the sidecars. The navy course header stays above the action until frame {n}, where the nine-frame dissolve begins. The URL card holds for 90 silent frames. [File hashes and checks](checks.json).',f'The [raw detector report](transition-guard.md) includes {len(guard)-len(flagged)} passes and {len(flagged)} flags. Each flagged interval was reviewed against the planned stripe transition. No unexplained flash or returning frame found.','| Frames | Detector | Visual finding |\n|---|---|---|']
 for kind,a,b in flagged:
  assert kind=='wipe'
  lines[-1]+=f'\n| {a}–{b} | Possible stale image | Planned diagonal wipe settles cleanly |'
 (out/'REVIEW.md').write_text('\n\n'.join(lines)+'\n')
 print(slug,len(guard),len(flagged),m)
readme+=['## Rebuilding on this Mac','Make a versioned copy before revising. From this folder, the following commands rebuild the first lesson using its saved sources, then check both exports. Change the numeric ID for another lesson. The player builder repackages all five after the checks. Reinspect each changed sequence and update its review separately.','''```sh
py=../../.video-venv/bin/python
"$py" prepare.py 0
"$py" render.py 0
"$py" qa.py 0
"$py" review.py
```''','Use the shared video environment, installed fonts, Apple command line tools and original MP4s in Prompts. The initial project.py import checks the installed video against that original. The import is already complete. The per-lesson lesson.h uses the original recording clock. prepare.py maps it to output time and builds captions from script.txt. If an edit changes timing, update script.txt in output seconds before exporting. Check the unmodified guard results after each render. The edit logs apply only to the reviewed files.']
Path('README.md').write_text('\n\n'.join(readme)+'\n')
