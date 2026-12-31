from detail import delta,at, O,B,src,w,sha,movie,master,vtt,rows,json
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
 d['beforeScanDetail']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeScanDetail']
length=clock(round(meta['seconds']))
msg='Compare two rectangular scan details at 1:21. The same small change is highlighted and magnified. At 2:06 the menu stays in place for a one-second pause before the camera moves in.'
jumps=[[round(t+(delta if t>=at/30 else 0),2),title] for t,title in b['jumps']]
jumps.insert(7,[124.0,'Pause before camera'])
edits=[[80.97,80.97,'Reframed both illustrated scans',30.23,prior],[round(at/30,2),round(at/30,2),'Extended the pause to one second',delta,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='upsideDetail39Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[x['start'],x['end'],x['duration']] for x in meta['edits']],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=23.8,pic=pic(movie,23.8,384),poster=pic(movie,23.8,784),proofTimes=[23.8,82,95,100,106,125.9,126.8,127.9,129,136,138.4,167,174,178])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Big Upside\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-39">');end=doc.index('</section>',a)
block=f'''<section id="lesson-39"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=39&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>39 · Big Upside</h2><strong>{length} · Updated</strong>
<p>{msg}</p>
'''
for t in [23.8,82,95,100,106,125.9,126.8,127.9,129,136,138.4,167]:
 earlier=t if t<at/30 else t-delta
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

[Previous review · 3:00](upside/big-upside.mp4) · [Edit notes](upside/detail/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-39)

"""+intro[intro.index('**[Where Will AI Land?]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/39.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
