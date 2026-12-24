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
row=j['films'][13]
assert row['i']==14 and row['src']=='work-with-ai/evaluation-numbered/'+outfile.name
old=row['src'];new='work-with-ai/evaluation-dig-deeper/'+outfile.name
assert (E/row['previous']).read_bytes()==live.read_bytes()
priorLength=row['length']
note='Listen for one full second between “three-step process” and “Step 1.” The green 2 and Dig Deeper stay at the top until Make your move. Match the check to the task is now a subtitle.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
jumps=[[round(t+24906/48000,2) if t>37.75 else t,label.replace('Dig deeper if needed','Dig Deeper')] for t,label in row['jumps']]
jumps.extend([[35.83,'Pause before step 1'],[108.92,'Match the check to the task']])
row.update(src=new,priorReview=old,reviewKey='evaluationDigDeeperDone',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits14(),jumps=sorted(jumps))
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([116.15,149.72,164.91]):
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
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Evaluation Matters]')]+f'## [Evaluation Matters](evaluation-dig-deeper/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Beyond the First Answer]'):]
assert row['length']=='3:28' and len(lines)==59
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[13]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

