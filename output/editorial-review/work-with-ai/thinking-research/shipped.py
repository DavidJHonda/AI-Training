from film import *
E=W.parent
page=E/'index.html'
s=page.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
row=j['films'][15]
assert row['title']=='Thinking & Research'
commit=sp.check_output(['git','rev-parse','7ee8eeb4'],text=True).strip()
installed=R/'course-assets/thinking-and-research'/movie.name
assert movie.read_bytes()==installed.read_bytes()==sp.check_output(['git','show',commit+':'+str(installed.relative_to(R))])
assert installed.with_suffix('.en.vtt').read_text()==row['vtt']==side.read_text()
row.update(previous='work-with-ai/thinking-research/published.mp4',installed='../../'+str(installed.relative_to(R)),localRelease=commit)
assert (E/row['previous']).exists()
s=s.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
s=s.replace('7 shipped locally · 39 review cuts','8 shipped locally · 38 review cuts')
for f in (page,W/'REVIEW.md',E/'Review-cuts.md'):
 body=s if f==page else f.read_text()
 body=body.replace('Context Matters and Evaluation Matters','Context Matters, Evaluation Matters and Thinking & Research').replace('Beyond the First Answer and Thinking & Research are ready for review.', 'Beyond the First Answer is ready for review.')
 if f==page:
  body=body.replace("d.priorReview?'Compare with the published video ↗'", "d.i===16?'Compare with When You Need More ↗':d.priorReview?'Compare with the published video ↗'")
 tmp=root/('shipping-'+f.name)
 tmp.write_text(body);tmp.replace(f)
f=root/'REVIEW.md'
body=f.read_text().replace('Review only. The course player retains the previous video.', 'Shipped locally and queued for batch deployment. The tracker keeps the previous video for comparison.')
f.write_text(body+f'''
## Approved local release · 2026-12-24

Commit `{commit}` installs `{installed.relative_to(R)}` and its matching English captions. SHA-256 `{hashlib.sha256(installed.read_bytes()).hexdigest()}`. The master remains here. Narration verdict KEEP. The two cuts, schedule, source link and ending were reviewed in the approved export. The narration project records the NotebookLM inputs in sources.json and edit.json.

The staged snapshot passed the layout, asset integrity, site build and public-file checks. The built MP4 and VTT match the approved files byte for byte. Course playback, transcript navigation, credit, duration and silent ending passed in Chrome at 1366 and 390 pixels. The repository-wide filename check flagged two missing historical recordings for Why Answers Vary (v1 and v12). Neither belongs to this release.
''')
