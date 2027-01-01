from finish_opening import O,src,w,sha,movie,master,vtt,rows,json,np,R
B=O.parents[1]
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['pickup']['sha256']==sha(R/meta['pickup']['path'])
if meta['flags']:
 motion=json.loads((O/'motion-review.json').read_text())
 assert motion['sha256']==meta['sha256'] and motion['flags']==meta['flags']
 assert all(any(a<=i<=b and note for a,b,note in motion['manualReview']) for i in meta['flags'])
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][46]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==47 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeOpening']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="One continuous take now covers the opening, ethics definition and online gambling example. Listen at 0:49 as the narrator returns to the betting history. The question, reporting and racing game are unchanged."
jumps=[[0,'Who decides?'],[7.98,'What we ask AI to do'],[13.8,'Ethics'],[21.24,'A real-world example'],[24.26,'DraftKings'],[35.92,'Gambling risk'],[44.03,'Three effects'],[48.84,'Betting history'],[61.4,'Two possible goals'],[73.67,'The bonus'],[76.38,'Offer support'],[87.13,'The ethical question'],[89.4,'Where’s the line?'],[96.63,'The decision'],[106.54,'The response'],[117.78,'Accurate prediction, possible harm'],[126.43,'Design a game'],[136.52,'Four moves'],[140.52,'1 · Consider everyone affected'],[149.15,'2 · Be clear with people'],[157.03,'3 · Build in protection'],[167.24,'4 · Own the outcome'],[176.3,'Closing']]
timeline=[[0,1354/30,1465/30]]
edits=[[0,0,'Single opening take through the effects of gambling',1465/30,prior]]
proof=[5.76,12.3,15.12,18.08,23.26,29.65,33.61,37.95,43.05,47.52,49.91,93.55,105.65,132.6,185.6]
d.update(src=now,layoutVersion=key,previousReviewKey='lineDecision47Done',reviewKey='lineOpening47Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeOpening']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=18.08,pic=pic(movie,18.08,384),poster=pic(movie,18.08,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
if 'if(d.skillsReview)' not in updated:
 updated=updated.replace("function reviewLabel(d){","function reviewLabel(d){\n if(d.skillsReview)return 'Build Your Skills review';").replace('(d.futureReview||d.trapsReview)','(d.futureReview||d.trapsReview||d.skillsReview)').replace("if(d.layoutComparison&&!d.spaceInstalled)link.textContent=", "if(d.skillsReview)link.textContent='View revised scenes ↗';else if(d.layoutComparison&&!d.spaceInstalled)link.textContent=")
updated=updated.replace('(current?.futureReview||current?.trapsReview)','(current?.futureReview||current?.trapsReview||current?.skillsReview)')
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Where’s the Line?\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-47 img' not in doc:doc=doc.replace('</style>','#lesson-47 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-47">') if '<section id="lesson-47">' in doc else doc.index('<section><h2><b>47</b>');end=doc.index('</section>',a)
assert '<b>47</b>' in doc[a:end]
block='<section id="lesson-47"><h2><b>47</b><span>Where’s the Line?</span></h2><div class="grid">'
for t,title in [(18.08,'The full definition of ethics'),(32.85,'DraftKings and the business model'),(47.52,'Finances, health and relationships')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=47&amp;revision={key}&amp;at={t}" aria-label="Play video 47 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 47 \| .*$',f"| 47 | [Where’s the Line?]({now}) | {length} | [Transcript](transcripts/47.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [Where’s the Line?]')]+f"""### [Where’s the Line?](../index.html?lesson=47&revision={key}&at=0) · {length}

{msg}

0:14 Ethics · 0:21 Example · 0:44 Three effects · 0:49 Betting history · 1:27 Question · 1:37 Decision · 1:47 Response · 2:06 Game · 2:21 Four moves · 2:56 Closing

[English captions](line/opening/wheres-the-line.en.vtt) · [Opening script](line/decision/OPENING.txt) · [Edit record](line/opening/manifest.json) · [Previous review](line/decision/wheres-the-line.mp4)

"""+intro[intro.index('### [People Skills]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/47.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
alias=E/'wheres-the-line-visuals.html'
if alias.exists():alias.write_text(alias.read_text().replace('50bbeb7fcddf',key))
print('Registered',key,length,len(list(rows(vtt))))
