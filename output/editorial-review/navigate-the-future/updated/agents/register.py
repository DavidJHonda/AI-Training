from agents import O,B,src,w,sha,movie,master,vtt,rows,json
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
 d['beforeAgentLoop']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeAgentLoop']
length=clock(round(meta['seconds']))
msg='The new opening compares asking for advice with asking for action. Watch the authors open the transcript, then follow the sneakers, a package and the weekly slides. At 1:57 the button fails on a smaller phone. The agent tries again before you review it.'
jumps=[[0,'New opening'],[14,'Our course'],[28.2,'The request'],[35.4,'Find and edit'],[47.1,'Test the transcript'],[60.07,'Compare prices'],[75.67,'Customer service'],[84.4,'Track the order'],[91.9,'Weekly slides'],[104.2,'How it works'],[108.57,'Goal'],[110.87,'Plan'],[113.2,'Act'],[115.07,'Check'],[117.1,'Smaller phone'],[121.47,'Try again'],[124.88,'Your call'],[127.7,'Closing']]
edits=[[0,0,'Opening narration and demonstration',14,prior],[60.07,59.5,'Cut the general introduction to industries',7.1,prior],[104.2,110.73,'Save the jobs question for Work Changes',6.4,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='agentsLoop41Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[x['start'],x['end'],x['duration']] for x in meta['edits']],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=73.95,pic=pic(movie,73.95,384),poster=pic(movie,73.95,784),proofTimes=[4.5,9.4,14.8,33,38.9,49.5,60.8,74,87.4,90.9,102.6,105,111.9,116,120,124.5,126.3,132,137])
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
for t in [4.5,9.4,33,38.9,49.5,74,87.4,90.9,102.6,111.9,120,126.3]:
 earlier=round(t+(-17/30 if t<60.067 else 7.1-17/30 if t<104.2 else 13.5-17/30),2)
 block+=f'<div class="pair"><a href="{prior}#t={earlier}">Earlier · {clock(earlier)}<img alt="Earlier scene" src="{pic(src,earlier)}"></a>\n<a href="index.html?lesson=41&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a></div>\n'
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

[Previous review · 2:31](ai-agents.mp4) · [Edit notes](agents/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-41)

"""+intro[intro.index('**[Work Changes]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/41.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
