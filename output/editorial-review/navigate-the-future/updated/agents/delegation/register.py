from delegation import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert not meta['flags'] and sha(src)==meta['source']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][40]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==41 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeDelegation']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeDelegation']
length=clock(round(meta['seconds']))
msg='At 2:08 the sneakers return. A $90 pair costs $110 with shipping. Listen for the new narration as the student sets a goal, gives the agent boundaries and keeps the final decision about buying.'
jumps=b['jumps'][:-1]+[[127.7,'What to hand over'],[134.1,'Add shipping'],[141.2,'Goal for the shoes'],[144.67,'Boundaries'],[150.84,'Approval'],[158.54,'You decide'],[160.3,'Closing']]
edits=[[127.7,127.7,'Add the sneaker example and approval decision',32.6,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='agentsDelegation41Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[x['start'],x['end'],x['duration']] for x in meta['edits']],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=138.93,pic=pic(movie,138.93,384),poster=pic(movie,138.93,784),proofTimes=[8.4,49.2,74,120,126.8,128.7,132.9,136.8,139,143.9,149.8,153.6,157.8,159.6,161.5,165,169])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   AI Agents\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-41">');end=doc.index('</section>',a)
block=f'''<section id="lesson-41"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=41&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>41 · AI Agents</h2><strong>{length} · Updated</strong>
<p>{msg}</p>
'''
block+=f'<div class="pair"><a href="{prior}#t=127.7">Earlier close · 2:07<img alt="Prior end of lesson" src="{pic(src,129)}"></a><a href="index.html?lesson=41&amp;revision={key}&amp;at=127.7">New example · 2:07<img alt="New question" src="{pic(movie,128.6)}"></a></div>'
for left,right in [(132.9,135.7),(137.3,139),(143.9,149.8),(153.6,157.8),(159.6,165)]:
 block+='<div class="pair">'
 for t in (left,right):
  block+=f'<a href="index.html?lesson=41&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a>'
 block+='</div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 41 \| .*$',f"| 41 | [AI Agents]({now}) | {length} | [Transcript](transcripts/41.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=sum(json.loads((E/x['src']).with_name('manifest.json').read_text())['seconds'] if x['i'] in (35,36,37,38,39,41) else json.loads((B/'manifest.json').read_text())[x['i']-35]['seconds'] for x in active if 35<=x['i']<=43)
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[AI Agents]')]+f"""**[AI Agents](../../index.html?lesson=41&revision={key}&at=0)** · {length}

{msg}

[Previous review · 2:18](agents/ai-agents.mp4) · [Edit notes](agents/delegation/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-41)

"""+intro[intro.index('**[Work Changes]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/41.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
