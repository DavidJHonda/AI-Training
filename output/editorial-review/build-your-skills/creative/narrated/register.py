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
data=json.loads(raw);d=data['films'][48]
prior=str(make.movie.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==49 and d['src'] in (prior,now)
if d['src']==prior:
 d['beforeStudio49']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d.pop('pending',None)
d['notes']=[]
length=clock(round(meta['seconds']))
msg="The new Google AI Studio narration starts at 1:07. Follow the bigger poster through four creative habits, then listen for three knocks at 2:12 and the school radio teaser. The question after the teaser gives you time to decide whether it works."
jumps=[[0,'Opening'],[12.7,'Creative thinking'],[28.3,'A simpler computer'],[44.5,'A habit'],[54.3,'Order ahead'],[60.85,'Redesign the bridge'],[67,'AI and creativity'],[71.8,'Ask AI'],[84,'Between classes'],[94.1,'Four ways'],[97.43,'1 · Generate'],[113.6,'2 · What if?'],[122.5,'3 · Connect'],[133.7,'4 · Step away'],[147.6,'Three knocks'],[149,'Radio teaser'],[157.1,'Your judgment'],[160.7,'Closing']]
jumps=[[at(t),title] for t,title in jumps]
timeline=[]
edits=[[67,67,'Added the school play narration',0,prior],[at(97.43),97.43,'Timed the four habits to the recording',0,prior],[132.3,147.8,'Placed the knocks before the new radio teaser',0,prior],[144.05,160.58,'Return to the closing sentence',0,prior]]
proof=times+[at(167)]
d.pop('draftCaptions',None)
d.update(src=now,layoutVersion=key,previousReviewKey='creativePreview49Done',reviewKey='creativeNarrated49Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeStudio49']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=81.52,pic=pic(movie,81.52,384),poster=pic(movie,81.52,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
updated=updated.replace("if(v.textTracks.length&&!v.hasAttribute('data-draft-captions'))cc=", "if(v.textTracks.length)cc=").replace("v.toggleAttribute('data-draft-captions',!!d.draftCaptions);track.track.mode=(cc||d.draftCaptions)?", "track.track.mode=cc?")
assert not any(f.get('draftCaptions') for f in data['films'])
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   Creative Thinking\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-49 img' not in doc:doc=doc.replace('</style>','#lesson-49 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-49">') if '<section id="lesson-49">' in doc else doc.index('<section><h2><b>49</b>');end=doc.index('</section>',a)
assert '<b>49</b>' in doc[a:end]
block='<section id="lesson-49"><h2><b>49</b><span>Creative Thinking</span></h2><div class="grid">'
for t,title in [(64.98,'The bridge opens up the waterway'),(81.52,'Students pass the poster'),(119.15,'Movie trailer and morning announcements')]:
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

0:13 Definition · 0:28 Computer · 0:54 Café · 1:01 Bridge · 1:07 Creative thinking with AI · 1:20 Hallway · 1:31 Four habits · 2:12 Knocks · 2:14 Radio teaser · 2:21 Question · 2:24 Closing

[English captions](creative/narrated/creative-thinking.en.vtt) · [Transcript](../transcripts/49.txt) · [Edit record](creative/narrated/manifest.json) · [Previous preview](creative/creative-thinking-preview.mp4)

"""+intro[intro.index('### [Curiosity]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/49.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
