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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/11.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
home=j['films'][9]
assert home['i']==10
home.update(installed='../../course-assets/your-home-base/your-home-base.mp4',localRelease='4ddc9acb1bac811933823d650b52298d32f98eb6')
assert (E/home['installed']).read_bytes()==(E/home['src']).read_bytes()
row=j['films'][10]
assert row['i']==11 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/questions-original/'+outfile.name
baseline='work-with-ai/questions-original/published.mp4'
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='The library, search and AI sequence returns from the published version. The repeated explanation and two chart introductions are cut. Each quality stays in view while the first question changes into the stronger one. Watch the point guard, the first-period clock and the debate microphone for the full questions in the narrator’s words.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='questionStyleDone',workReview=True,oldLength='3:17',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits11(),jumps=[[0,'Opening'],[19.35,'Library'],[31.8,'Search'],[44.8,'AI'],[62.94,'Answers got cheap'],[73.55,'Open-minded'],[82.4,'Homework'],[92.45,'Specific'],[101.98,'Point guard'],[117.96,'On target'],[130.15,'First period'],[139.56,'Open-ended'],[146.63,'Debate team'],[156.6,'Closing thought']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([108.45,137.55,154.86]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 11 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>11')
sheet=sheet[:p]+'<section><h2><b>11</b><span>Questions Matter</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>12'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
data=data.replace('The opener and Where AI Works Best shipped locally and are queued for batch deployment. Six lessons remain in review.', 'The opener, Where AI Works Best and Your Home Base shipped locally and are queued for batch deployment. Five lessons remain in review.')
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
md=md.replace('The Work With AI opener and Where AI Works Best have shipped','The Work With AI opener, Where AI Works Best and Your Home Base have shipped')
txt=txt.replace('?lesson=9','?lesson=11').replace('The opener and Where AI Works Best have shipped locally.', 'The opener, Where AI Works Best and Your Home Base have shipped locally. Five lessons remain in review.')
txt=txt[:txt.index('## [Questions Matter]')]+f'Local release `4ddc9acb` is queued for batch deployment. [Shipping checks](../../../video-audit/your-home-base-detail-2026-12-23/REVIEW.md)\n\n## [Questions Matter](questions-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Prompting Matters]'):]
assert row['length']=='2:46' and len(lines)==44
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[9,10]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

