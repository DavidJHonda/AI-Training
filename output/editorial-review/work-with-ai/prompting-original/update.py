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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/12.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
home=j['films'][10]
assert home['i']==11
home.update(installed='../../course-assets/questions-matter/questions-matter.mp4',localRelease='f110c4dc389e26f71a3e152fc7dce1dc9c4a35cb')
assert (E/home['installed']).read_bytes()==(E/home['src']).read_bytes()
row=j['films'][11]
assert row['i']==12 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/prompting-original/'+outfile.name
baseline='work-with-ai/prompting-original/published.mp4'
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='Each move keeps its heading as the prompt changes. Look for the full Common App request beside the wrench, the draft and assignment together, the lacrosse caption instructions and the stopping point for the Space Race paper. The recap after the essay example is gone. Two faint repeated sounds in the pauses have been softened.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='promptStyleDone',workReview=True,oldLength='3:29',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits12(),jumps=[[0,'Opening'],[13.74,'What AI knows'],[24.15,'Prompting'],[36.7,'Share your situation'],[46.6,'Essay opening'],[51.04,'Common App'],[61.21,'Give it the material'],[78.55,'Draft and assignment'],[86.23,'Unclear or generic?'],[88.87,'Describe the answer'],[100.77,'Lacrosse photo'],[108.47,'Full caption request'],[120.57,'One job at a time'],[141.27,'Space Race'],[149.27,'Thesis first'],[152.52,'Quick fact'],[172.49,'Briefing']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([59.4,118.7,150.65]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 12 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>12')
sheet=sheet[:p]+'<section><h2><b>12</b><span>Prompting Matters</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>13'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
def totals(s):
 return s.replace('Where AI Works Best and Your Home Base','Where AI Works Best, Your Home Base and Questions Matter').replace('Five lessons remain in review','Four lessons remain in review').replace('3 shipped locally · 43 review cuts','4 shipped locally · 42 review cuts').replace('2,481 English cues',f"{sum(x['vtt'].count('-->') for x in j['films']):,} English cues")
data=totals(data)
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
md=totals(md)
txt=totals(txt).replace('?lesson=11','?lesson=12')
txt=txt[:txt.index('## [Prompting Matters]')]+f'Local release `f110c4dc` is queued for batch deployment. [Shipping checks](../../../video-audit/questions-matter-detail-2026-12-23/REVIEW.md)\n\n## [Prompting Matters](prompting-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Context Matters]'):]
assert row['length']=='3:02' and len(lines)==51
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[10,11]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

