from finish import *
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
if d['src']==prior:
 d['beforeStudioThree']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
length=clock(round(meta['seconds']))
msg="New Google AI Studio narration throughout. The opening adds two examples and goes straight to AI. Watch one presenter act on feedback, then follow the four ways to practice. The interview, credit for Sam’s idea and the Instagram example replace the concert posters and the delay."
jumps=[[0,'Opening'],[14.7,'Include someone'],[19.2,'Own a mistake'],[32.3,'Where AI fits'],[35,'The apology'],[42.16,'Three reasons'],[47.2,'Stand out'],[56.6,'Use the suggestion'],[61.55,'Trust'],[69.9,'Connection'],[81,'Four ways to practice'],[86.2,'Listen'],[96.85,'Notice'],[109.7,'Show they matter'],[122.25,'Give credit'],[127.6,'Challenge ideas'],[134,'Instagram'],[143.4,'Flyers'],[146,'Closing']]
timeline=[]
edits=[[0,0,'Revised examples and narration',0,prior]]
proof=[1.5,9.7,13.1,18.2,22.4,27.6,33,36.2,41,44.5,51,55.9,58,60.5,68,76,79.9,84,89,94.8,101,108,114,120,123.5,125.4,132,136.7,142,145,146.8,150.3,155.42,159.5]
d.update(src=now,layoutVersion=key,previousReviewKey='peopleConversation48Done',reviewKey='peopleStudioThree48Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeStudioThree']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=1.5,pic=pic(movie,1.5,384),poster=pic(movie,1.5,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
updated=re.sub(r"^ \[48,\d+,'Start with someone you enjoy.*$", " [48,47,'See who gets invited back after three equally polished presentations. The interview shows what it means to follow up. Give Sam credit for the opening and show how flyers can reach people who missed the Instagram post.'],",updated,flags=re.M)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   People Skills\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-48 img' not in doc:doc=doc.replace('</style>','#lesson-48 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-48">') if '<section id="lesson-48">' in doc else doc.index('<section><h2><b>48</b>');end=doc.index('</section>',a)
assert '<b>48</b>' in doc[a:end]
block='<section id="lesson-48"><h2><b>48</b><span>People Skills</span></h2><div class="grid">'
for t,title in [(58.3,'Using a suggestion to add a map'),(120,'Thanking someone after an interview'),(145.2,'Flyers reach two more people')]:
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

0:15 Include someone · 0:19 Own a mistake · 0:47 Stand out · 1:50 Follow up · 2:02 Give credit · 2:14 Instagram · 2:23 Flyers · 2:26 Closing

[English captions](people/revision/people-skills.en.vtt) · [Transcript](../transcripts/48.txt) · [Edit record](people/revision/manifest.json) · [Previous review](people/conversation/people-skills.mp4)

"""+intro[intro.index('### [Creative Thinking]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/48.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
