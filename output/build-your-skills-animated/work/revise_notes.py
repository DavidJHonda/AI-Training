from pathlib import Path
p=Path('records.py')
s=p.read_text()
notes=[
"Two cameras frame the same sandwich. A hurried shot comes out blurry. Light, framing and a steady hand improve the second shot. The study prompt and checklist apply the same idea to AI. The questions retain their original order.",
"A bicycle and an ice skate share the same balance skill. School, work and daily life show where practice carries over. The caption at 0:12 now reads “abandoned.”",
"The study diagram builds 15 participants and 18 measurements, then isolates one result that might have occurred by chance. The two sides of the equation remain visible as the voice compares them. The headlines are presented as claims under examination.",
"The opening sentence moves between essays. The homework example highlights what an uploaded photo can reveal. The closing comparison separates deleting a chat from changing exposed credentials. Fixed “created” and “prohibited” in captions.",
"The example keeps the two hypothetical uses of AI separate from the attributed reporting and the company’s response. A single spoken word was repaired from this same take. Captions now say “predict,” “continued” and “determined.”",
"Maya’s unfinished thought gives way to a silent waveform. An invitation to finish reveals the issue with the third example. Students have time to think of a way to credit her. A sentence break separates the role of AI from what people need.",
"A route goes around a wall. The career and practice grids preserve all four spoken locations. A school production connects the examples. Corrected a caption that reversed the meaning of “isn’t a magic gift.”",
"Replay the blocked play to find a new opening. The feedback example turns vague criticism into a useful question. The last example makes a new control appear in an otherwise familiar interface. Removed a duplicate fragment in the caption about narrowing a feed.",
"Basketball practice leads to a career decision. A teacher, an electrician and a graphic designer illustrate how tasks in the same job can change differently. Four moves give students a place to start."]
points=[
"0:00 Interface and the shift to practical work|0:19 Same tool and two outcomes|0:28 Identical phones, rushed photo and deliberate framing|1:05 Set the goal, read and verify|1:20 Shared introduction and all three guiding questions|1:34 Work with AI and multiply your thinking",
"0:00 Balance on a bicycle|0:15 Transfer to skating|0:26 Practice builds the skill|0:36 Thinking, collaboration, creativity and curiosity|0:49 Transfer to school, work and daily life|1:01 Choices, questions and judgment|1:12 Shared introduction and three questions|1:29 The skills stay with you",
"0:00 Viral headlines and chocolate|0:35 Two first reactions|1:05 Bohannon and the invented institute|1:24 Eighteen measurements for fifteen people and a chance result|1:46 Asking who and how, allowing uncertainty|2:20 Knowledge and critical thinking together|2:54 Practice identifying the question, evidence, assumptions and alternatives|3:26 Decide what to trust",
"0:00 College essay and ownership|0:23 School rules, learning and unacceptable use|1:03 Document the process and explain AI’s role|1:33 Privacy and limited context|1:59 Three sharing levels|2:25 Uploads and the homework photo|2:56 History and retention|3:28 Change exposed credentials|3:39 Own the work and guard the details",
"0:00 Ethics and responsibility|0:30 The business model and potential harm|0:52 Activity records and two hypothetical uses|1:36 Reported decisions on both systems|2:10 The company’s response|2:27 Consider those affected, explain, build in protection and own the outcome|3:09 People make the call",
"0:00 The interruption|0:18 Notice the shift and invite Maya back in|0:33 Example three and the assignment|0:48 Standing out, trust and human connection|1:21 Listen and follow up|1:33 Notice what has changed|1:44 Give specific credit|1:51 Challenge the idea calmly and propose another example|2:03 Practice giving Maya credit|2:09 Listen and communicate clearly",
"0:00 Question the obvious approach|0:20 Simpler computers as a new angle|0:52 Creativity is a habit|1:00 Four fields and four different solutions|1:44 Human direction after the first AI answer|2:06 Generate, reverse an assumption, connect and step away|2:58 Use judgment to choose",
"0:00 Defended play and replay|0:24 Interest and lifelong learning|0:35 Check persuasive claims and explore everyday systems|1:08 Ask questions about feedback|1:26 Explore and learn as you live|1:47 Choose relevant changes|2:04 Regular use, occasional checks, a reliable source and other people|2:55 Keep asking questions",
"0:00 Practice and joining a league|0:29 Careers are collections of tasks|0:45 Teaching|1:02 Electrical work|1:17 Graphic design|1:33 Transferable skills and exploring possibilities|1:54 Learn from people working in the field|2:07 Develop depth|2:21 Make something real and keep proof|2:33 Take responsibility|2:45 Judgment, learning and action"]
s=s[:s.index('notes=[')]+'notes='+repr(notes)+'\npoints='+repr(points)+'\n'+s[s.index('def record'):]
s=s.replace('divmod(round(t),60)','divmod(int(t+.5),60)').replace('Avoid-Traps','Build-Your-Skills').replace('avoid-traps-animated','build-your-skills-animated').replace('Avoid Traps','Build Your Skills').replace('all eight','all nine').replace('1 through 7','1 through 8').replace('1.74×','1.8×').replace('Includes the opener and seven lessons.', 'Includes the Work With AI opener, the Build Your Skills opener and all seven skills lessons.').replace('1:36 preview','short preview')
s=s[:s.index('**Content note**')]+'In Where’s the Line? the original voice supplies a corrected “predict” at 1:46. All nine tracks use the existing NotebookLM narration without added music.\n\n'+s[s.index('Open index.html'):]
s=s.replace(' (d/\'edit-manifest.json\').write_text',''' code=(d/'lesson.h').read_text()
 for j,scene in enumerate(scenes):
  scene["animation"]=code.split('case '+str(j)+':{',1)[1].split('}break;')[0]
  scene["narration"]=[items[v-1][2] for v in scene["cue_numbers"]]
 timeline['wipes']=list(map(float,re.search(r'wipes=\\{([^}]+)',code)[1].split(',')))
 if i==4:timeline['word_patch']=dict(word='predict',donor=[68.44,68.925],target=[106.0689375,106.4450625],atempo=1.32)
 (d/'edit-manifest.json').write_text''')
s=s.replace(' (out/\'REVIEW.md\').write_text',''' teaching='\\n'.join('- '+q+' · '+('RICH' if j in (0,2) else 'TAUGHT') for j,q in enumerate(points[i].split('|')))
 sound='The spoken performance runs continuously.' if i!=4 else 'The recorded word at 1:46 sounded like “premicked.” The corrected word “predict” comes from 68.440–68.925 seconds of this same narrator. The replacement runs from 106.069 to 106.445 seconds. Its pace was matched and the joins were checked in context. No other timing changes.'
 (out/'REVIEW.md').write_text''')
s=s.replace('Keep the existing spoken performance as one continuous take.', '{sound}').replace('## Sound and timing','''## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script]({base}{d}/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

{teaching}

## Sound and timing''')
s=s.replace('### Detector findings','''## Production record

The lesson source, review output and production commands are linked in [the project guide]({base}README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings''')
p.write_text(s)
