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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/15.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
approved=j['films'][13]
approved.update(installed='../../course-assets/evaluation-matters/evaluation-matters.mp4',localRelease='6a7b6a7e1ee6443a04c12ec130b3cf613009b6cb')
assert (E/approved['src']).read_bytes()==(E/approved['installed']).read_bytes()
assert (E/approved['installed']).with_suffix('.en.vtt').read_text()==approved['vtt']
row=j['films'][14]
assert row['i']==15 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/beyond-original/'+outfile.name
prev='work-with-ai/beyond-original/published.mp4'
assert (E/prev).read_bytes()==live.read_bytes()
priorLength=row['length']
note='Watch the group revise its history project when a yearbook turns up new evidence. Each of the four moves appears when the student uses it. Both follow-up questions stay inside the AI reply. The mower, profit tiles and college example return from the published video. The profit example ends on the formula, and the rain question leads straight to the close.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
jumps=[[8.7,'History project'],[16.7,'Check the yearbook'],[31.1,'1 · Thought partner'],[43,'Summer business'],[65.6,'Read both questions'],[72.9,'2 · Learn with AI'],[85.9,'Mowing lawns'],[94.7,'Hear the response'],[100.6,'Calculate profit'],[108.3,'Profit formula'],[112,'3 · Find a place to start'],[130.75,'College prompt'],[150.5,'4 · Iterate with AI'],[166.1,'Early round'],[178.3,'Later round'],[190.25,'Test the plan'],[194.1,'Plan for rain']]
row.update(src=new,previous=prev,priorReview=old,reviewKey='beyondOriginalDone',workReview=True,oldLength='3:50',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits15(),jumps=jumps)
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([19.68,105.9,194.90]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 15 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>15')
sheet=sheet[:p]+'<section><h2><b>15</b><span>Beyond the First Answer</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('</section>',p)+len('</section>'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Beyond the First Answer]')]+'''Local release `6a7b6a7e` is queued for batch deployment. [Shipping checks](../../../video-audit/evaluation-matters-detail-2026-12-23/REVIEW.md)

## [Beyond the First Answer](beyond-original/beyond-the-first-answer.mp4) · 3:26

'''+note+'\n'
def shipped(t):
 return t.replace('Prompting Matters and Context Matters','Prompting Matters, Context Matters and Evaluation Matters').replace('Two lessons remain in review.', 'Beyond the First Answer is ready for review.')
txt=shipped(txt).replace('?lesson=14','?lesson=15&revision=original')
md=shipped(md)
cues=sum(x['vtt'].count('-->') for x in j['films'])
data=shipped(data).replace('6 shipped locally · 40 review cuts · 2,495 English cues',f'7 shipped locally · 39 review cuts · {cues:,} English cues')
assert row['length']=='3:26' and len(lines)==61 and cues==2499
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[13,14]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

