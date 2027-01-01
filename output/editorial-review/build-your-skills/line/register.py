from finish import O,src,w,sha,movie,master,vtt,rows,json,np,R
B=O.parent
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
 d['beforeLine']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="At 0:07, listen for what we ask AI to do. At 0:38 the wallet, heartbeat and conversation illustrate the effects on people. The decision gets two seconds before the reporting. A racing game carries all four moves from the timed offer to turning it off."
jumps=[[0,'Who decides?'],[7.03,'What we ask AI to do'],[20.3,'DraftKings'],[38.17,'Three effects'],[42.67,'Betting history'],[55.23,'Two possible goals'],[67.5,'The bonus'],[70.2,'Offer support'],[81.15,'Where’s the line?'],[88.27,'The investigation'],[122.15,'The response'],[133.37,'Accurate prediction, possible harm'],[142.03,'Design a game'],[152.13,'Four moves'],[156.12,'1 · Consider everyone affected'],[164.75,'2 · Be clear with people'],[172.63,'3 · Build in protection'],[182.84,'4 · Own the outcome'],[191.9,'Closing']]
timeline=[[211/30,410/30,176/30],[632/30,29.9,0],[2882/30,100.5,1.8],[145.6,193.3,1756/30]]
edits=[[211/30,211/30,'What we ask AI to do',176/30,prior],[20.3,632/30,'Go straight to DraftKings',0,prior],[38.17,47.77,'Illustrate the effects',4.5,prior],[86.467,96.067,'Two seconds between sentences',1.8,prior],[133.367,145.6,'Use the game to apply all four moves',1756/30,prior]]
proof=[10.9,41.4,53.1,69.5,79,87,112.5,130.55,148.5,154.45,162.71,171.5,181.6,190.7,200.4]
d.update(src=now,layoutVersion=key,previousReviewKey='reviewCutDone',reviewKey='lineGame47Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeLine']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=148.5,pic=pic(movie,148.5,384),poster=pic(movie,148.5,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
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
for t,title in [(41.4,'Effects on people'),(78.9,'Two uses of a prediction'),(148.5,'An upgrade after three losses')]:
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

0:07 What we ask AI to do · 0:38 Three effects · 0:55 Two goals · 1:21 Draw the line · 1:28 Reporting · 2:02 Response · 2:22 Game · 2:36 Four moves · 3:12 Closing

[English captions](line/wheres-the-line.en.vtt) · [Google AI Studio script](line/PICKUP.txt) · [Edit record](line/manifest.json) · [Previous review](wheres-the-line.mp4)

"""+intro[intro.index('### [People Skills]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/47.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
