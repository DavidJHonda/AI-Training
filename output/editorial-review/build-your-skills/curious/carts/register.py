from pause import at, O,src,w,sha,movie,master,vtt,rows,json,np,R,times,make,voice,script
B=O.parents[1]
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['scene']==sha(O/'story.h') and meta['voice']==sha(voice) and meta['script']==sha(script)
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
 d['beforeCartHold50']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="After “Take a look at what’s in the carts,” both checkout lines stay on screen for a full second of quiet. The next example starts after the pause."
jumps=[[at(t),label] for t,label in d['beforeCartHold50']['jumps']]
jumps.insert(6,[58.52,'Compare the carts'])
edits=[[58.52,58.52,'One second to compare the carts',0,prior]]
d.pop('draftCaptions',None)
d.update(src=now,layoutVersion=key,previousReviewKey='curiousFullVoice50Done',reviewKey='curiousCartHold50Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeCartHold50']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[],editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=5.1,pic=pic(movie,5.1,384),poster=pic(movie,5.1,784),proofTimes=times,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
updated=re.sub(r"^ \[50,\d+,.*$", " [50,55,'Compare the carts in the two checkout lines before the third benefit appears.'],",updated,flags=re.M)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Curiosity\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-50 img' not in doc:doc=doc.replace('</style>','#lesson-50 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-50">') if '<section id="lesson-50">' in doc else doc.index('<section><h2><b>50</b>');end=doc.index('</section>',a)
assert '<b>50</b>' in doc[a:end]
block='<section id="lesson-50"><h2><b>50</b><span>Curiosity</span></h2><div class="grid">'
for t,title in [(5.1,'Newton’s question'),(59.73,'Compare the grocery carts'),(102.5,'Compare the echoes')]:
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

0:00 Apple · 0:07 Burrs · 0:25 Definition · 0:35 Four benefits · 0:58 Compare the carts · 1:24 Empty gym · 1:30 Full bleachers · 1:51 Movie theatre · 2:06 Both AI questions · 2:13 Three discoveries · 2:40 Closing

[English captions](curious/carts/curiosity.en.vtt) · [Transcript](../transcripts/50.txt) · [Edit record](curious/carts/manifest.json) · [Recording script](../../../scripts/video/kits/curiosity-narration.txt) · [Previous cut](curious/studio/curiosity.mp4) · [Review notes](curious/carts/REVIEW.md)

"""+intro[intro.index('### [What’s Next?]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/50.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
