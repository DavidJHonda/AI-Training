from upside import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert not meta['flags'] and sha(src)==meta['source']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][38]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==39 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeIllustrations']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeIllustrations']
length=clock(round(meta['seconds']))
msg='Watch the four illustrations grow out of the calculator. Compare the two scans before the ring appears. The phone reads the menu, then the story goes straight to the flood warning. The four illustrations return together at the close.'
jumps=[[0,'Opening'],[14.93,'Four examples'],[30,'Investigate disease'],[58.3,'AlphaFold'],[80.97,'Compare the scans'],[99.1,'AI flags an area'],[111.2,'Read a menu'],[134.75,'Phone readout'],[137.5,'Prepare for a flood'],[164.64,'Common thread'],[169.37,'Closing']]
edits=[[137.5,137.5,'Cut the photo example and summary after the phone readout',9.3,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='upsideIllustrations39Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[x['start'],x['end'],x['duration']] for x in meta['edits']],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=23.8,pic=pic(movie,23.8,384),poster=pic(movie,23.8,784),proofTimes=[12.7,23.8,45.8,75,87,100,106,118.5,135.4,137.9,151,161,166,174,178])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Big Upside\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-39">');end=doc.index('</section>',a)
block=f'''<section id="lesson-39"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=39&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>39 · Big Upside</h2><strong>3:09 → {length}</strong>
<p>{msg}</p>
'''
for t in [12.75,23.8,45,73.2,86,100,107,118.5,135.4,150,162.9,166.4]:
 earlier=t if t<137.5 else t+9.3
 block+=f'<div class="pair"><a href="{prior}#t={earlier}">Earlier · {clock(earlier)}<img alt="Earlier scene" src="{pic(src,earlier)}"></a>\n<a href="index.html?lesson=39&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a></div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 39 \| .*$',f"| 39 | [Big Upside]({now}) | {length} | [Transcript](transcripts/39.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=meta['seconds']+sum(json.loads((B/k/'manifest.json').read_text())['seconds'] for k in ['voyage','headlines/hands','pacing/motion/futures/three/recap','safety/callback/inspection'])+sum(x['seconds'] for x in json.loads((B/'manifest.json').read_text())[5:])
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Big Upside]')]+f"""**[Big Upside](../../index.html?lesson=39&revision={key}&at=0)** · {length}

{msg}

[Previous review · 3:09](big-upside.mp4) · [Edit notes](upside/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-39)

"""+intro[intro.index('**[Where Will AI Land?]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/39.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
