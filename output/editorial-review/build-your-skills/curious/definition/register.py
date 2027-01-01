from revise import O,src,w,sha,movie,master,vtt,rows,json,np,R,times,make,at,voice
B=O.parents[1]
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['scene']==sha(O/'story.h') and meta['voice']==sha(voice) and meta['preview']==sha(make.movie)
if meta['flags']:
 motion=json.loads((O/'motion-review.json').read_text())
 assert motion['sha256']==meta['sha256'] and motion['flags']==meta['flags']
 assert all(any(a<=i<=b and note for a,b,note in motion['manualReview']) for i in meta['flags'])
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][49]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==50 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeDefinition50']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="At 0:21 the pass happens right away. At 0:22 curiosity is defined as the desire to learn more or explore something new. At 2:01 the second question appears below the first. The definition and second question are on screen with the existing narration."
jumps=[[0,'Basketball'],[13.95,'Replay'],[19.45,'Find the opening'],[24.5,'What is curiosity?'],[29,'1 · It protects you'],[46,'2 · It kills boredom'],[56.3,'3 · It helps you grow'],[70.5,'4 · You learn as you go'],[84,'Empty gym'],[91,'Full bleachers'],[98.2,'The echo'],[105.2,'Ask AI'],[117.6,'Movie theater'],[128.7,'Curious about AI'],[134,'AI today'],[137.5,'Six months from now'],[138.6,'Try an upload'],[146.7,'Check the schedule'],[157.88,'Closing']]
jumps=[[at(t),title] for t,title in jumps]
timeline=[]
edits=[[20.85,20.85,'Show the pass sooner',2.2,prior],[22.3,24.5,'Define curiosity',0,prior],[120.9,123.1,'Add a question about the next six months',0,prior]]
proof=times+[at(167)]
d.pop('draftCaptions',None)
d.update(src=now,layoutVersion=key,previousReviewKey='curiousNarrated50Done',reviewKey='curiousDefinition50Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeDefinition50']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=24.6,pic=pic(movie,24.6,384),poster=pic(movie,24.6,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
updated=re.sub(r"^ \[50,16,.*$", " [50,14,'Find the open player. Hear how the gym changes as the bleachers fill. Follow one question to the next.'],",updated,flags=re.M)
updated=updated.replace("if(v.textTracks.length&&!v.hasAttribute('data-draft-captions'))cc=", "if(v.textTracks.length)cc=").replace("v.toggleAttribute('data-draft-captions',!!d.draftCaptions);track.track.mode=(cc||d.draftCaptions)?", "track.track.mode=cc?")
assert not any(f.get('draftCaptions') for f in data['films'])
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Curiosity\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-50 img' not in doc:doc=doc.replace('</style>','#lesson-50 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-50">') if '<section id="lesson-50">' in doc else doc.index('<section><h2><b>50</b>');end=doc.index('</section>',a)
assert '<b>50</b>' in doc[a:end]
block='<section id="lesson-50"><h2><b>50</b><span>Curiosity</span></h2><div class="grid">'
for t,title in [(21.85,'Find the open player'),(24.6,'Define curiosity'),(122.6,'Compare the two questions')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=50&amp;revision={key}&amp;at={t}" aria-label="Play video 50 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 50 \| .*$',f"| 50 | [Curiosity]({now}) | {length} | [Transcript](transcripts/50.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
md=re.sub(r'\[Review Curiosity\]\(index.html\?lesson=50[^)]*\)',f'[Review Curiosity](index.html?lesson=50&revision={key}&at=0)',md)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [Curiosity]')]+f"""### [Curiosity](../index.html?lesson=50&revision={key}&at=0) · {length}

{msg}

0:14 Replay · 0:22 Definition · 0:27 Four reasons · 1:16 Empty gym · 1:22 Full gym · 1:45 Movie theater · 1:54 Curious about AI · 2:01 Six months from now · 2:04 Upload · 2:19 Closing

[English captions](curious/definition/curiosity.en.vtt) · [Transcript](../transcripts/50.txt) · [Edit record](curious/definition/manifest.json) · [Narration](curious/NARRATION.txt) · [Previous cut](curious/narrated/curiosity.mp4) · [Suggested pickups](curious/definition/PICKUP.txt)

"""+intro[intro.index('### [What’s Next?]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/50.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
