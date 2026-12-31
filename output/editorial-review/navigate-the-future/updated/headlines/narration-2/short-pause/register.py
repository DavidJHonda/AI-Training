"""Register only the shorter Loudest Voices cut, after the parent review."""
from shorten import out,src,w,sha,movie,master,vtt,rows,shift,json
from tracker import clock,sheet,E
import re
meta=json.loads((out/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
key=meta['sha256'][:12]
index=E/'index.html'
s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][35]
prior=str((src/movie.name).relative_to(E));now=str(movie.relative_to(E))
assert d['i']==36 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforePause']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes'))
b=d['beforePause']
length=clock(round(meta['seconds']))
msg='The pause after “What do these two have in common?” is now one second. All eight Narration-2 lines are unchanged.'
jumps=[[shift(t),name] for t,name in b['jumps'] if t!=89.6]
jumps.insert(6,[88.45,'Benefits and risks'])
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='pause36Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,editLog=[[88.2,88.2,'Shorter pause after the question',2,prior]],captionLines=[[0,meta['seconds'],1]],snapshotTime=shift(b['snapshotTime']),proofTimes=list(map(shift,b['proofTimes'])))
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Loudest Voices\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet
doc=path.read_text()
a=doc.index('<section id="lesson-36">');end=doc.index('</section>',a)
block=doc[a:end]
def replace_link(x):
 t=float(x[2]);t=shift(t) if x[1]!=key else t
 return 'lesson=36&amp;revision='+key+'&amp;at='+f'{t:g}'+x[3]+(clock(t) if x[4] else '')
block=re.sub(r'lesson=36&amp;revision=([a-f0-9]+)&amp;at=([0-9.]+)("\>Review · |"\>Review from the start ↗)(\d+:\d\d)?',replace_link,block)
block=block.replace(b['revised'],msg).replace('2:51 → 2:42','2:51 → '+length)
assert msg in block and key in block and b['layoutVersion'] not in block
info=E/'Review-cuts.md'
md=re.sub(r'^\| 36 \| .*$',f"| 36 | [Loudest Voices]({now}) | {length} | [Transcript](transcripts/36.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
notes=src.parents[1]/'REVIEW.md';intro=notes.read_text()
intro=intro.replace('The nine review cuts now run 29:39','The nine review cuts now run 29:37')
intro=intro[:intro.index('**[Loudest Voices]')]+f"""**[Loudest Voices](../../index.html?lesson=36&revision={key}&at=0)** · {length}

{msg}

[Previous timing · 2:42](headlines/narration-2/loudest-voices.mp4) · [Review the pause](../../index.html?lesson=36&revision={key}&at=85) · [Edit notes](headlines/narration-2/short-pause/REVIEW.md) · [Sources](headlines/REVIEW.md)

"""+intro[intro.index('**[Pace of Change]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/36.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
