from project import *
from prepare import write_script
import zipfile
def read(p):return json.loads(p.read_text())
def clock(t):return '%d:%02d'%divmod(int(t+.5),60)
notes=['Two cameras frame the same sandwich. A hurried shot comes out blurry. Light, framing and a steady hand improve the second shot. The study prompt and checklist apply the same idea to AI. The questions retain their original order.', 'A bicycle and an ice skate share the same balance skill. School, work and daily life show where practice carries over. The caption at 0:12 now reads “abandoned.”', 'The study diagram builds 15 participants and 18 measurements, then isolates one result that might have occurred by chance. The two sides of the equation remain visible as the voice compares them. The headlines are presented as claims under examination.', 'The opening sentence moves between essays. The homework example highlights what an uploaded photo can reveal. The closing comparison separates deleting a chat from changing exposed credentials. Fixed “created” and “prohibited” in captions.', 'The example keeps the two hypothetical uses of AI separate from the attributed reporting and the company’s response. A single spoken word was repaired from this same take. Captions now say “predict,” “continued” and “determined.”', 'Maya’s unfinished thought gives way to a silent waveform. An invitation to finish reveals the issue with the third example. Students have time to think of a way to credit her. A sentence break separates the role of AI from what people need.', 'A route goes around a wall. The career and practice grids preserve all four spoken locations. A school production connects the examples. Corrected a caption that reversed the meaning of “isn’t a magic gift.”', 'Replay the blocked play to find a new opening. The feedback example turns vague criticism into a useful question. The last example makes a new control appear in an otherwise familiar interface. Removed a duplicate fragment in the caption about narrowing a feed.', 'Basketball practice leads to a career decision. A teacher, an electrician and a graphic designer illustrate how tasks in the same job can change differently. Four moves give students a place to start.']
points=['0:00 Interface and the shift to practical work|0:19 Same tool and two outcomes|0:28 Identical phones, rushed photo and deliberate framing|1:05 Set the goal, read and verify|1:20 Shared introduction and all three guiding questions|1:34 Work with AI and multiply your thinking', '0:00 Balance on a bicycle|0:15 Transfer to skating|0:26 Practice builds the skill|0:36 Thinking, collaboration, creativity and curiosity|0:49 Transfer to school, work and daily life|1:01 Choices, questions and judgment|1:12 Shared introduction and three questions|1:29 The skills stay with you', '0:00 Viral headlines and chocolate|0:35 Two first reactions|1:05 Bohannon and the invented institute|1:24 Eighteen measurements for fifteen people and a chance result|1:46 Asking who and how, allowing uncertainty|2:20 Knowledge and critical thinking together|2:54 Practice identifying the question, evidence, assumptions and alternatives|3:26 Decide what to trust', '0:00 College essay and ownership|0:23 School rules, learning and unacceptable use|1:03 Document the process and explain AI’s role|1:33 Privacy and limited context|1:59 Three sharing levels|2:25 Uploads and the homework photo|2:56 History and retention|3:28 Change exposed credentials|3:39 Own the work and guard the details', '0:00 Ethics and responsibility|0:30 The business model and potential harm|0:52 Activity records and two hypothetical uses|1:36 Reported decisions on both systems|2:10 The company’s response|2:27 Consider those affected, explain, build in protection and own the outcome|3:09 People make the call', '0:00 The interruption|0:18 Notice the shift and invite Maya back in|0:33 Example three and the assignment|0:48 Standing out, trust and human connection|1:21 Listen and follow up|1:33 Notice what has changed|1:44 Give specific credit|1:51 Challenge the idea calmly and propose another example|2:03 Practice giving Maya credit|2:09 Listen and communicate clearly', '0:00 Question the obvious approach|0:20 Simpler computers as a new angle|0:52 Creativity is a habit|1:00 Four fields and four different solutions|1:44 Human direction after the first AI answer|2:06 Generate, reverse an assumption, connect and step away|2:58 Use judgment to choose', '0:00 Defended play and replay|0:24 Interest and lifelong learning|0:35 Check persuasive claims and explore everyday systems|1:08 Ask questions about feedback|1:26 Explore and learn as you live|1:47 Choose relevant changes|2:04 Regular use, occasional checks, a reliable source and other people|2:55 Keep asking questions', '0:00 Practice and joining a league|0:29 Careers are collections of tasks|0:45 Teaching|1:02 Electrical work|1:17 Graphic design|1:33 Transferable skills and exploring possibilities|1:54 Learn from people working in the field|2:07 Develop depth|2:21 Make something real and keep proof|2:33 Take responsibility|2:45 Judgment, learning and action']
def record(i):
 slug,d,src,stem=project(i)
 out=audit_dir(i)
 orig=read(d/'source.json')
 assert digest(src)==orig['sha256'] and digest(d/'source.vtt')==orig['vtt']
 timeline=read(d/'timeline.json')
 checks=read(out/'checks.json')
 web=Path(str(stem)+'-720p.mp4')
 master=stem.with_suffix('.mp4')
 for p in [web,master]:
  row=checks[p.name]
  assert digest(p)==row['sha256'] and digest(p.with_suffix('.en.vtt'))==row['vtt']
  assert row['frames']==timeline['close']['end_frame']
 sub=web.with_suffix('.en.vtt')
 assert sub.read_bytes()==master.with_suffix('.en.vtt').read_bytes()
 items=list(cues(sub))
 assert len(items)==row['cues'] and max(map(len,sub.read_text().splitlines()))<=42
 prev=0
 for a,b,s in items:
  assert a>=prev and b-a>=.98999 and len(s)<=24*(b-a)+.001,(slug,a,b,s)
  prev=b
 assert prev<=timeline['frames']/30
 write_script(d,stem)
 starts=list(map(float,re.search(r'starts=\{([^}]+)',(d/'lesson.h').read_text())[1].split(',')))
 scenes=[dict(scene=j,start=t,end=u,cue_numbers=[k for k,(a,b,s) in enumerate(items,1) if a<u and b>t]) for j,(t,u) in enumerate(zip(starts,starts[1:]+[timeline['frames']/30]))]
 code=(d/'lesson.h').read_text()
 for j,scene in enumerate(scenes):
  scene["animation"]=code.split('case '+str(j)+':{',1)[1].split('}break;')[0]
  scene["narration"]=[items[v-1][2] for v in scene["cue_numbers"]]
 timeline['wipes']=list(map(float,re.search(r'wipes=\{([^}]+)',code)[1].split(',')))
 if i==4:timeline['word_patch']=dict(word='predict',donor=[68.44,68.925],target=[106.0689375,106.4450625],atempo=1.32)
 (d/'edit-manifest.json').write_text(json.dumps(dict(source=orig,timeline=timeline,art='lesson.h',captions=sub.name,scenes=scenes),indent=2))
 guard=read(out/'transition-guard.json')
 assert guard['decoded_frames']==row['frames']
 flags=read(out/'flags.json')
 assert all(k=='wipe' for k,a,b in flags)
 verdicts='\n'.join(f'- Frames {a}–{b} · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.' for k,a,b in flags)
 holds=read(out/'motion.json')['low_motion_over_6s']
 holdtext=' '.join(f'The low-motion interval from {a} to {b} seconds keeps the material visible during the explanation.' for a,b in holds)
 seconds=row['duration']
 base='../../output/build-your-skills-animated/'
 teaching='\n'.join('- '+q+' · '+('RICH' if j in (0,2) else 'TAUGHT') for j,q in enumerate(points[i].split('|')))
 sound='The spoken performance runs continuously.' if i!=4 else 'The recorded word at 1:46 sounded like “premicked.” The corrected word “predict” comes from 68.440–68.925 seconds of this same narrator. The replacement runs from 106.069 to 106.445 seconds. Its pace was matched and the joins were checked in context. No other timing changes.'
 (out/'REVIEW.md').write_text(f"""# {names[i]} · v1 review

[Watch the web copy]({base}{web}) · [1080p master]({base}{master}) · [English captions]({base}{sub}) · [Scene map]({base}{d}/edit-manifest.json)

{clock(seconds)} · {len(items)} caption cues · {len(scenes)} scenes. For review only. The course still uses the original video.

{notes[i]}

## Narration review

KEEP for this review cut. The closing lines and lesson examples are retained. The [spoken script]({base}{d}/script.txt) includes cue times. The original animation follows the current course lesson and the existing performance.

{teaching}

## Sound and timing

{sound} The source was {orig['file']} from {orig['revision']} with SHA-256 {orig['sha256']}. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record]({base}{d}/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.8×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the {len(guard['boundaries'])} boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. {holdtext}

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

## Production record

The lesson source, review output and production commands are linked in [the project guide]({base}README.md). Technical checks covered both resolutions and caption files. No unresolved joins. Course publication requires separate approval.

### Detector findings

{verdicts or 'No flagged transitions.'}
""")
 print(slug,clock(seconds),len(items),len(scenes))
 return f'| {names[i]} | {clock(seconds)} | [Watch]({web}) | [Master]({master}) | [Transcript]({d}/script.txt) | [Notes](../../video-audit/{out.name}/REVIEW.md) |',seconds,len(items),len(scenes)
rows,seconds,counts,scenes=zip(*(record(i) for i in range(9)))
with zipfile.ZipFile('Build-Your-Skills-Review.zip') as z:
 assert not z.testzip()
 for p in z.namelist():
  assert z.read(p)==Path(p.split('/',1)[1]).read_bytes()
print(clock(sum(seconds)),sum(counts),sum(scenes),'Archive and hashes verified')
Path('README.md').write_text(f"""# Build Your Skills · animated lessons

[Play all nine videos](index.html) · [Watch the short preview](Build-Your-Skills-Preview.mp4) · [Portable review package](Build-Your-Skills-Review.zip)

**Review copies** · {clock(sum(seconds))} total · {sum(counts)} timed captions. Includes the Work With AI opener, the Build Your Skills opener and all seven skills lessons. The course still serves its existing videos.

In Where’s the Line? the original voice supplies a corrected “predict” at 1:46. All nine tracks use the existing NotebookLM narration without added music.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
"""+'\n'.join(rows)+"""

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all nine videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at aa45968f by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 8 for the others. Each lesson.h contains the drawing and timing instructions.

    python prepare.py 0
    python render.py 0
    python qa.py 0
    python check_motion.py 0

Review the new audio, samples and flagged transitions before updating review notes. Then rebuild the preview and review package and check playback.

    python sampler.py
    python review.py
    node verify-player.cjs

The records.py script contains the v1 findings. Revise those findings after reviewing any changed renders before regenerating records. Review files do not install videos into the course.
""")
