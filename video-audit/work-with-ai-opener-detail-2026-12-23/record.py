import json,hashlib,subprocess as sp,re
from pathlib import Path
A=Path(__file__).resolve().parent
E=Path('output/editorial-review');W=E/'work-with-ai';X=W/'opener-connection'
commit=sp.check_output(['git','rev-parse','HEAD']).decode().strip()
assert commit.startswith('6d489ed9')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
film=Path('course-assets/work-with-ai-opener/work-with-ai-opener.mp4')
for suffix in ('.mp4','.en.vtt'):
 f=film.with_suffix(suffix)
 assert sha(f)==sha(X/f.name)==sha(Path('course-dist')/f)
 assert f.read_bytes()==sp.check_output(['git','show','HEAD:'+str(f)])
page=E/'index.html'
text=page.read_text()
raw=text.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw)
d=data['films'][7];assert d['i']==8 and d['vtt']==film.with_suffix('.en.vtt').read_text()
d.update(localRelease=commit,installed='../../'+str(film))
text=text.replace(raw,json.dumps(data,ensure_ascii=False).replace('</','<\\/'),1)
for src,dest in [
 ("d.detail?'Published cut · English captions'", "d.localRelease?'Shipped locally · English captions':d.detail?'Published cut · English captions'"),
 ("d.detail?'Published · '","d.localRelease?'Shipped locally · ':d.detail?'Published · '"),
 ("d.detail?' · Published cut'","d.localRelease?' · Shipped locally':d.detail?' · Published cut'"),
 (" if(!d.detail){\n   const old=el('a','Compare with the previous video", """ if(d.localRelease){
   const msg=el('p','Queued for batch deployment. ');
   const clip=el('a','Open installed video ↗');clip.href=d.installed;clip.target='_blank';clip.rel='noopener';msg.append(clip);pane.append(msg);
 }
 if(!d.detail){
   const old=el('a','Compare with the previous video"""),
 ('The revised opener and seven lessons are ready for review.', 'The opener shipped locally and is queued for batch deployment. Seven lessons remain in review.')]:
 assert src in text,src
 text=text.replace(src,dest,1)
notes=W/'REVIEW.md'
memo=notes.read_text().replace('The course has not been updated.', 'Only the opener has shipped locally. Batch deployment is pending.').replace('## [Where AI Works Best]',f'Local release `{commit[:8]}` is queued for batch deployment. [Shipping checks](../../../video-audit/{A.name}/REVIEW.md)\n\n## [Where AI Works Best]')
guide=E/'Review-cuts.md'
md=guide.read_text().replace('The other sections and both companions are local review copies.', 'The Work With AI opener has shipped locally and awaits batch deployment. The remaining videos are local review copies.')
for f,body in [(page,text),(notes,memo),(guide,md)]:
 b=X/('pre-ship-'+f.name)
 assert not b.exists()
 b.write_text(f.read_text())
 f.write_text(body)
(A/'REVIEW.md').write_text(f"""# Work With AI opener · 2026-12-23

Shipped locally at `{commit}`. Queued for batch deployment. No remote push or public verification.

The owner approved the 1:27 camera-to-chat revision. The approved 720p file, local course movie, staged build and committed file match. SHA-256 `{sha(film)}` ({film.stat().st_size:,} bytes). English VTT SHA-256 `{sha(film.with_suffix('.en.vtt'))}`. The 1080p master and animation project are in `{X}`. Both versions have 2,600 frames at 30 fps.

## Review

KEEP. Listened to the entire approved 720p soundtrack at normal speed in consecutive segments. Checked full decode, timed frames, contact sheet, each boundary strip and local playback including transcript seeking and the ending. Visual review used sampled frames and playback checks. No continuous real-time viewing claimed. The spoken comparison links choices to results and preserves both short instructions and all three questions from the lesson. The matching two-column layout connects the phones to the study prompts. The underlined instruction explains why the second student gets a quiz. The brand bar stays clear. No stock photos, people or mascots. The close resolves before the silent URL card.

## Timing

The previous two opening trims remain at 10.067 and 12.533 seconds. The photo comparison enters at 49.033. Earlier take 5 supplies the camera line, then the existing AI transition returns at 51.300. Takes 17 and 5 supply the comparison from 53.237 with the phrase join at 55.347. The previous two-step audio resumes at 57.304. No new pause requested. Natural quiet between sentences was retained. The reviewed steps use takes 7 and 5. No further joins need listening review.

[Transition detector and frame strips](transition-guard.md) lists all 14 boundaries. The automatic result was FAIL at two planned wipes. Manual review passed under Edit Spec §10. Frames 1038–1047 show the uninterrupted sweep from the rushed shot to the deliberate one. Frames 1848–1857 show the sweep from the two steps to the three questions. Neither contains a stray frame. All other boundaries passed. The dissolve starts at frame 2501 with a three-second silent hold.

All 25 embedded captions match the VTT, local caption bundle and read-along text. Verified duration, mixed-production credit, captions, seek, highlighting, on-screen description and ending on 1366px source and 390px built views. The course asset migration audit and video-first layout tests passed. A separate staged snapshot passed the site build and all 522 public-file checks. The working copy still has an unrelated pending lesson rename and a redirect to the old filename. The release excludes those changes. Scratch cleanup dry run identified zero files.
""")
