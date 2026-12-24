from project import *
from prepare import write_script
import zipfile
def read(p):return json.loads(p.read_text())
def clock(t):return '%d:%02d'%divmod(round(t),60)
notes=[
 'A moving sailboat explores an old chart. The same uncharted area becomes a sea monster, a clear route or an unexpected island. Repaired the possessive “its,” the verb “hacks” and the sentence about what sailors encountered.',
 'Amodei and Hinton appear by name on the left and right. Each sees opportunities and risks. The second half keeps the columns fixed as five examples shift attention from predictions to personal choices. Removed a duplicated “don’t” from the captions.',
 'Compare a five-legged dog with rabbit ears to the revised illustration. Watch the earliest pages leave the context window. The final sequence separates today’s developer assistance from three proposed future capabilities.',
 'The safety layers light up in order. The phone vignette pauses for the viewer to consider how to respond. The test diagram shows the boundary and the consequence of crossing it. Capitalized Hugging Face in the captions. Checked the account against [OpenAI’s incident report](https://openai.com/index/hugging-face-incident-and-the-road-ahead/).',
 'Follow a protein, a simulated scan, a menu and a flood warning. The protein shapes and scan are conceptual illustrations. The screening scene keeps the doctor responsible for the decision. Sources include [EMBL-EBI](https://www.ebi.ac.uk/pdbe/news/alphafold-database-release-notes) and [the Swedish MASAI trial](https://pubmed.ncbi.nlm.nih.gov/39904652/).',
 'The Hanoi example shows how an incentive can go wrong. Compare the wider road with the one filled with traffic. Captions correct “pest,” “tails,” “tech” and “it excels,” and remove a spurious “Question” after “congestion.”',
 'The layout mockup moves the transcript next to the lesson. The four-step diagram shows a failed check returning to planning. Captions restore “through” and remove a duplicate “you.” At 2:37 the opening of “dissects” was unclear in the recording. The first syllable now uses 120 ms from “digital” at 2:44 in the same take. No timing moved. The repaired phrase was also checked at normal speed.',
 'Illustrative customer reviews sort into categories. A draft mistakes a cable complaint for a battery failure. The exercise asks students to compare their own observations with the AI summary before recommending a fix.',
 'Follow a spreadsheet from local storage to servers and compare the computation behind three lengths of output. The numbers are examples and depend on the model. The four local impacts stay in their narrated positions. Corrected “aisle” and “aisles” in captions. The electricity projection rounds the reference estimate in [Berkeley Lab’s report](https://eta.lbl.gov/publications/united-states-data-center-energy-2025).']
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
 base='../../output/navigate-the-future-animated/'
 (out/'REVIEW.md').write_text(f"""# {names[i]} · v1 review

[Watch the web copy]({base}{web}) · [1080p master]({base}{master}) · [English captions]({base}{sub}) · [Scene map]({base}{d}/edit-manifest.json)

{clock(seconds)} · {len(items)} caption cues · {len(scenes)} scenes. For review only. The course still uses the original video.

{notes[i]}

## Sound and timing

The original voice and narration timing are preserved. The source was {orig['file']} from {orig['revision']} with SHA-256 {orig['sha256']}. The branded close replaces the old tail after speech. It fades in over nine frames and holds for 90 frames without music. See the [timing record]({base}{d}/timeline.json).

## Review evidence

The web narration was reviewed at 1.74×. The section sampler was checked at normal speed. Visual review used [scene samples](film.jpg) and [transition strips](cuts.jpg) covering 12 frames on each side of the {len(guard['boundaries'])} boundaries. Full-frame decoding covered the web copy. This was a sampled visual review, without a continuous real-time viewing. {holdtext}

[Export checks](checks.json) · [Transition report](transition-guard.md) · [Motion samples](motion.json)

### Detector findings

{verdicts or 'No flagged transitions.'}
""")
 print(slug,clock(seconds),len(items),len(scenes))
 return f'| {names[i]} | {clock(seconds)} | [Watch]({web}) | [Master]({master}) | [Transcript]({d}/script.txt) | [Notes](../../video-audit/{out.name}/REVIEW.md) |',seconds,len(items),len(scenes)
rows,seconds,counts,scenes=zip(*(record(i) for i in range(9)))
with zipfile.ZipFile('Navigate-the-Future-Review.zip') as z:
 assert not z.testzip()
 for p in z.namelist():
  assert z.read(p)==Path(p.split('/',1)[1]).read_bytes()
print(clock(sum(seconds)),sum(counts),sum(scenes),'Archive and hashes verified')
Path('README.md').write_text(f"""# Navigate the Future · animated lessons

[Play all nine videos](index.html) · [Watch the 1:46 preview](Navigate-the-Future-Preview.mp4) · [Portable review package](Navigate-the-Future-Review.zip)

**Review copies** · {clock(sum(seconds))} total · {sum(counts)} timed captions. Includes the opener and eight lessons. The course still serves its existing videos.

Open index.html in a browser. Select a lesson, turn on captions or open the transcript and choose a line to jump to that point. The next lesson plays automatically. To review on another computer, extract the ZIP first and keep the folders together.

| Lesson | Time | 720p | 1080p | Dialogue | Review |
|---|---:|---|---|---|---|
"""+'\n'.join(rows)+"""

## Production notes

Each video keeps the original narration and pairs it with new animated examples, the course title bar and a quiet URL end card. The MP4s use H.264 at 30 fps with AAC audio, selectable English captions and matching WebVTT files. The review player includes the transcript data so it works from disk.

The v1 review package passed a local Chrome playback test at widths of 1366, 390 and 320 pixels. Checks covered all nine videos, captions, transcript seeking and automatic advancement. Narrow windows simulate phone layouts. See individual review notes for caption edits, transition findings and listening checks.

## Rebuilding on the production Mac

Work in a copy to protect the reviewed exports and audit records. Use this directory as the working directory, activate the repository’s .video-venv and make the Node canvas and Playwright dependencies available. The source MP4s and VTTs were snapshotted at a5e127ef by project.py. Check hashes in each source.json before rebuilding. Keep the snapshots if the live course changes. The words.json files are speech alignment references.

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
