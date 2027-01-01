from cut import O,B,src,w,sha,movie,master,vtt,rows,json,np
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['trust']==json.loads((O/'trust.json').read_text())
if meta.get('pickup'):
 assert meta['pickup']==json.loads((O/'recordings.json').read_text())
 assert '[' not in vtt.read_text()
 assert not any('visual hold' in x['source'] for x in meta['edits'])
if meta['flags']:
 motion=json.loads((O/'motion-review.json').read_text())
 assert motion['sha256']==meta['sha256'] and motion['flags']==meta['flags']
 assert all(any(a<=i<=b and note for a,b,note in motion['manualReview']) for i in meta['flags'])
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][44]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==45 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeClaim']={k:d[k] for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline')}
b=d['beforeClaim']
length=clock(round(meta['seconds']))
frames=np.fromfile(w/'clock.bin',np.int32)
def at(t): return round(int(np.searchsorted(frames,round(t*30)))/30,2)
def span(a,b):return round(at(b)-at(a),2)
msg="Why does critical thinking matter with AI? Watch the phone answer in seconds, then check the claim about three studies. The three articles lead back to a single study before the group chat reply."
jumps=[[at(t),label] for t,label in [(0,'The headline'),(11.6,'Three stories'),(24.2,'One source'),(35.1,'Your first reaction'),(39.4,'Group chat'),(46.25,'Erasing the draft'),(64.7,'The sting'),(84.4,'15 people and 18 measurements'),(99.5,'Critical thinking'),(116.7,'Check the source'),(130.13,'I don’t know yet'),(136.55,'Pause'),(137.1,'Why critical thinking matters with AI'),(142.42,'Can I trust it?'),(149.73,'Suppose AI says…'),(154.73,'Check the claim'),(155.77,'Three articles, one study'),(159.27,'Before you send'),(171.15,'1 · The question'),(176.4,'2 · The evidence'),(181.41,'3 · The alternatives'),(187.25,'Group chat reply'),(196.3,'Closing')]]
timeline=[[55.5,64.7,0],[94.9,96.03,0],[116.7,124.29,span(116.7,124.3)],[137.09,137.09,1],[137.09,151.25,span(137.1,159.27)],[151.25,171.14,span(159.27,171.14)],[187.25,187.25,span(187.25,196.25)]]
edits=[[at(46.7),46.7,'Erase the unsent draft',0,prior],[at(64.7),55.5,'Cut the explanation before the reveal',9.2,prior],[at(96.03),94.9,'Shortened pause',1.13,prior],[at(116.7),116.7,'Check the source',timeline[2][2],prior],[at(137.06),137.09,'Pause',1,prior],[at(137.1),137.09,'AI and the chocolate claim',timeline[4][2],prior],[at(159.27),151.25,'Practice prompt',timeline[5][2],prior],[at(187.25),187.25,'Group chat reply',timeline[6][2],prior]]
proof=list(map(at,[3,12.55,22.3,29,33.4,37.5,45,47.5,48.8,49.6,53,68,82,91,98,100.7,107,114,117.35,120,123.3,131,136.65,137.9,139.9,144.5,147.4,151.3,155.4,156.45,158.65,163,175,180.2,185,188.5,191,194.5,200]))+[round(meta['seconds']-1.4,2)]
d.update(src=now,layoutVersion=key,previousReviewKey='criticalErase45Done',reviewKey='criticalTrust45Done',installed=d['previous'],installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=29.8,pic=pic(movie,29.8,384),poster=pic(movie,29.8,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
if 'if(d.skillsReview)' not in updated:
 updated=updated.replace("function reviewLabel(d){","function reviewLabel(d){\n if(d.skillsReview)return 'Build Your Skills review';").replace('(d.futureReview||d.trapsReview)','(d.futureReview||d.trapsReview||d.skillsReview)').replace("if(d.layoutComparison&&!d.spaceInstalled)link.textContent=", "if(d.skillsReview)link.textContent='View revised scenes ↗';else if(d.layoutComparison&&!d.spaceInstalled)link.textContent=")
updated=updated.replace('(current?.futureReview||current?.trapsReview)','(current?.futureReview||current?.trapsReview||current?.skillsReview)')
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Critical Thinking\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-45 img' not in doc:doc=doc.replace('</style>','#lesson-45 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-45">') if '<section id="lesson-45">' in doc else doc.index('<section><h2><b>45</b>');end=doc.index('</section>',a)
assert '<b>45</b>' in doc[a:end]
block='<section id="lesson-45"><h2><b>45</b><span>Critical Thinking</span></h2><div class="grid">'
for t,title in [(at(139.9),'An answer in seconds'),(at(155.4),'Check the claim'),(at(158.65),'One study')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=45&amp;revision={key}&amp;at={t}" aria-label="Play video 45 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 45 \| .*$',f"| 45 | [Critical Thinking]({now}) | {length} | [Transcript](transcripts/45.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [Critical Thinking]')]+f"""### [Critical Thinking](../index.html?lesson=45&revision={key}&at=0) · {length}

{msg}

{clock(at(137.1))} AI and critical thinking · {clock(at(149.73))} The chocolate claim · {clock(at(155.77))} Three articles, one study · {clock(at(187.25))} Group chat reply

[English captions](claim/critical-thinking.en.vtt) · [New narration](claim/TRUST.txt) · [Earlier pickups](claim/PICKUP.txt) · [Edit record](claim/manifest.json) · [Previous review](critical-thinking.mp4)

"""+intro[intro.index('### [Honesty & Privacy]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/45.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
