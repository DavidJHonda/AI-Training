from three import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert not meta['flags'] and meta['aacWithTiming']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][36]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==37 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeThree']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeThree']
length=clock(round(meta['seconds']))
msg='Watch the same three examples in AGI and ASI. The essay, equation and building are larger, the headings are smaller and the markers move farther to reach or pass the lower line. The narration and captions carry the explanation, including the qualification about testing for AGI.'
jumps=[[0,'Opening'],[9.4,'Press Enter'],[25.24,'Compare the dogs'],[42.27,'Context window'],[64.67,'Book a flight'],[78.97,'The race'],[96.03,'What improves?'],[104.4,'Why so fast?'],[109.6,'Better training'],[121.34,'More compute'],[137.7,'AI helps build AI'],[149.8,'What if AI ran the loop?'],[154.87,'1 · RSI'],[167.9,'2 · AGI'],[182.7,'3 · ASI'],[192.04,'Recap'],[200.6,'Closing']]
edits=[]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='paceThree37Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=176.7,pic=pic(movie,176.7,384),poster=pic(movie,176.7,784),proofTimes=[148,151,155,160.8,164.8,167.5,171,176.7,180,184,186,190,198.5,206])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Pace of Change\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-37">');end=doc.index('</section>',a)
block=f'''<section id="lesson-37"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=37&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>37 · Pace of Change</h2><strong>{length} · AGI and ASI · 2:48–3:12</strong>
<p>{msg}</p>
'''
for t in [171.35,174.2,176.67,180.8,186.6,190]:
 earlier=t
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

[Earlier visuals · 3:32](pacing/motion/futures/pace-of-change.mp4) · [Edit notes](pacing/motion/futures/three/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-37)

"""+intro[intro.index('**[Big Downside]'):]
assert s==index.read_text()
assert (E/'transcripts/37.txt').read_text()==transcript
for p,new in [(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
