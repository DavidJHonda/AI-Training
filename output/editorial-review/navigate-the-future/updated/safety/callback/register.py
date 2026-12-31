from callback import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert not meta['flags'] and sha(src)==meta['source']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][37]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==38 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeCallback']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeCallback']
length=clock(round(meta['seconds']))
msg='After the callback advice at 2:29, listen for the direct transition to idea three. The safety test stays on screen throughout the red team introduction. The magnifying glass appears at 3:22, after the sentence ends.'
jumps=[[round(t if t<149.6 else t-10.8,2),title] for t,title in b['jumps'] if title!='More people']
jumps.insert(-2,[202.1,'Red team inspection'])
edits=[[149.6,149.6,'Removed the recap about scams',10.8,prior],[196.57,207.37,'Held the safety test through the introduction',5.53,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='downsideCallback38Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[x['start'],x['end'],x['duration']] for x in meta['edits']],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=118,pic=pic(movie,118,384),poster=pic(movie,118,784),proofTimes=[118,148,149.72,150,157,179,195,197,201.75,202.34,208,225,229,233])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Big Downside\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-38">');end=doc.index('</section>',a)
block=f'''<section id="lesson-38"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=38&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>38 · Big Downside</h2><strong>4:05 → {length}</strong>
<p>{msg}</p>
'''
for t,earlier in [(148.5,148.5),(151,151),(197.5,208.3),(201.75,212.55),(203.1,213.9)]:
 block+=f'<div class="pair"><a href="{prior}#t={earlier}">Earlier · {clock(earlier)}<img alt="Earlier scene" src="{pic(src,earlier)}"></a>\n<a href="index.html?lesson=38&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a></div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 38 \| .*$',f"| 38 | [Big Downside]({now}) | {length} | [Transcript](transcripts/38.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=meta['seconds']+sum(json.loads((B/k/'manifest.json').read_text())['seconds'] for k in ['voyage','headlines/hands','pacing/motion/futures/three/recap'])+sum(x['seconds'] for x in json.loads((B/'manifest.json').read_text())[4:])
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Big Downside]')]+f"""**[Big Downside](../../index.html?lesson=38&revision={key}&at=0)** · {length}

{msg}

[Previous review · 4:05](safety/big-downside.mp4) · [Edit notes](safety/callback/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-38)

"""+intro[intro.index('**[Big Upside]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/38.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
