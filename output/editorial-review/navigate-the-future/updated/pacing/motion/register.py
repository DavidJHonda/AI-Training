from motion import O,B,src,w,sha,movie,master,vtt,rows,json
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
 d['beforeAnimation']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeAnimation']
length=clock(round(meta['seconds']))
msg='Press Enter in 2023 and 2026, watch pages drop out of view and follow the flight from advice to booking. The race leads into capability, speed and cost. At 1:44 listen for the direct transition to “Why so fast?” Look for a mislabeled dog, the zoom from one chip to a data center and the human code review.'
jumps=[[0,'Opening'],[9.4,'Press Enter'],[25.24,'Compare the dogs'],[42.27,'Context window'],[51.5,'Pages drop out'],[55.53,'A whole series'],[64.67,'Booking a flight'],[74.12,'Agents do the work'],[78.97,'The race'],[96.03,'What improves?'],[104.4,'Why so fast?'],[109.6,'Better training'],[121.34,'More compute'],[137.7,'AI helps build AI'],[149.8,'Possible futures'],[200.5,'Closing']]
edits=[[104.4,104.4,'Removed the sentence about limitations',5.1,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='paceMotion37Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[104.4,109.5,0]],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=85,pic=pic(movie,85,384),poster=pic(movie,85,784),proofTimes=[15,24,36,53,62,69,78.5,85,103,105,116,119,124,136,148,151,169,191,204])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Pace of Change\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-37">');end=doc.index('</section>',a)
block=f'''<section id="lesson-37"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=37&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>37 · Pace of Change</h2><strong>3:37 → {length}</strong>
<p>{msg}</p>
'''
for t in [23.5,52.12,62,78.5,86,103.75,105.5,116,135.85,148]:
 earlier=round(t+5.1,2) if t>=105.5 else t
 block+=f'<div class="pair"><a href="{prior}#t={earlier}">Earlier · {clock(earlier)}<img alt="Earlier scene" src="{pic(src,earlier)}"></a>\n<a href="index.html?lesson=37&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a></div>\n'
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

[Previous review · 3:37](pacing/pace-of-change.mp4) · [Edit notes](pacing/motion/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-37)

"""+intro[intro.index('**[Big Downside]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/37.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
