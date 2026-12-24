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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/13.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
home=j['films'][11]
assert home['i']==12
home.update(installed='../../course-assets/prompting-matters/prompting-matters.mp4',localRelease='86b5f2171df3c3b67b74f048f59778abd769dc46')
assert (E/home['installed']).read_bytes()==(E/home['src']).read_bytes()
row=j['films'][12]
assert row['i']==13 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/context-original/'+outfile.name
baseline='work-with-ai/context-original/published.mp4'
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='Luke and Nate share one question on screen. The five sources light up as the narrator names them. The missing caption at 1:20 is back. Watch Nate add his pickup preference in a new chat, then see what happens when it scrolls out of view in a long conversation. The recap after the five sources is cut.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='contextStyleDone',workReview=True,oldLength='3:51',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits13(),jumps=[[0,'Calculator'],[12.94,'Two chats'],[16.44,'Same question'],[26.35,'Luke’s answer'],[39,'Nate’s answer'],[53.36,'Earlier in this chat'],[70.52,'Context window'],[80.42,'Five sources'],[87.95,'Current chat'],[93.05,'Optional sources'],[100.4,'Personalization'],[107.61,'Coding example'],[116.18,'Saved memory'],[131.38,'Projects'],[158.06,'Laptop assignment'],[166.49,'Different chat'],[172.19,'Restore the preference'],[179.94,'Long conversation'],[195.62,'Type it again'],[199.77,'Fresh chat'],[204.5,'Closing thought']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([46.85,99.69,198.46]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 13 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>13')
sheet=sheet[:p]+'<section><h2><b>13</b><span>Context Matters</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>14'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
def totals(s):
 return s.replace('Your Home Base and Questions Matter','Your Home Base, Questions Matter and Prompting Matters').replace('Four lessons remain in review','Three lessons remain in review').replace('4 shipped locally · 42 review cuts','5 shipped locally · 41 review cuts').replace('2,485 English cues',f"{sum(x['vtt'].count('-->') for x in j['films']):,} English cues")
data=totals(data)
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
md=totals(md)
txt=totals(txt).replace('?lesson=12','?lesson=13')
txt=txt[:txt.index('## [Context Matters]')]+f'Local release `86b5f217` is queued for batch deployment. [Shipping checks](../../../video-audit/prompting-matters-detail-2026-12-23/REVIEW.md)\n\n## [Context Matters](context-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Evaluation Matters]'):]
assert row['length']=='3:35' and len(lines)==58
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[11,12]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

