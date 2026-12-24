from project import *
from prepare import write_script
import zipfile
def read(p):return json.loads(p.read_text())
def clock(t):return '%d:%02d'%divmod(round(t),60)
notes=[
 'Compare a strong calculus answer with an elementary arithmetic slip. Lift the hood on the machine and introduce the three questions that guide the section.',
 'Two fair flips make four outcomes. The first heads rules out both pairs starting with tails, leaving one favorable outcome in two. Captions capitalize the names in the dog example.',
 'Use two basketball attempts to introduce the training loop. Compare cloud with jelly, then adjust the weights. Captions restore the last spoken word “Repeat” and the outro waits until it finishes.',
 'Split unbelievable into the three chunks from the course and show their IDs. The address, leading spaces and eight web address tokens follow the lesson. The new mix fades out after math to remove the repeated sound in the old tail.',
 'Carry the same six ratings for Coke and Pepsi into the new citrus column. The table holds while the ratings appear individually. The scores are the classroom example from the page.',
 'Trace the change from light as brightness to light as weight. Connect “it” back to “cat” and add position numbers for the two word orders. The pause lets viewers read the whole sentence.',
 'Follow the horse sentence on repeated readings and then update the two selected vector values for “it” through the layers. At 0:22 the original performance sounded like “did the horse raced.” The edit softens the extra final consonant and carries the s sound through the gap, matching “did the horse race” on the page. This passage was checked at normal speed.',
 'Plot the three cities, then compare the two mystery drinks with their neighbors. The context animation moves “it” near “cat” while keeping them separate. Captions restore a missing Pepsi and correct possessives.',
 'Animate the change in the question mark vector, compare two uses of “and” and build the reply one token at a time. Captions restore the repeated token “You” and correct dog names.',
 'Show five draws from one distribution and compare all three temperature settings. Spot has a starting probability of 22%, low-temperature probability of 36% and high-temperature probability of 16%. Captions correct “100 tries.”']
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
 (d/'edit-manifest.json').write_text(json.dumps(dict(source=orig,timeline=timeline,art='lesson.h',captions=sub.name,scenes=scenes),indent=2))
 guard=read(out/'transition-guard.json')
 assert guard['decoded_frames']==row['frames']
 flags=read(out/'flags.json')
 assert all(k=='wipe' for k,a,b in flags)
 verdicts='\n'.join(f'- Frames {a}–{b} · keep the intentional color wipe. The scene changes under the wipe and the header stays fixed.' for k,a,b in flags)
 holds=read(out/'motion.json')['low_motion_over_6s']
 holdtext=' '.join(f'The low-motion interval from {a} to {b} seconds holds the diagram for the explanation.' for a,b in holds)
 seconds=row['duration']
 base='../../output/understand-ai-animated/'
 (out/'REVIEW.md').write_text(f"""# {names[i]} · v1 review

[Watch the web copy]({base}{web}) · [1080p master]({base}{master}) · [English captions]({base}{sub}) · [Scene map]({base}{d}/edit-manifest.json)

{clock(seconds)} · {len(items)} caption cues · {len(scenes)} scenes. For review only. The course still uses the original video.

{notes[i]}

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was {orig['file']} from {orig['revision']} with SHA-256 {orig['sha256']}. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record]({base}{d}/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.73× to 1.76×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the {len(guard['boundaries'])} boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. {holdtext}

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

{verdicts or 'No flagged transitions.'}
""")
 print(slug,clock(seconds),len(items),len(scenes))
 return f'| {names[i]} | {clock(seconds)} | [Watch]({web}) | [Master]({master}) | [Transcript]({d}/script.txt) | [Notes](../../video-audit/{out.name}/REVIEW.md) |',seconds,len(items),len(scenes)
rows,seconds,counts,scenes=zip(*(record(i) for i in range(10)))
with zipfile.ZipFile('Understand-AI-Review.zip') as z:
 assert not z.testzip()
 for p in z.namelist():
  assert z.read(p)==Path(p.split('/',1)[1]).read_bytes()
print(clock(sum(seconds)),sum(counts),sum(scenes),'Archive and hashes verified')
Path('README.md').write_text(f"""# Understand AI · animated lessons

[Play all ten videos](index.html) · [Watch the 1:49 preview](Understand-AI-Preview.mp4) · [Portable review package](Understand-AI-Review.zip)

**Review copies** · {clock(sum(seconds))} total · {sum(counts)} timed captions. Includes the opener and nine lessons. The course still serves its existing videos.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
"""+'\n'.join(rows)+"""

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all ten videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 9 for the others. Each lesson.h contains the drawing and timing instructions.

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
