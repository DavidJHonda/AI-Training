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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/09.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
row=j['films'][8]
assert row['i']==9 and row['src']=='work-with-ai/original-style/'+outfile.name
old=row['src'];new='work-with-ai/direct-opening/'+outfile.name
baseline='work-with-ai/original-style/published.mp4'
if not (E/baseline).exists():shutil.copy2(live,E/baseline)
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='The video now opens with “AI does some things better than others.” The narrator pauses for half a second before the course example. The rest of the animation is unchanged. This cut is the visual reference for the remaining Work With AI lessons.'
rec=json.loads(Path('manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='directOpeningDone',workReview=True,oldLength='2:54',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits9(),jumps=[[0,'Opening idea']]+[[round(at-skip/30,3),label] for at,label in row['jumps'][1:]])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([1.85,8.12,29.57]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 9 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>09')
sheet=sheet[:p]+'<section><h2><b>09</b><span>Where AI Works Best</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>10'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
data=data.replace('Seven lessons remain in review. Each has a separate review checkmark.', 'Seven lessons remain in review. Where AI Works Best is the visual reference for the rest of this section. Each lesson has a separate review checkmark.')
data=data.replace('d.reviewKey?m.workReviewDone||m.reviewCutDone:', 'd.reviewKey?m.originalStyleDone||m.workReviewDone||m.reviewCutDone:')
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Where AI Works Best]')]+f'## [Where AI Works Best](direct-opening/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Your Home Base]'):]
txt=txt.replace('These eight review copies', '**Visual reference for the remaining lessons** · [Where AI Works Best, 2:18](direct-opening/where-ai-works-best.mp4) · [Production guide](../../../scripts/video/EDIT-SPEC.md#work-with-ai-visual-reference)\n\nThese eight review copies')
assert row['length']=='2:18' and row['jumps'][0][0]==0 and len(lines)==40
assert 'AI does some things better than others.' in lines[1]
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[8]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

