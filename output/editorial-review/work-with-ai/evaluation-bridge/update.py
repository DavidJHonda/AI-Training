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
assert row['i']==14 and row['src']=='work-with-ai/evaluation-original/'+outfile.name
old=row['src'];new='work-with-ai/evaluation-bridge/'+outfile.name
assert (E/row['previous']).read_bytes()==live.read_bytes()
priorLength=row['length']
note='At 0:34, the original narrator connects the two questions to the three steps. Listen for a full second after “Let’s focus on the quick review process.” At 2:05, the scale leads straight from “How much is riding on it?” into the checks. The earlier review cut keeps both recap lines for comparison.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
def shift(t):
 return round(t+(3.30 if t>=34.53 else 0)+(.657 if t>=56.34 else 0)-(6.167 if t>=128 else 0),2)
jumps=[[shift(t),name] for t,name in row['jumps'] if name!="Quick review"]
jumps.extend([[32.10,'Hear the bridge'],[57.45,'Quick review pause'],[123.01,'How much is riding on it?']])
row.update(src=new,priorReview=old,reviewKey='evaluationBridgeDone',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits14(),jumps=sorted(jumps))
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([122.46,36.50,186.41]):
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
txt=txt[:txt.index('## [Evaluation Matters]')]+f'## [Evaluation Matters](evaluation-bridge/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Beyond the First Answer]'):]
assert row['length']=='3:27' and len(lines)==59
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[13]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

