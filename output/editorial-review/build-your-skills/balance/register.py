from balance import O,B,src,w,sha,movie,master,vtt,rows,json,donor
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source'] and sha(donor)==meta['pickup']
assert not meta['flags'],meta['flags']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][43]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==44 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeBalance']={k:d[k] for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline')}
b=d['beforeBalance']
length=clock(round(meta['seconds']))
msg="Watch the balance line straighten under a new bike and skate. In a history essay, AI asks whether the evidence supports “everyone.” Watch who asks that question on the next essay. The new recording runs through “everyday life.” The three questions and closing keep the original voice."
jumps=[[0,'First bike'],[8.35,'Balance carries over'],[16.68,'The link to AI'],[19.22,'History essay'],[24.02,'AI’s question'],[30.48,'Without AI'],[36.43,'Four skills'],[49.72,'Three questions'],[64.29,'Closing']]
timeline=[[0,59.55,49.7],[66.55,68.06,.2],[70.91,72.445,60.033333-59.75]]
edits=[[0,0,'New narration and animation',49,prior],[49.7,59.55,'Original questions and closing',17.97,prior],[56.9,66.55,'Removed the spoken introduction to question two',1.51,prior],[60.03,70.91,'Removed the spoken introduction to question three',1.54,prior]]
proof=[1.1,5,8.94,11.77,15.8,18,20,22.74,25.9,29,31.48,35.34,38.45,40.32,41.68,43.1,45.34,46.99,48.43,52,55,58.63,62.4,65,67.25,71.2]
d.update(src=now,layoutVersion=key,previousReviewKey='reviewCutDone',reviewKey='skillsBalance44Done',installed=d['previous'],installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=1.1,pic=pic(movie,1.1,384),poster=pic(movie,1.1,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
if 'if(d.skillsReview)' not in updated:
 updated=updated.replace("function reviewLabel(d){","function reviewLabel(d){\n if(d.skillsReview)return 'Build Your Skills review';").replace('(d.futureReview||d.trapsReview)','(d.futureReview||d.trapsReview||d.skillsReview)').replace("if(d.layoutComparison&&!d.spaceInstalled)link.textContent=", "if(d.skillsReview)link.textContent='View revised scenes ↗';else if(d.layoutComparison&&!d.spaceInstalled)link.textContent=")
updated=updated.replace('(current?.futureReview||current?.trapsReview)','(current?.futureReview||current?.trapsReview||current?.skillsReview)')
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Build Your Skills\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-44 img' not in doc:doc=doc.replace('</style>','#lesson-44 img{transform:none}\n</style>')
a=doc.index('<section');end=doc.index('</section>',a)
assert '<b>44</b>' in doc[a:end]
block='<section id="lesson-44"><h2><b>44</b><span>Build Your Skills</span></h2><div class="grid">'
for t,title in [(1.1,'First bike'),(25.9,'Challenging the claim'),(35.34,'Independent thinking')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=44&amp;revision={key}&amp;at={t}" aria-label="Play video 44 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 44 \| .*$',f"| 44 | [Build Your Skills]({now}) | {length} | [Transcript](transcripts/44.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [Build Your Skills]')]+f"""### [Build Your Skills](../index.html?lesson=44&revision={key}&at=0) · {length}

{msg}

0:08 Balance · 0:19 History essay · 0:30 Next essay · 0:36 Four skills · 0:50 Three questions · 1:04 Closing

[English captions](balance/build-your-skills-opener.en.vtt) · [Edit and verification record](balance/manifest.json) · [Previous review](build-your-skills-opener.mp4)

"""+intro[intro.index('### [Critical Thinking]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/44.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
