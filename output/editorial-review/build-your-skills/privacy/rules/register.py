from finish import O,src,w,sha,movie,master,vtt,rows,json,np,R
B=O.parents[1]
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['school']['sha256']==sha(R/meta['school']['path'])
assert meta['pickup']['sha256']==sha(R/meta['pickup']['path'])
if meta['flags']:
 motion=json.loads((O/'motion-review.json').read_text())
 assert motion['sha256']==meta['sha256'] and motion['flags']==meta['flags']
 assert all(any(a<=i<=b and note for a,b,note in motion['manualReview']) for i in meta['flags'])
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][45]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
prev='build-your-skills/privacy/decisions/honesty-and-privacy.mp4'
assert d['i']==46 and d['src'] in (prev,now)
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="The three school rules stay visible for a one-second pause. At 0:51 the video goes straight from prohibited use to your responsibility for the work. The financial aid application now begins at 1:58."
jumps=[[0,'The swimming essay'],[21.15,'Pause after the rules'],[22.9,'How should you use AI in school?'],[25.9,'Follow the Rules'],[35.1,'Acceptable'],[43.6,'Unacceptable'],[51.3,'When AI is allowed'],[55.53,'Understand your work'],[60.39,'Keep a record'],[72.67,'Honesty and privacy'],[85.73,'Which percentage?'],[89.87,'The screenshot'],[106,'1 · What AI needs'],[114,'Three useful numbers'],[3554/30,'2 · Who receives it'],[3955/30,'3 · What could happen'],[141.91,'Sensitive information'],[156.58,'Check the upload'],[164.34,'Closing']]
timeline=[[665/30,816/30,22/30+3],[816/30,58.5,25.4],[58.5,87.9,641/30],[3637/30,4204/30,374/30]]
edits=[[0,0,'College essay opening',9.05,prior],[665/30,665/30,'Hold after the rules',22/30,prior],[22.9,27.2,'Go straight to the school question',3,prior],[25.9,27.2,'School rules and a pause before responsibility',25.4,prior],[51.3,58.5,'Two responsibilities',641/30,prior],[106,3637/30,'Black out unnecessary information',374/30,prior]]
proof=[7.7,22.5,23.18,25.8,26.9,34.1,35.7,38.4,42.69,44.12,47.31,50.41,51.08,51.85,54.6,56.57,67.87,107.97,117.69,118.93,130.29,132.42,168.87,173.3]
d.update(src=now,layoutVersion=key,previousReviewKey='privacyRules46Done',reviewKey='privacyDirect46Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeDecisions']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=50.41,pic=pic(movie,50.41,384),poster=pic(movie,50.41,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
if 'if(d.skillsReview)' not in updated:
 updated=updated.replace("function reviewLabel(d){","function reviewLabel(d){\n if(d.skillsReview)return 'Build Your Skills review';").replace('(d.futureReview||d.trapsReview)','(d.futureReview||d.trapsReview||d.skillsReview)').replace("if(d.layoutComparison&&!d.spaceInstalled)link.textContent=", "if(d.skillsReview)link.textContent='View revised scenes ↗';else if(d.layoutComparison&&!d.spaceInstalled)link.textContent=")
updated=updated.replace('(current?.futureReview||current?.trapsReview)','(current?.futureReview||current?.trapsReview||current?.skillsReview)')
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Honesty & Privacy\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-46 img' not in doc:doc=doc.replace('</style>','#lesson-46 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-46">') if '<section id="lesson-46">' in doc else doc.index('<section><h2><b>46</b>');end=doc.index('</section>',a)
assert '<b>46</b>' in doc[a:end]
block='<section id="lesson-46"><h2><b>46</b><span>Honesty &amp; Privacy</span></h2><div class="grid">'
for t,title in [(50.41,'Unacceptable'),(54.6,'Responsibility for your work'),(56.57,'Understand your work')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=46&amp;revision={key}&amp;at={t}" aria-label="Play video 46 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 46 \| .*$',f"| 46 | [Honesty & Privacy]({now}) | {length} | [Transcript](transcripts/46.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [Honesty & Privacy]')]+f"""### [Honesty & Privacy](../index.html?lesson=46&revision={key}&at=0) · {length}

{msg}

0:00 The essay · 0:26 Follow the Rules · 0:35 Acceptable · 0:44 Unacceptable · 0:51 Responsibility · 0:56 Understand your work · 1:00 Keep a record · 1:46 Physics report · 1:58 Financial aid · 2:12 Private message · 2:44 Closing

[English captions](privacy/rules/honesty-and-privacy.en.vtt) · [School narration](privacy/rules/SCHOOL.txt) · [Edit record](privacy/rules/manifest.json) · [Previous review](privacy/decisions/honesty-and-privacy.mp4)

"""+intro[intro.index('### [Where’s the Line?]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/46.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
