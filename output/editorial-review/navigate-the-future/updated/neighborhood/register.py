from neighborhood import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert not meta['flags'],meta['flags']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][42]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==43 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeNeighborhood']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeNeighborhood']
length=clock(round(meta['seconds']))
import numpy as np
def at(t):return round(int(np.searchsorted(frames,round(t*30)))/30,2)
frames=np.fromfile(w/'clock.bin',np.int32)
msg="Look for the $38 train ticket before AI answers. Follow the growing calculation count from one token to a conversation, then pull back from a GPU to a full server hall. Four scenes show what changes for neighbors. The example rate stays on screen during the calculation count. There’s an extra second after “a small city” before the neighborhood question. You’ll hear the Berkeley Lab attribution without a second label on screen."
jumps=[[at(t),title] for t,title in [(0,'One file'),(22.4,'March expenses'),(46.8,'Tokens'),(84.7,'Calculations'),(101.7,'Example rate'),(108.7,'Compute'),(125,'Data center'),(135.72,'Server racks'),(139.36,'Inside the hall'),(144,'Football fields'),(150.27,'Pause after the comparison'),(150.3,'Neighbors'),(153.65,'1 · Electricity'),(164.75,'2 · Cooling water'),(173.25,'New water narration'),(180.4,'3 · Noise'),(190.7,'4 · Permanent jobs'),(208.5,'How companies respond'),(219.4,'Closing')]]
timeline=[[13.67,74,at(74)-13.67],[150.30,150.30,1],[153.5,153.5,14/30],[173.97,180.23,185/30],[200.1,6254/30,0]]
edits=[[13.67,13.67,'Shorter cloud and vector explanation',at(74)-13.67,prior],[at(84.7),84.7,'Animated calculations',0,prior],[at(135.7),142,'Racks before the football fields',8.3,prior],[at(144),135.7,'Data center footprint',6.3,prior],[at(150.3)-1,150.3,'Pause before the neighborhood question',1,prior],[at(153.65),153.65,'Four neighborhood scenes',0,prior],[at(173.97),173.97,'Fresh water recording',185/30,prior],[at(208.47),200.1,'Cut the summary before the company response',0,prior]]
proof=list(map(at,[1.65,9,12,20.6,27,40,45,56,80,93.9,100,104,111,122,133,138,143.3,147.3,150.27,150.5,158,163,171,178.5,188,195,199,218,224.5]))+[round(meta['seconds']-1.4,2)]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='neighborhood43Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=at(188),pic=pic(movie,at(188),384),poster=pic(movie,at(188),784),proofTimes=proof)
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Where AI Lives\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-43">');end=doc.index('</section>',a)
block=f'''<section id="lesson-43"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=43&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>43 · Where AI Lives</h2><strong>{length} · Updated</strong>
<p>{msg}</p>
'''
for old,new,title in [(52,40,'March expenses'),(104,104,'Calculation count'),(148,143.2,'Inside the data center'),(157,157,'Electricity'),(177,178,'Cooling'),(187,187,'Noise'),(198,198,'Jobs'),(216,218,'How companies respond')]:
 t=at(new)
 block+=f'<div class="pair"><a href="{prior}#t={old}">Earlier · {clock(old)}<img alt="Previous {title}" src="{pic(src,old)}"></a><a href="index.html?lesson=43&amp;revision={key}&amp;at={t}">{title} · {clock(t)}<img alt="Revised {title}" src="{pic(movie,t)}"></a></div>'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 43 \| .*$',f"| 43 | [Where AI Lives]({now}) | {length} | [Transcript](transcripts/43.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=sum(json.loads((E/x['src']).with_name('manifest.json').read_text())['seconds'] if x['i'] in (35,36,37,38,39,40,41,42,43) else json.loads((B/'manifest.json').read_text())[x['i']-35]['seconds'] for x in active if 35<=x['i']<=43)
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Where AI Lives]')]+f"""**[Where AI Lives](../../index.html?lesson=43&revision={key}&at=0)** · {length}

{msg}

[Previous review · 3:50](where-ai-lives.mp4) · [Edit notes](neighborhood/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-43)

"""+intro[intro.index('## Production notes'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/43.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
