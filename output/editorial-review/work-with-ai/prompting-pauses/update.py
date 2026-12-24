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
row=j['films'][11]
assert row['i']==12 and row['src']=='work-with-ai/prompting-original/'+outfile.name
old=row['src'];new='work-with-ai/prompting-pauses/'+outfile.name
baseline='work-with-ai/prompting-original/published.mp4'
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='There is a one-second pause after each of the first three moves. The finished prompt stays on screen until the next move begins. Use the pause buttons below to hear each transition with a short lead-in. The wording and examples are unchanged.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='promptPausesDone',workReview=True,oldLength='3:29',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits12(),jumps=[[0,'Opening'],[13.74,'What AI knows'],[24.15,'Prompting'],[36.7,'Share your situation'],[46.6,'Essay opening'],[51.04,'Common App'],[57.6,'Pause after move 1'],[61.23,'Give it the material'],[78.66,'Draft and assignment'],[85.96,'Pause after move 2'],[89.38,'Describe the answer'],[101.44,'Lacrosse photo'],[109.14,'Full caption request'],[117.61,'Pause after move 3'],[121.58,'One job at a time'],[142.14,'Space Race'],[150.14,'Thesis first'],[153.39,'Quick fact'],[173.36,'Briefing']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([60.75,88.87,121.03]):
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
data=data.replace('d.reviewKey?m.homeBaseVisualDone','d.reviewKey?m.promptStyleDone||m.homeBaseVisualDone')
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Prompting Matters]')]+f'## [Prompting Matters](prompting-pauses/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Context Matters]'):]
assert row['length']=='3:03' and len(lines)==51
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[11]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

