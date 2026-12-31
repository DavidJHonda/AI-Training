"""Replace just the Loudest Voices tracker entry after the short-pause revision."""
from build_pairs import out,src,w,sha,movie,master,vtt,rows,json,D
from tracker import clock,sheet,E,pic
import re
meta=json.loads((out/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert not meta['flags']
key=meta['sha256'][:12]
index=E/'index.html'
s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][35]
prior=str((src/movie.name).relative_to(E));now=str(movie.relative_to(E))
assert d['i']==36 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforePairs']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes'))
b=d['beforePairs']
length=clock(round(meta['seconds']))
msg='The poster introduction is gone. Each of the five examples keeps “Out of your hands” and “In your hands” together. Watch the emphasis shift as the narrator moves from what AI might do to what you can choose. The pause after the experts’ question is one second.'
jumps=[[0,'Start'],[85,'One-second pause'],[96.4,'What’s in your hands?'],[103.7,'Future jobs'],[112.6,'Pace of change'],[120,'AI output'],[127.3,'Working with others'],[137.25,'Headlines'],[144.97,'Closing']]
edits=[[103.63,103.63,'Removed poster introduction',100/30,prior],[103.73,107.06,'Five comparisons',41.25,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='hands36Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=125,pic=pic(movie,125,384),proofTimes=[9,27,39.8,50,64,76,85,94,109,118,125,134,144,150])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Loudest Voices\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet
doc=path.read_text()
a=doc.index('<section id="lesson-36">');end=doc.index('</section>',a)
block=doc[a:end].split('<div class="pair">')[0]
block=re.sub(r'(lesson=36&amp;revision=)[a-f0-9]+',lambda match:match[1]+key,block)
block=block.replace(b['revised'],msg).replace('2:51 → 2:40','2:40 → '+length)
assert msg in block and key in block and b['layoutVersion'] not in block
for t in [109,118,125,134,144]:
 earlier=round(t+100/30,2)
 block+=f'<div class="pair"><a href="{prior}#t={earlier}">Earlier · {clock(earlier)}<img alt="Earlier poster example" src="{pic(src/movie.name,earlier)}"></a>\n<a href="index.html?lesson=36&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="New comparison" src="{pic(movie,t)}"></a></div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 36 \| .*$',f"| 36 | [Loudest Voices]({now}) | {length} | [Transcript](transcripts/36.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=D.parent/'REVIEW.md';intro=notes.read_text()
secs=meta['seconds']+json.loads((D.parent/'voyage/manifest.json').read_text())['seconds']+sum(x['seconds'] for x in json.loads((D.parent/'manifest.json').read_text())[2:])
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Loudest Voices]')]+f"""**[Loudest Voices](../../index.html?lesson=36&revision={key}&at=0)** · {length}

{msg}

[Review the comparisons](../../index.html?lesson=36&revision={key}&at=101) · [Previous timing · 2:40](headlines/narration-2/short-pause/loudest-voices.mp4) · [Edit notes](headlines/hands/REVIEW.md) · [Sources](headlines/REVIEW.md)

"""+intro[intro.index('**[Pace of Change]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/36.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
