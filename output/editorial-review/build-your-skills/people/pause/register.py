from pause import *
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source'] and sha(voice)==meta['voice']
if meta['flags']:
 motion=json.loads((O/'motion-review.json').read_text())
 assert motion['sha256']==meta['sha256'] and motion['flags']==meta['flags']
 assert all(any(a<=i<=b and note for a,b,note in motion['manualReview']) for i in meta['flags'])
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][47]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==48 and d['src'] in (prior,now)
assert meta['pickup']['sha256']==sha(record)
if d['src']==prior:
 d['beforePause']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d['notes']=[]
length=clock(round(meta['seconds']))
msg="The pause after the first question at 0:23 is now one second. The rest of the story is unchanged. At 2:04 Jordan gives Maya credit aloud."
jumps=[[move(t),label] for t,label in d['beforePause']['jumps']]
timeline=[[24.16,26.186,0]]
edits=[[24.16,24.16,'One second after the first question',0,prior]]
proof=[move(t) for t in [7.5,11.8,19,24,26.7,30.5,36.6,39.5,43.73,49.53,59.38,66.73,72.73,83.73,94.73,104.73,116.73,121.13,123.93,127.73,132.23,137.23,141.13]]
d.update(src=now,layoutVersion=key,previousReviewKey='groupVoice48Done',reviewKey='groupPause48Done',installed=d['previous'],installedReview=prior,oldLength=d['beforePause']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=7.5,pic=pic(movie,7.5,384),poster=pic(movie,7.5,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   People Skills\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-48 img' not in doc:doc=doc.replace('</style>','#lesson-48 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-48">') if '<section id="lesson-48">' in doc else doc.index('<section><h2><b>48</b>');end=doc.index('</section>',a)
assert '<b>48</b>' in doc[a:end]
block='<section id="lesson-48"><h2><b>48</b><span>People Skills</span></h2><div class="grid">'
for t,title in [(7.5,'Maya starts to explain'),(19,'Maya pulls the letter back'),(move(59.533),'Two possible teammates')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=48&amp;revision={key}&amp;at={t}" aria-label="Play video 48 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 48 \| .*$',f"| 48 | [People Skills]({now}) | {length} | [Transcript](transcripts/48.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
md=re.sub(r'\[Review People Skills\]\(index.html\?lesson=48[^)]*\)',f'[Review People Skills](index.html?lesson=48&revision={key}&at=0)',md)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [People Skills]')]+f"""### [People Skills](../index.html?lesson=48&revision={key}&at=0) · {length}

{msg}

0:17 Maya’s reaction · 0:23 Shorter pause · 0:33 Assignment · 0:43 Choose a teammate · 1:18 Four moves in practice · 2:00 Give credit · 2:08 Closing

[English captions](people/pause/people-skills.en.vtt) · [Google AI Studio line](people/PICKUP.txt) · [Edit record](people/pause/manifest.json) · [Previous review](people/voice/people-skills.mp4)

"""+intro[intro.index('### [Creative Thinking]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/48.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
