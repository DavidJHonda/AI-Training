from make import O,src,w,sha,movie,master,sub as vtt,rows,json,np,R,times
B=O.parent
from tracker import clock,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert meta['scene']==sha(O/'story.h')
if meta['flags']:
 motion=json.loads((O/'motion-review.json').read_text())
 assert motion['sha256']==meta['sha256'] and motion['flags']==meta['flags']
 assert all(any(a<=i<=b and note for a,b,note in motion['manualReview']) for i in meta['flags'])
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][48]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==49 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeCreative']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="Visual preview. The new narration and radio teaser are shown in captions while we wait for the recordings. From 1:07, watch the bigger poster fail, try four creative habits and listen for three knocks. Original narration returns for the closing sentence."
jumps=[[0,'Opening'],[12.7,'Creative thinking'],[28.3,'A simpler computer'],[44.5,'A habit'],[54.3,'Order ahead'],[60.85,'Redesign the bridge'],[67,'AI and creativity'],[71.8,'Ask AI'],[84,'Between classes'],[94.1,'Four ways'],[97.43,'1 · Generate'],[113.6,'2 · What if?'],[122.5,'3 · Connect'],[133.7,'4 · Step away'],[147.6,'Three knocks'],[149,'Radio teaser'],[157.1,'Your judgment'],[160.7,'Closing']]
timeline=[]
edits=[[44.3,44.3,'Cut the repeated definition',7.25,prior],[54.08,61.22,'Two animated professions',7.01,prior],[67,80.7,'Move to the school play',15.8,prior],[97.4,116.8,'Apply the four habits',0,prior],[147.8,162.9,'Mystery teaser',0,prior]]
proof=times+[167]
d['draftCaptions']=True
d.update(src=now,layoutVersion=key,previousReviewKey='reviewCutDone',reviewKey='creativePreview49Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeCreative']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=85.25,pic=pic(movie,85.25,384),poster=pic(movie,85.25,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
if 'if(d.skillsReview)' not in updated:
 updated=updated.replace("function reviewLabel(d){","function reviewLabel(d){\n if(d.skillsReview)return 'Build Your Skills review';").replace('(d.futureReview||d.trapsReview)','(d.futureReview||d.trapsReview||d.skillsReview)').replace("if(d.layoutComparison&&!d.spaceInstalled)link.textContent=", "if(d.skillsReview)link.textContent='View revised scenes ↗';else if(d.layoutComparison&&!d.spaceInstalled)link.textContent=")
updated=updated.replace('(current?.futureReview||current?.trapsReview)','(current?.futureReview||current?.trapsReview||current?.skillsReview)')
updated=updated.replace("if(v.textTracks.length)cc=v.textTracks[0].mode==='showing';","if(v.textTracks.length&&!v.dataset.draftCaptions)cc=v.textTracks[0].mode==='showing';")
updated=updated.replace("track.track.mode=cc?'showing':'hidden';syncCaptionRoom();","v.toggleAttribute('data-draft-captions',!!d.draftCaptions);track.track.mode=(cc||d.draftCaptions)?'showing':'hidden';syncCaptionRoom();").replace("&&!v.dataset.draftCaptions","&&!v.hasAttribute('data-draft-captions')")
updated=re.sub(r"^ \[49,112,.*$", " [49,67,'Test the bigger poster in a crowded hallway. Apply the four habits, hear the three knocks, and decide whether the teaser would keep you listening.'],",updated,flags=re.M)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Creative Thinking\n\nPreview · Main example and radio teaser awaiting recordings.\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-49 img' not in doc:doc=doc.replace('</style>','#lesson-49 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-49">') if '<section id="lesson-49">' in doc else doc.index('<section><h2><b>49</b>');end=doc.index('</section>',a)
assert '<b>49</b>' in doc[a:end]
block='<section id="lesson-49"><h2><b>49</b><span>Creative Thinking</span></h2><div class="grid">'
for t,title in [(64.98,'The bridge opens up the waterway'),(85.25,'Students pass the poster'),(131.8,'Movie trailer and morning announcements')]:
 block+=f'<a target="_blank" rel="noopener" href="index.html?lesson=49&amp;revision={key}&amp;at={t}" aria-label="Play video 49 from {clock(t)}"><div><img alt="{title}" src="{pic(movie,t)}"></div>{clock(t)}</a>'
block+='</div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 49 \| .*$',f"| 49 | [Creative Thinking]({now}) | {length} | [Transcript](transcripts/49.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
md=re.sub(r'\[Review Creative Thinking\]\(index.html\?lesson=49[^)]*\)',f'[Review Creative Thinking](index.html?lesson=49&revision={key}&at=0)',md)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('### [Creative Thinking]')]+f"""### [Creative Thinking](../index.html?lesson=49&revision={key}&at=0) · {length}

{msg}

0:13 Definition · 0:28 Computer · 0:54 Café · 1:01 Bridge · 1:07 Google AI Studio script · 1:24 Hallway · 1:37 Four habits · 2:28 Knocks · 2:37 Question · 2:41 Closing

[Preview captions](creative/creative-thinking-preview.en.vtt) · [Narration](creative/NARRATION.txt) · [Radio teaser](creative/TRAILER.txt) · [Edit record](creative/manifest.json) · [Previous review](creative-thinking.mp4)

"""+intro[intro.index('### [Curiosity]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/49.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
