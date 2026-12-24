from film import *
import shutil
X=root
outfile=movie
vtt=side
from io import BytesIO
import base64
def pic(m,w=900):
 b=BytesIO();m.resize((w,w*9//16),Image.Resampling.LANCZOS).save(b,'JPEG',quality=89)
 return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def hm(t):return f'{int(t)//60}:{int(t)%60:02d}' 
import hashlib
E=W.parent
def backup(p):
 b=X/('before-'+p.name)
 if not b.exists():shutil.copy2(p,b)
 return b.read_text()
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/14.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
home=j['films'][12]
assert home['i']==13
home.update(installed='../../course-assets/context-matters/context-matters.mp4',localRelease='3c7063bdbcabb44af9b81d3c5e963bf4676818de')
assert (E/home['installed']).read_bytes()==(E/home['src']).read_bytes()
row=j['films'][13]
assert row['i']==14 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/evaluation-original/'+outfile.name
baseline='work-with-ai/evaluation-original/published.mp4'
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='Listen for the one-second pause after the unworkable plan. Each question appears when you hear it. Quick review stays above Read, Understand and Validate. Look for the missing third outing and prices. In Make your move, the answer goes into a plan, gets corrected and checked, or gives way to checking with the box office.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='evaluationStyleDone',workReview=True,oldLength='3:35',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits14(),jumps=[[0,'Confident answers'],[11.52,'Right but useful?'],[18.47,'Three ways to fall short'],[22.08,'Hear the pause'],[30.8,'Two questions'],[34.83,'Three steps'],[54.29,'Quick review'],[56.58,'Read'],[64.42,'Understand'],[75.7,'Validate'],[82.28,'Missing prices'],[97.74,'A closer look'],[112.06,'Weigh the stakes'],[133.77,'Check sources'],[147.83,'Challenge the answer'],[162.58,'Check the math'],[172.2,'Make your move'],[176.7,'Use it'],[181.89,'Fix it'],[186.36,'Check the total'],[189.11,'Walk away'],[196.91,'Closing thought']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([118.51,33.81,188.62]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 14 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>14')
sheet=sheet[:p]+'<section><h2><b>14</b><span>Evaluation Matters</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>15'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
def totals(s):
 return s.replace('Questions Matter and Prompting Matters','Questions Matter, Prompting Matters and Context Matters').replace('Three lessons remain in review','Two lessons remain in review').replace('5 shipped locally · 41 review cuts','6 shipped locally · 40 review cuts').replace('2,489 English cues',f"{sum(x['vtt'].count('-->') for x in j['films']):,} English cues")
data=totals(data)
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
md=totals(md)
txt=totals(txt).replace('?lesson=13','?lesson=14')
txt=txt[:txt.index('## [Evaluation Matters]')]+f'Local release `3c7063bd` is queued for batch deployment. [Shipping checks](../../../video-audit/context-matters-detail-2026-12-23/REVIEW.md)\n\n## [Evaluation Matters](evaluation-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Beyond the First Answer]'):]
assert row['length']=='3:29' and len(lines)==59
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[12,13]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

