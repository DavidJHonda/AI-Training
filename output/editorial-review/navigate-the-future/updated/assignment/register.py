from assignment import O,B,src,w,sha,movie,master,vtt,rows,json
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
 d['beforeAssignment']=dict((k,d[k]) for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','revised','snapshotTime','proofTimes','timeline'))
b=d['beforeAssignment']
length=clock(round(meta['seconds']))
import numpy as np
i,r,c=meta['insert'],meta['resume'],meta['closing']
frames=np.fromfile(w/'clock.bin',np.int32)
def at(x):return round(np.where(frames>=round(x*30))[0][0]/30,2)
pending=not meta['pickup']
status=(f"Visual preview only from {clock(round(i))} to {clock(round(r))}. This section is silent while we wait for the Google AI Studio narration. " if pending else f"The delivery example now has narration from {clock(round(i))} to {clock(round(r))}. ")
msg=status+"The teacher’s tasks change, the reviews sort into folders and a broken cable exposes an error. Follow the late package to the customer’s doorstep and see which change the student recommends testing. The lab starts with five course reviews."
jumps=[[0,'Teacher'],[14.33,'First assignment'],[18.41,'Manager’s message'],[30.55,'Routine work'],[34.55,'Sorting by hand'],[43.67,'Sorting with AI'],[50.5,'Spot the error'],[55.34,'Judgment and decisions'],[70.7,'Compare fixes'],[83.23,'Time saved'],[94.27,'Automate'],[107.3,'Augment'],[122.54,'Ownership'],[127.36,'Building expertise'],[148.9,'Productivity and knowledge'],[164.95,'Read the review'],[177.43,'Compare notes'],[i,'Silent preview' if pending else 'New recommendation'],[at(304.15),'Missed deadline'],[at(308.9),'Proposed refund'],[at(315.41),'Checkout test'],[r+4.53,'Course lab'],[c,'Closing']]
timeline=[[0,382/30,0],[812/30,1010/30,0],[3076/30,3289/30,0],[4469/30,4665/30,0],[6256/30,6306/30,0],[6581/30,6581/30,r-i],[6873/30,7055/30,meta['seconds']-3.3-c]]
labels=['Open with how tasks change','Go straight to the assignment','Remove the repeated responsibility line','Go straight to ownership','Three seconds to think','Silent recommendation preview' if pending else 'New recommendation','Closing lines from one take']
edits=[[a,x[0],label,x[2],prior] for a,x,label in zip([0,14.33,83.2,122.53,175.56,i,c],timeline,labels)]
proof=[1.5,12,22,39,48,54,60,76,88,102,116,125,138,151,171,182,at(307.5),at(312.2),at(318.8),r+7,c+3,round(meta['seconds']-1.2,2)]
d.update(src=now,layoutVersion=key,previousReviewKey=b['reviewKey'],reviewKey='assignmentPreview42Done' if pending else 'assignment42Done',installedReview=prior,oldLength=b['length'],length=length,vtt=vtt.read_text(),revised=msg,jumps=jumps,timeline=timeline,editLog=edits,captionLines=[[0,meta['seconds'],1]],snapshotTime=at(308.24),pic=pic(movie,at(308.24),384),poster=pic(movie,at(308.24),784),proofTimes=proof)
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
block+=f'<div class="pair"><a href="{prior}#t=0">Earlier opening · 0:00<img alt="Earlier opening" src="{pic(src,5)}"></a><a href="index.html?lesson=42&amp;revision={key}&amp;at=0">New opening · 0:00<img alt="Teacher tasks" src="{pic(movie,8)}"></a></div>'
for left,right in [(22,48),(54,76),(103,118),(151,182),(at(308.24),at(319))]:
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

[Previous review · 3:58](work-changes.mp4) · [Edit notes](assignment/REVIEW.md) · [Compare scenes](../../navigate-the-future-updated-visuals.html#lesson-42)

"""+intro[intro.index('**[Where AI Lives]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/42.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[end:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,length,len(list(rows(vtt))))
