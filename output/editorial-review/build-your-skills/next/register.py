from create import O,src,w,sha,movie,master,vtt,rows,json,np,R,times,voice,script
B=O.parent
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
data=json.loads(raw);d=data['films'][50]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==51 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeFullVoice51']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="One Google AI Studio recording. The three careers lead to four choices. Maya shadows a physical therapist, Ben checks the door swing, Luis volunteers to lead, and Luke and Nate build this course. Listen for the two-second pause after “You’re taking it right now.”"
jumps=[[0,'The career question'],[6.67,'Will that job exist?'],[16.3,'Teacher'],[21.65,'Electrician'],[28.15,'Designer'],[37.7,'Human judgment'],[50.24,'What could I try?'],[54.78,'1 · Learn from people in the field'],[63,'Maya’s question'],[71.07,'2 · Build real depth'],[83,'Test the door'],[91.23,'3 · Step into responsibility'],[105.9,'Luis raises his hand'],[108.07,'4 · Make something real'],[119.96,'Course reveal'],[123.13,'Your move'],[132.4,'Closing']]
edits=[[t,old,name,0,prior] for t,old,name in [(0,0,'Career question'),(16.3,28,'Three decisions'),(54.78,114,'Maya'),(71.07,127,'Ben'),(91.23,155,'Luis'),(108.07,140,'Luke and Nate'),(123.13,164,'Choose one action'),(132.4,173,'Closing')]]
d.pop('draftCaptions',None)
d.update(src=now,layoutVersion=key,previousReviewKey='reviewCutDone',reviewKey='whatsNextStudio51Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeFullVoice51']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[],editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=12.8,pic=pic(movie,12.8,384),poster=pic(movie,12.8,784),proofTimes=times,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
updated=re.sub(r"^ \[51,\d+,.*$", " [51,54,'See how each student makes a different move. End with Luke and Nate building this course, then choose one action for this week.'],",updated,flags=re.M)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   What’s Next?\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-51 img' not in doc:doc=doc.replace('</style>','#lesson-51 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-51">') if '<section id="lesson-51">' in doc else doc.index('<section><h2><b>51</b>');end=doc.index('</section>',a)
assert '<b>51</b>' in doc[a:end]
block='<section id="lesson-51"><h2><b>51</b><span>What’s Next?</span></h2><div class="grid">'
for t,title in [(20.7,'Who notices when students get lost?'),(87.4,'The door hits the desk'),(107.48,'Luis raises his hand')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=51&amp;revision={key}&amp;at={t}" aria-label="Play video 51 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 51 \| .*$',f"| 51 | [What’s Next?]({now}) | {length} | [Transcript](transcripts/51.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
md=re.sub(r'\[Review What’s Next\?\]\(index.html\?lesson=51[^)]*\)',f'[Review What’s Next?](index.html?lesson=51&revision={key}&at=0)',md)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [What’s Next?]')]+f"""### [What’s Next?](../index.html?lesson=51&revision={key}&at=0) · {length}

{msg}

0:00 The career question · 0:16 Three decisions · 0:55 Maya · 1:11 Ben · 1:31 Luis · 1:48 Luke and Nate · 2:00 The reveal · 2:03 Your move · 2:12 Closing

[English captions](next/whats-next.en.vtt) · [Transcript](../transcripts/51.txt) · [Edit record](next/manifest.json) · [Recording script](../../../scripts/video/kits/whats-next-narration.txt) · [Previous cut](whats-next.mp4) · [Review notes](next/REVIEW.md)
"""
assert s==index.read_text()
for p,new in [(E/'transcripts/51.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
