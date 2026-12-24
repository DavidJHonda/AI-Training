from project import *
from prepare import write_script
import zipfile
def read(p):return json.loads(p.read_text())
def clock(t):return '%d:%02d'%divmod(round(t),60)
notes=[
 'Watch the channel between breaking waves and the direction of flow. The animation is an analogy for recognizing recurring failure patterns. At 1:09 the source contained an extra syllable after “trained.” That syllable was faded out without moving the rest of the voice track. Captions also correct “hallucinates.”',
 'Test the fictional music study, follow its claims to a search result and distinguish an unverified claim from a disproven one. The caption at 0:25 now waits for the spoken reveal. At 2:30 the caption reads “isn’t proof” in place of the misheard “is improved.” The 2024–26 comparison is scoped to the study from the reading.',
 'Compare advice from a teacher, parent and friend. Watch what happens when only the teacher perspective is available. The ten founders example flags a pattern while leaving the cause open. Corrected “three hours rule” in the captions.',
 'Follow the selected passage from a 200-page rulebook into the context window. Compare the example league’s five-foul season limit with its six-foul tournament exception. Three uses of “files” or “file” in the captions were corrected to “fouls” or “foul.”',
 'Compare dinner-table advice with a chat about choosing Michigan or Indiana. A pair of pennants and a place setting keep the choice in view without a presenter. The second half contrasts knowing a student with processing the information they provided.',
 'Follow the Gatsby draft from empty praise to a question about the writer’s claim. Compare reviewer preferences and apply three ways to ask for better feedback. Corrected “sycophantic,” removed a spurious word and adjusted punctuation.',
 'The third lunch tray makes the difference between words and practical support visible. At 1:59 the existing suicide content warning leads into restrained, text-only coverage of Sophie’s story. Reading holds give viewers time to take in the safety instructions. Captions restore Jess and the repeated name Sophie. The US crisis contacts were checked against [NIMH](https://www.nimh.nih.gov/health/topics/suicide-prevention) and [SAMHSA](https://www.samhsa.gov/mental-health/988/faqs).',
 'Trace a supposed school closure to the school’s own announcements. The final reporting sequence uses text only. Corrected “feed” and the name NCMEC in captions. The reporting guidance was checked against [Take It Down](https://takeitdown.ncmec.org/) and [CyberTipline](https://www.missingkids.org/gethelpnow/cybertipline).']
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
 holdtext=' '.join(f'The low-motion interval from {a} to {b} seconds keeps the material visible during the explanation.' for a,b in holds)
 seconds=row['duration']
 base='../../output/avoid-traps-animated/'
 (out/'REVIEW.md').write_text(f"""# {names[i]} · v1 review

[Watch the web copy]({base}{web}) · [1080p master]({base}{master}) · [English captions]({base}{sub}) · [Scene map]({base}{d}/edit-manifest.json)

{clock(seconds)} · {len(items)} caption cues · {len(scenes)} scenes. For review only. The course still uses the original video.

{notes[i]}

## Sound and timing

Keep the existing spoken performance as one continuous take. The source was {orig['file']} from {orig['revision']} with SHA-256 {orig['sha256']}. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record]({base}{d}/timeline.json).

## Review evidence

The encoded web narration was auditioned at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the {len(guard['boundaries'])} boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. {holdtext}

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

{verdicts or 'No flagged transitions.'}
""")
 print(slug,clock(seconds),len(items),len(scenes))
 return f'| {names[i]} | {clock(seconds)} | [Watch]({web}) | [Master]({master}) | [Transcript]({d}/script.txt) | [Notes](../../video-audit/{out.name}/REVIEW.md) |',seconds,len(items),len(scenes)
rows,seconds,counts,scenes=zip(*(record(i) for i in range(8)))
with zipfile.ZipFile('Avoid-Traps-Review.zip') as z:
 assert not z.testzip()
 for p in z.namelist():
  assert z.read(p)==Path(p.split('/',1)[1]).read_bytes()
print(clock(sum(seconds)),sum(counts),sum(scenes),'Archive and hashes verified')
Path('README.md').write_text(f"""# Avoid Traps · animated lessons

[Play all eight videos](index.html) · [Watch the 1:36 preview](Avoid-Traps-Preview.mp4) · [Portable review package](Avoid-Traps-Review.zip)

**Review copies** · {clock(sum(seconds))} total · {sum(counts)} timed captions. Includes the opener and seven lessons. The course still serves its existing videos.

**Content note** · Support Trap includes a discussion of suicide beginning at 1:59. Fake Trap ends with text-only guidance on reporting explicit images of minors. The short preview avoids those passages.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
"""+'\n'.join(rows)+"""

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all eight videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

For the opener (index 0) run these commands in order, substituting 1 through 7 for the others. Each lesson.h contains the drawing and timing instructions.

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
