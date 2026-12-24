from film import *
E=W.parent
page=E/'index.html'
s=page.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
r=j['films'][14]
assert r['title']=='Beyond the First Answer' and (E/r['src']).resolve()==movie
commit=sp.check_output(['git','rev-parse','HEAD'],text=True).strip()
for f,target in [(movie,live),(side,live.with_suffix('.en.vtt'))]:
 assert f.read_bytes()==target.read_bytes()==sp.check_output(['git','show',commit+':'+str(target.relative_to(R))])
assert r['vtt']==side.read_text()
r.update(installed='../../'+str(live.relative_to(R)),localRelease=commit)
assert all(x.get('localRelease') for x in j['films'][7:16])
s=s.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
s=s.replace('8 shipped locally · 38 review cuts','9 shipped locally · 37 review cuts')
for f in (page,W/'REVIEW.md',E/'Review-cuts.md'):
 body=s if f==page else f.read_text()
 body=body.replace('Evaluation Matters and Thinking & Research','Evaluation Matters, Beyond the First Answer and Thinking & Research').replace(' Beyond the First Answer is ready for review.','')
 if f==page:body=body.replace('Work With AI · Review cuts','Work With AI · Shipped locally')
 tmp=root/('ship-'+f.name)
 tmp.write_text(body);tmp.replace(f)
p=root/'REVIEW.md'
p.write_text(p.read_text().replace('Pending approval to ship.', 'Approved and shipped locally on 2026-12-24. Queued for batch deployment.')+f'''
## Local release

Commit `{commit}` installs `{live.relative_to(R)}` with the matching English captions. SHA-256 `{hashlib.sha256(live.read_bytes()).hexdigest()}`. The 1080p master stays in this project. The checked release includes the profit illustration, closing board, revised reading and NotebookLM prep files.

Verified the staged site build, movie and caption byte equality, asset hashes, layout, NotebookLM sync, and the 59 cues against the player transcript. Checked the closing transcript link, English captions, runtime, narration credit and end of playback on desktop and phone layouts.
''')
