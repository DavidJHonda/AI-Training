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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/10.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
released=j['films'][8]
installed='../../course-assets/where-ai-works-best/where-ai-works-best.mp4'
assert released['src']=='work-with-ai/direct-opening/where-ai-works-best.mp4'
assert (E/installed).read_bytes()==(E/released['src']).read_bytes()
assert (E/installed).with_suffix('.en.vtt').read_text()==released['vtt']
released.update(installed=installed,localRelease='ed3a9f957ce53e9a75bae2b34e80a8616a25aedd')
row=j['films'][9]
assert row['i']==10 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/home-base/'+outfile.name
baseline='work-with-ai/home-base/published.mp4'
if not (E/baseline).exists():shutil.copy2(live,E/baseline)
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='The original burger comparison, app illustrations and closing return. We cut the board introduction and the aside about disagreement. At 2:36, two apps answer the same question. Check their prices against the railway ticket before Saturday’s fare is highlighted.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='homeBaseVisualDone',workReview=True,oldLength='3:10',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits10(),jumps=[[0,'Which app?'],[21,'Burger comparison'],[46.8,'Under the hood'],[68.1,'ChatGPT'],[87.2,'Claude'],[104.7,'Gemini'],[121.8,'Where they overlap'],[146.2,'Pick a home base'],[156.7,'Ask both apps'],[166,'Check the ticket'],[171.3,'The skills transfer']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([27.7,71.6,170.28]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 10 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>10')
sheet=sheet[:p]+'<section><h2><b>10</b><span>Your Home Base</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>11'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
data=data.replace('The opener shipped locally and is queued for batch deployment. Seven lessons remain in review.', 'The opener and Where AI Works Best shipped locally and are queued for batch deployment. Six lessons remain in review.')
md=md.replace('The Work With AI opener has shipped locally and awaits batch deployment.', 'The Work With AI opener and Where AI Works Best have shipped locally and await batch deployment.')
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt.replace('Only the opener has shipped locally.', 'The opener and Where AI Works Best have shipped locally.')
txt=txt[:txt.index('## [Your Home Base]')]+f'Local release `ed3a9f95` is queued for batch deployment. [Shipping checks](../../../video-audit/where-ai-works-best-detail-2026-12-23/REVIEW.md)\n\n## [Your Home Base](home-base/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Questions Matter]'):]
assert row['length']=='3:03' and len(lines)==48
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[8,9]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

