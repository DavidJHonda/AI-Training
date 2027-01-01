from finish import O,src,w,sha,movie,master,vtt,rows,json,np,R,times,make,at,voice
B=O.parents[1]
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['scene']==sha(O.parent/'story.h') and meta['voice']==sha(voice) and meta['preview']==sha(make.movie)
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
 d['beforeStudio50']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="Watch the defense, find the pass, then explore four ways curiosity helps you. Listen for the same bounce in an empty gym and a full one. Follow the next question to a movie theater and try an unfamiliar AI feature. The new Google AI Studio recording starts at 0:25."
jumps=[[0,'Basketball'],[13.95,'Replay'],[19.45,'Find the opening'],[24.5,'Beyond basketball'],[29,'1 · It protects you'],[46,'2 · It kills boredom'],[56.3,'3 · It helps you grow'],[70.5,'4 · You learn as you go'],[84,'Empty gym'],[91,'Full bleachers'],[98.2,'The echo'],[105.2,'Ask AI'],[117.6,'Movie theater'],[128.7,'Curious about AI'],[138.6,'Try an upload'],[146.7,'Check the schedule'],[157.88,'Closing']]
jumps=[[at(t),title] for t,title in jumps]
timeline=[]
edits=[[0,0,'See the play work first',0,prior],[13.94,14.28,'Replay before the new opening',0,prior],[24.5,27.36,'Four uses of curiosity',0,prior],[at(84),105,'Compare the two gym sounds',0,prior],[at(128.7),122,'Be curious about AI itself',0,prior],[at(157.88),174.207,'Keep the original close',0,prior]]
proof=times+[at(167)]
d.pop('draftCaptions',None)
d.update(src=now,layoutVersion=key,previousReviewKey='reviewCutDone',reviewKey='curiousNarrated50Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeStudio50']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=88.6,pic=pic(movie,88.6,384),poster=pic(movie,88.6,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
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
for t,title in [(23.8,'Find the open player'),(88.6,'Listen to the full gym'),(134.3,'Check Thursday’s practice time')]:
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

0:14 Replay · 0:30 Four uses of curiosity · 1:19 Empty gym · 1:25 Full gym · 1:47 Movie theater · 1:56 Curious about AI · 2:04 Upload · 2:19 Closing

[English captions](curious/narrated/curiosity.en.vtt) · [Transcript](../transcripts/50.txt) · [Edit record](curious/narrated/manifest.json) · [Narration](curious/NARRATION.txt) · [Previous cut](curiosity.mp4)

"""+intro[intro.index('### [What’s Next?]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/50.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
