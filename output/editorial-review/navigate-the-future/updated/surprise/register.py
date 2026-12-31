from surprise import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
if meta['flags']:
 # Manual inspection only applies to this exact export. Preserve the detector report.
 assert meta['sha256']=='9912ef0976d929361faa920b17251cf0688d00406691214dc3ce531527fcddbe'
 assert meta['flags']==list(range(532,597))
 assert 'Frames 532–596' in (O/'REVIEW.md').read_text()
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][39]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==40 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeSurprise']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeSurprise']
length=clock(round(meta['seconds']))
msg='Two predictions open the lesson. Watch for the rat without a tail, then follow the move from voicemail alerts to conversation and the change in one Houston commute. At 2:09 a student gets an AI tutor. See if you can spot the mistake before the student explains it. The GPS example stays in the reading.'
jumps=[[0,'Two forecasts'],[14,'Hanoi'],[36.9,'No tail?'],[45.6,'The bounty'],[58.24,'What the city wanted'],[74.66,'Text messages'],[96.3,'Katy Freeway'],[112.72,'One commute'],[123.26,'Back to AI'],[129.32,'AI tutor'],[135.09,'Two predictions'],[147.72,'The prompt'],[155.03,'The jacket'],[164.38,'Check the answer'],[174.04,'Who’s teaching whom?'],[182.21,'A third route'],[190.17,'Closing']]
edits=[[0,0,'Two forecasts before Hanoi',13.94,prior],[13.94,0,'Hanoi and the bounty',60.72,prior],[74.66,99.96,'Texting becomes a conversation',21.64,prior],[96.3,146.2,'One commute after widening',26.96,prior],[123.26,173,'A student turns the tutor into a practice partner',66.68,prior],[189.94,204.15,'Original closing',7.15,prior]]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='twoForecasts40Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=[[0,204.15,189.94]],editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=13,pic=pic(movie,13,384),poster=pic(movie,13,784),proofTimes=[8.3,13,26.5,42,48.94,64,93.4,105.7,122.5,143.9,151.4,163.5,172.9,188,195,199])
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Where Will AI Land?\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-40">');end=doc.index('</section>',a)
block=f'''<section id="lesson-40"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=40&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>40 · Where Will AI Land?</h2><strong>{length} · Updated</strong>
<p>{msg}</p>
'''
block+=f'<div class="pair"><a href="{prior}#t=0">Earlier opening · 0:00<img alt="Earlier Hanoi opening" src="{pic(src,5)}"></a><a href="index.html?lesson=40&amp;revision={key}&amp;at=0">New opening · 0:00<img alt="Two predictions" src="{pic(movie,8)}"></a></div>'
for left,right in [(42,57.4),(93.4,122.5),(143.95,151),(163.97,173.2),(188,195)]:
 block+='<div class="pair">'
 for t in (left,right):
  block+=f'<a href="index.html?lesson=40&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a>'
 block+='</div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 40 \| .*$',f"| 40 | [Where Will AI Land?]({now}) | {length} | [Transcript](transcripts/40.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=sum(json.loads((E/x['src']).with_name('manifest.json').read_text())['seconds'] if x['i'] in (35,36,37,38,39,40,41) else json.loads((B/'manifest.json').read_text())[x['i']-35]['seconds'] for x in active if 35<=x['i']<=43)
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Where Will AI Land?]')]+f"""**[Where Will AI Land?](../../index.html?lesson=40&revision={key}&at=0)** · {length}

{msg}

[Previous review · 3:35](where-will-ai-land.mp4) · [Edit notes](surprise/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-40)

"""+intro[intro.index('**[AI Agents]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/40.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
