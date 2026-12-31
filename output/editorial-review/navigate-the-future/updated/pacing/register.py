from revise import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert not meta['flags']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][36]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==37 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforePace']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforePace']
length=clock(round(meta['seconds']))
msg='Compare the two dog pictures with just the years as labels. Look for “Agents do the work” at 1:14. At 2:35 the narrator goes straight from developers using AI to three possible futures. The 1:44 sentence is still here for comparison.'
jumps=[[0,'Start'],[9.5,'Two responses'],[25.24,'First dog'],[33.4,'Compare the dogs'],[74.15,'Agents do the work'],[86,'Competition'],[96.03,'What improves?'],[104.4,'A limitation'],[109.5,'Why so fast?'],[150,'AI helps build AI'],[154.9,'Possible futures'],[205.6,'Closing']]
edits=[[154.9,154.9,'Removed repeated explanation',8.8,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='paceShort37Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[154.9,163.7,0]],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=37,pic=pic(movie,37,384),poster=pic(movie,37,784),proofTimes=[12,28,37,50,76,87,102,108,112,137,152,156,171,190,210])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Pace of Change\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-37">');end=doc.index('</section>',a)
block=f'''<section id="lesson-37"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=37&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>37 · Pace of Change</h2><strong>3:46 → {length}</strong>
<p>{msg}</p>
<p>Separate animation tests · <a href="navigate-the-future/updated/pacing/enter.mp4">Two answers and the dogs</a> · <a href="navigate-the-future/updated/pacing/race.mp4">Competition and the shorter transition</a></p>
'''
for t in [28,37,77.7,155.8]:
 block+=f'<div class="pair"><a href="{prior}#t={t}">Earlier · {clock(t)}<img alt="Earlier scene" src="{pic(src,t)}"></a>\n<a href="index.html?lesson=37&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a></div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 37 \| .*$',f"| 37 | [Pace of Change]({now}) | {length} | [Transcript](transcripts/37.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=meta['seconds']+sum(json.loads((B/k/'manifest.json').read_text())['seconds'] for k in ['voyage','headlines/hands'])+sum(x['seconds'] for x in json.loads((B/'manifest.json').read_text())[3:])
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Pace of Change]')]+f"""**[Pace of Change](../../index.html?lesson=37&revision={key}&at=0)** · {length}

{msg}

[Previous review · 3:46](pace-of-change.mp4) · [Edit notes](pacing/REVIEW.md) · [Answer animation](pacing/enter.mp4) · [Race and optional cut](pacing/race.mp4)

"""+intro[intro.index('**[Big Downside]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/37.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
