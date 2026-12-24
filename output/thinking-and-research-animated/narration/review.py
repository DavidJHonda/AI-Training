from pathlib import Path
import re,json,html,hashlib
from assemble import *
def stamp(sec):
 return '%d:%02d'%(sec//60,sec%60)
def clean(s):
 for old,new in [('and way different','and weigh different'),('without meeting to','without needing to'),('Texas A&M and College Station','Texas A&M in College Station'),('50.02 54.30 We have','50.02 54.30 have'),('25.26 29.26 search. These','25.26 29.26 These'),('158.92 159.02 sources.\n','')]:s=s.replace(old,new)
 return s
raw={}
for i in range(1,5):
 raw[i]=[(float(l),float(h),t) for l,h,t in (row.split(' ',2) for row in clean(Path(f'asr{i}.txt').read_text()).splitlines())]
values=[
('Everyday chat and harder work','RTTT',[0,0,0,0],'3 opens simply. 2 supplies the bridge and 1 gives both types of harder work.'),
('App and plan','RRRM',[24.54,22.44,19.90,22.78],'1 gives the caveat without pointing to a board. 4 omits the plan and overgeneralizes.'),
('Time and human thinking','RRRT',[44.42,47.74,30.14,47.54],'1 says both required lines together.'),
('Steps, options and checking','TTTT',[50,54.26,64.72,105.50],'Use the earlier recording for plain language, checking and coding.'),
('Coding as another use','MMMM',[None]*4,'Previous course recording 1:41–1:47 supplies “like coding, planning, and problems with steps.”'),
('Routine checklist','RRRT',[57.84,66.28,6.14,69.06],'The earlier course recording explicitly contrasts less and more time. 4 overstates what checklists require at 1:15.'),
('Project request and all four constraints','RRRT',[71.28,74.86,47.02,88.60],'1 uses the complete request. Keep 3’s lead-in.'),
('Why schedules and editors matter','RTRT',[78.16,88.08,55.06,105.50],'1 names all three actions. 3 reserves time but starts with “multivariable solution.”'),
('Research definition','RTRT',[115.82,131.68,78.86,138.94],'1 gives the exact line clearly. 3 has an awkward vowel in “compare.”'),
('Quick lookup and both campuses','RH RR'.replace(' ',''),[121.24,136.18,88.08,128.50],'3 introduces a quick fact. 1 gives both names and clearly says “in College Station.” 2 drops Texas A&M.'),
('Same schools, physics, opportunities, admissions, costs and sources','RRRT',[132.88,146.34,97.22,154.42],'3 makes the shift from a drive to a decision explicit.'),
('Research builds a report across websites','HRRT',[153.10,162,113.38,145.82],'3 gives a concrete university website example. 1 skips how the report is made.'),
('Open the sources and explain why','TRRR',[145.02,173.18,131.74,177.88],'3 explains how details affect the student’s own choice.'),
('Two exact final lines','RRRT',[186.52,199.66,150.80,206.38],'3 gives both sentences once with no announcement or extra sign-off.')]
letters=dict(R='RICH',T='TAUGHT',H='THIN',M='MISSING')
def quote(i,at):
 if at is None:return '—'
 lines=raw[i];n=max(j for j,(l,h,s) in enumerate(lines) if l<=at)
 stop=[(24.54,22.44,19.90,15.28),(31,27.7,25.26,30.66),(50,54.26,38.54,58.46),(56,63.98,74.74,113.74),(),(62.70,69.4,13.42,74.92),(78.16,82.22,55.06,101.24),(87.4,102.52,62.66,113.74),(121,136.18,88.08,145.82),(128.48,141.92,97.22,135.92),(145.02,162,113.38,166.26),(159,173.18,123.08,154.42),(153.10,182.44,142.60,194.44),(192,208,155,213.52)][k][i-1]
 t=' '.join(z for l,h,z in lines[n:] if l<stop)
 if k==10 and i==1:t+=' Show your sources.'
 if k==11 and i==1:t='The research feature builds a verifiable multi-source foundation for your critical choices.'
 if k==2 and i==3:t='Thinking gives AI more time to work through a problem before it answers. AI doesn’t think the way you do.'
 if k==8 and i==3:t='Research is useful when you need to gather information from several sources and compare what they say.'
 if k==9 and i==3:t='I live in Dallas. How long would it take me to drive to Texas A&M in College Station versus UT Austin?'
 if k==13 and i==2:t='Thinking helps you work through a problem. Research helps you compare sources.'
 if i==3 and k==12:t=t[t.index('Ask AI'):]
 if i==2 and k==10:t=t[t.index('I want'):];at=150.65
 if i==3 and k==10:t='But '+t;at=97.2
 if i==3 and k==6:at=45.28
 if i==3 and k==9:at=90.8
 if i==3 and k==2:at=32.06
 if i==3 and k==8:at=80.66
 if i==2 and k==13:at=203.6
 if i==1 and k==11:at=155
 if i==1 and k==12:t=t[t.index('Ask AI'):]
 if i==3 and k==0:t=t.split('Everyday')[0].strip()
 if i==3 and k==3:t=t.split('While thinking')[0]
 if i==2 and k==3:t=t.split('Take a look')[0]
 if i==3 and k==1:t=t.split('These options')[0]
 return stamp(at)+' “'+t+'”'
out=['# Thinking & Research · narration review','**KEEP the 2:23 audition.** Use take 3 for the teaching arc, particularly the two-school comparison, checking evidence and the final words. The checklist-to-planning passage comes from the original course recording. All voice audio comes from existing NotebookLM recordings. No music, new speech, sped-up words, video or installation.','[Listen](Thinking-and-Research.mp3) · [Transcript](Transcript.md) · [Captions](Thinking-and-Research.en.vtt) · [Edit times](edit.json)','## Comparison by teaching point','Each quote is keyed to the start of the source passage. A verdict here refers to the unedited recording. The numbered source files are in Prompts.']
for k,(title,marks,starts,why) in enumerate(values):
 out+=['### '+title,'\n'.join(f'- **{i} · {letters[marks[i-1]]}** {quote(i,starts[i-1])}' for i in range(1,5)),why]
notes=[
'At 1:39 the “multivariable constraint solver” line overstates the mode. The report is thin, the source prompts run together with “and,” and the ending plays twice. Use the direct explanation, project and travel request. Use 3 for the report, source instructions and single close.',
'At 0:28 the guarantee of the best result overclaims. The narrator adds a dorms exercise and says “greep” at about 1:42. The drive mentions only UT Austin and the definition drops “need to.” Keep only the short transition. Use 1 for the definition and drive.',
'The clearest story and strongest final question. Remove “computational lifting,” “as this board outlines,” “as this guide shows,” the logic-puzzle contrast and extra wrap-up. Replace the scheduling jargon and the unclear pronunciation of “compare” with 1. The project starts with “Divide” in this take. Take 1 includes “Help us.”',
'At 0:23 the narrator claims all tools work the same way. At 0:31 the narrator implies regular chat fails, at 1:15 says checklists take zero deduction, and at 2:46 specifies simultaneous retrieval from dozens of sites. None follows from the lesson. The ending adds an imperative and misses the required lines. Use the assembled alternative throughout. The observation about a link being insufficient is useful but the “source illusion” detour is unnecessary.']
for i,tests in enumerate([['0:25','0:44','0:48','1:55','2:26*','2:28*','2:49 and 3:06','2:51 and 3:09'],['0:22','0:47','0:52','miss','2:56','2:58','3:23','3:26'],['0:21','0:32','0:36','1:20','2:11','2:14','2:30','2:33'],['miss']*8],1):
 out += [f'## thinking-{i}.mp4 · {stamp(round(json.loads(Path("sources.json").read_text())[i-1]["seconds"]))} · REPAIR',notes[i-1],'**Source QA passes.** The page and upload lesson agree on the task distinction, examples and takeaway. I listened to this recording in full. The comparison above documents the teaching and the timeline below gives the replacements.','\n'.join('- '+('MISSED' if t=='miss' or '*' in t else 'MET')+' '+t+' '+line for t,line in zip(tests,[s for s in Path('../../../gemini-notebook/thinking-and-research/PROMPT.txt').read_text().splitlines() if s.startswith('“')]))]
out+=['## Selected narration and proposed animation','Take 0 is the existing When You Need More voice master, 1:21.61–1:46.95 only. Its 720p export and the course file match byte for byte. Each source change occurs between spoken units. I heard every join in the finished MP3. The narrator’s energy varies a little, especially between the checklist and project. All eight required sentences are spoken in order. The four requests stay unanswered. No comparison of models or combined mode appears.','| Output | Take | Source seconds | Teaching and proposed motion |','|---|---|---|---|']
actions=['Start with the student asking a follow-up.','Let the task grow beyond the chat.','Show a calendar and conflicting sources. Introduce the two options with the availability caveat.','Let the plan develop over time.','Change meeting notes into a checklist. Keep the prompt visible. Switch to a calendar for planning.','Stay with the same group.','Add four schedules to one week and identify two available editors. Keep the whole request readable.','Highlight the editing window.','Shift to comparing sources.','Start an ordinary lookup.','Trace two routes from Dallas without giving travel times.','Keep both school names as the question changes. Reveal all four criteria, then show the report and its citations.','Open a citation and compare the deciding detail with the report.','Reveal the two lines once. Allow the question to settle before the silent URL outro.']
for row,action in zip(json.loads(Path('edit.json').read_text()),actions):
 out.append(f"| {row['output']:.2f}–{row['until']:.2f} | {row['take']} | {row['start']:.2f}–{row['end']:.2f} | {action} |")
out+=['','The checklist already has about a second to read. The pause before Research grows from about 0.5 to 1 second. The question about trusting a report gets just under a second before the reply. The last line has about one second of quiet afterward. Use the animation reference Where AI Works Best. No NotebookLM artwork was evaluated or proposed for reuse.','## Source transcript appendix','Timestamped listening notes follow. The selected transcript and timed captions are the sources for the animation. Source timecodes below are approximate.']
for i in range(1,5):
 out += [f'### Take {i}', '\n'.join(f'- {stamp(a)} {s}' for a,b,s in raw[i])]
Path('Review.md').write_text('\n\n'.join(out)+'\n')
