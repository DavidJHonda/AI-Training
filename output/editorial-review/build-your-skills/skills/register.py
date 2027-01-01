from cut import O,B,src,w,sha,movie,master,vtt,rows,json,donor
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
 d['beforeSkills']={k:d[k] for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline')}
b=d['beforeSkills']
length=clock(round(meta['seconds']))
msg="From the bike and ice skate, the narrator asks what you want to get better at. Five illustrations follow the new voice recording. The three questions and closing are unchanged."
jumps=[[0,'First bike'],[8.35,'Balance carries over'],[16.60,'New narration'],[19.56,'What should you get better at?'],[22.05,'Thinking critically'],[24.01,'Working with other people'],[25.99,'Making good decisions'],[27.86,'Finding creative solutions'],[30.02,'Staying curious'],[32.55,'Throughout your life'],[37.0,'Three questions'],[51.64,'Closing']]
timeline=[[16.6,49.7,20.4]]
edits=[[16.6,16.6,'Five human skills replace the essay example',20.4,prior],[37,49.7,'Back to the three questions',0,prior]]
proof=[1.1,5,8.94,11.77,15.8,17.6,20.68,22.89,24.68,26.97,28.91,31.05,33.7,35.96,39.5,42.87,45.42,50.08,52.55,54.72,58.6]
d.update(src=now,layoutVersion=key,previousReviewKey='skillsBalance44Done',reviewKey='skillsHuman44Done',installed=d['previous'],installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=1.1,pic=pic(movie,1.1,384),poster=pic(movie,1.1,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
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
for t,title in [(1.1,'First bike'),(24.68,'Working with other people'),(26.97,'Making good decisions')]:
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

0:08 Balance · 0:16 New narration · 0:22 Five skills · 0:37 Three questions · 0:51 Closing

[English captions](skills/build-your-skills-opener.en.vtt) · [Edit and verification record](skills/manifest.json) · [Previous review](balance/build-your-skills-opener.mp4)

"""+intro[intro.index('### [Critical Thinking]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/44.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
