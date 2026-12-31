from knowledge import O,B,src,w,sha,movie,master,vtt,rows,json
from tracker import clock,sheet,E,pic
import re
meta=json.loads((O/'manifest.json').read_text())
assert sha(movie)==meta['sha256'] and sha(master)==meta['master'] and sha(vtt)==meta['captions']
assert sha(src)==meta['source']
assert not meta['flags'],meta['flags']
key=meta['sha256'][:12]
index=E/'index.html';s=index.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][41]
prior=str(src.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==42 and d['src'] in (prior,now) and d['spaceReview']
if d['src']==prior:
 assert d['layoutVersion']==meta['source'][:12]
 d['beforeKnowledge']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeKnowledge']
length=clock(round(meta['seconds']))
import numpy as np
i,c=meta['insert'],meta['closing']
frames=np.fromfile(w/'clock.bin',np.int32)
def at(x):return round(np.where(frames>=round(x*30))[0][0]/30,2)
msg="At 1:30, reviews sort into folders under Automate while a balance weighs a refund against faster shipping under Augment. The clock labels match the narration. The new ending asks how to build knowledge, both on the job and in school. The cable review shows why knowing what customers care about helps you judge a fix. The earlier pause and delivery exercise are gone."
jumps=[j for j in b['jumps'] if j[0]<i]+[[i,'How do you build knowledge?'],[at(302.58),'1 · Learn on the job'],[at(306.43),'Read the reviews'],[at(315.05),'2 · Learn before the job'],[round(c,2),'Closing']]
overview=round(np.where(frames>=116.58*30)[0][0]/30,2)
jumps.append([overview,'Automate and Augment'])
jumps.sort()
timeline=[[i,round(224.43333333333334-3.3,4),meta['seconds']-3.3-i]]
edits=[[83.23,83.23,'Match the clock labels to the narration',0,prior],[overview,overview,'Illustrate Automate and Augment side by side',0,prior],[i,i,'New ending with two ways to build judgment',timeline[0][2],prior]]
proof=[1.5,12,22,39,48,54,60,76,85,88,90.25,91.3,92.7,94.08,94.48,102,116,125,138,151,159,at(301),at(304),at(308),at(312.7),at(317.8),at(322.2),round(c+3.35,2),round(meta['seconds']-1.2,2)]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='knowledgeTerms42Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=at(312.7),pic=pic(movie,at(312.7),384),poster=pic(movie,at(312.7),784),proofTimes=proof)
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Work Changes\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(vtt))+'\n'
path=E/sheet;doc=path.read_text()
a=doc.index('<section id="lesson-42">');end=doc.index('</section>',a)
block=f'''<section id="lesson-42"><nav><a href="#">↑ All nine</a><a href="index.html?lesson=42&amp;revision={key}&amp;at=0">Review from the start ↗</a></nav>
<h2>42 · Work Changes</h2><strong>{length} · Updated</strong>
<p>{msg}</p>
'''
block+=f'<div class="pair"><a href="{prior}#t=85">Earlier clock · 1:25<img alt="Earlier clock" src="{pic(src,85)}"></a><a href="index.html?lesson=42&amp;revision={key}&amp;at=85">Revised clock · 1:25<img alt="Revised clock" src="{pic(movie,85)}"></a></div>'
for left,right in [(22,48),(54,76),(92.7,118),(151,166),(at(312.7),at(322.3))]:
 block+='<div class="pair">'
 for t in (left,right):
  block+=f'<a href="index.html?lesson=42&amp;revision={key}&amp;at={t}">Review · {clock(t)}<img alt="Revised scene" src="{pic(movie,t)}"></a>'
 block+='</div>\n'
info=E/'Review-cuts.md'
md=re.sub(r'^\| 42 \| .*$',f"| 42 | [Work Changes]({now}) | {length} | [Transcript](transcripts/42.txt) · [VTT]({vtt.relative_to(E)}) |",info.read_text(),flags=re.M)
active=[x for x in data['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
notes=B/'REVIEW.md';intro=notes.read_text()
secs=sum(json.loads((E/x['src']).with_name('manifest.json').read_text())['seconds'] if x['i'] in (35,36,37,38,39,40,41,42) else json.loads((B/'manifest.json').read_text())[x['i']-35]['seconds'] for x in active if 35<=x['i']<=43)
intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {clock(round(secs))}',intro)
intro=intro[:intro.index('**[Work Changes]')]+f"""**[Work Changes](../../index.html?lesson=42&revision={key}&at=0)** · {length}

{msg}

[Previous review · 3:44](assignment/work-changes.mp4) · [Edit notes](knowledge/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-42)

"""+intro[intro.index('**[Where AI Lives]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/42.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
