from create import *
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
 d['beforeConversation']={k:d.get(k) for k in ('src','length','editLog','jumps','revised','snapshotTime','timeline','notes')}
d['notes']=[]
length=clock(round(meta['seconds']))
msg="New animation and one Google AI Studio narrator throughout. Start with someone you enjoy spending time with. Watch what happens after the apology, then follow three reasons people skills matter and four ways to practice."
jumps=[[0,'Opening'],[5.48,'Remembering'],[23.4,'Turn it around'],[30.6,'The apology'],[37.77,'Three reasons'],[43.87,'Stand out'],[54.7,'Trust'],[62.97,'Connection'],[74.7,'Four ways to practice'],[79.02,'Listen'],[89.22,'Notice'],[101.77,'Show they matter'],[112.17,'Challenge ideas'],[124.32,'Closing']]
timeline=[]
edits=[[0,0,'Full rewrite and new narration',0,prior]]
proof=[1.5,9.7,13.1,18.2,27,32,36.2,41,48,53,61,69,73.7,78,82,87.8,95,100,108,111,117.4,122,125,129,134,138.5]
d.update(src=now,layoutVersion=key,previousReviewKey='groupPause48Done',reviewKey='peopleConversation48Done',installed=d['previous'],installedReview=prior,oldLength=d['beforeConversation']['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionRoom=True,captionLines=[[0,meta['seconds'],1]],snapshotTime=1.5,pic=pic(movie,1.5,384),poster=pic(movie,1.5,784),proofTimes=proof,spaceReview=True,skillsReview=True,layoutComparison='build-your-skills-visuals.html')
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
updated=re.sub(r"^ \[48,\d+,'Pause after Maya.*$", " [48,25,'Start with someone you enjoy being around and turn the question around. Show a promise in an apology, then a friend arriving early. Give students four ways to practice and return to the apology at the end.'],", updated, flags=re.M)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Build Your Skills   /   People Skills\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/d['layoutComparison'];doc=path.read_text()
if '#lesson-48 img' not in doc:doc=doc.replace('</style>','#lesson-48 img{transform:none}\n</style>')
a=doc.index('<section id="lesson-48">') if '<section id="lesson-48">' in doc else doc.index('<section><h2><b>48</b>');end=doc.index('</section>',a)
assert '<b>48</b>' in doc[a:end]
block='<section id="lesson-48"><h2><b>48</b><span>People Skills</span></h2><div class="grid">'
for t,title in [(1.5,'Two friends talking'),(36.6,'Arriving before four'),(111,'Giving the artist credit')]:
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

0:25 Turn the question around · 0:31 The apology · 0:42 Three reasons · 1:15 Four ways to practice · 2:04 Remember that apology?

[English captions](people/conversation/people-skills.en.vtt) · [Narration](people/studio-2/people-skills-clean.wav) · [Edit record](people/conversation/manifest.json) · [Previous review](people/pause/people-skills.mp4)

"""+intro[intro.index('### [Creative Thinking]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/48.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
