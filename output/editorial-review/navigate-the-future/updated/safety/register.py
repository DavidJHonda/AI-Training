from safety import O,B,src,w,sha,movie,master,vtt,rows,json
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
 d['beforeAnimation']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeAnimation']
length=clock(round(meta['seconds']))
msg='Follow one phone from a new voice feature to a fake call and a safe callback. The three risks now match the reading. The repeated sentence after the callback is gone. At 3:08 listen for the grading system, then at 3:27 hear why companies use red teams. Watch the same test boundary through both scenes.'
jumps=[[0,'Phone update'],[13.45,'Three risks'],[18.54,'Hard to Control'],[23,'Written rules'],[28.6,'Learned patterns'],[44.4,'Rewording'],[54.1,'Safety training'],[58.37,'Screening'],[63.5,'Human approval'],[79.21,'Bad Actors Cause Harm'],[92.6,'One opening'],[110.17,'Voice scam'],[119.85,'Cloned voice'],[130.5,'Fake call'],[142.88,'Call back'],[150,'More people'],[160.6,'AI Can Miss the Intent'],[168.5,'Safety test'],[188.26,'Test scores'],[193.75,'Boundary crossed'],[207.47,'Red teams'],[225.12,'Test again'],[236.17,'Closing']]
edits=[[x['output'],x['start'],label,x['duration'] or x['end']-x['start'],prior] for x,label in zip(meta['edits'],['Removed repeated warning','New narration about cheating','New introduction to red teams'])]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='downsideSafety38Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[x['start'],x['end'],x['duration']] for x in meta['edits']],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=118,pic=pic(movie,118,384),poster=pic(movie,118,784),proofTimes=[7,17,26,41,49,57,62,70,98,118,128,141,148,159,164,190,201,221,234,240])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Big Downside\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-38">');end=doc.index('</section>',a)
block=f'''<section id="lesson-38"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=38&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>38 · Big Downside</h2><strong>4:09 → {length}</strong>
<p>{msg}</p>
'''
for t in [7,17,27,42,57.5,62.4,70,99,118.4,128,141.5,148.5,159.1,164,190,196,201,220.85,234]:
 earlier=round(t+(0 if t<149.67 else 5.7333 if t<188.26 else 5.13 if t<191.77 else 4.4 if t<207.47 else 4),2)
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

[Previous review · 4:09](big-downside.mp4) · [Edit notes](safety/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-38)

"""+intro[intro.index('**[Big Upside]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/38.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
