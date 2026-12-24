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
assert row['i']==9 and row['src']=='work-with-ai/strengths/'+outfile.name
old=row['src'];new='work-with-ai/original-style/'+outfile.name
baseline='work-with-ai/original-style/published.mp4'
if not (E/baseline).exists():shutil.copy2(live,E/baseline)
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='Rebuilt from the published animation. The A+ and C− appear separately. Watch the button load and the draft change order. Follow “2 cells” into the study guide and see which route fits $30. The opening has an extra second. We cut the screen direction, extra examples, experiment and training list. The original narrator closes with “Same AI. Different jobs. Different results.”'
rec=json.loads(Path('manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=baseline,priorReview=old,reviewKey='originalStyleDone',workReview=True,oldLength='2:54',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits9(),jumps=[[8,'Opening pause'],[12,'Course code'],[18.5,'Lesson draft'],[28,'Does this button work?'],[33.8,'Does the lesson flow?'],[51,'Reshape your material'],[60.3,'Notes to study guide'],[68.5,'Explore possibilities'],[81,'Find what matters'],[96.8,'Work through problems'],[108.7,'Trip on a budget'],[140,'Same AI, different jobs']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([17.85,39.3,113.55]):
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
data=data.replace("function reviewed(d){return !!mem[d.i]?.[d.workReview?'workReviewDone':d.revised?'reviewCutDone':'done']}", """function reviewKey(d){return d.reviewKey || (d.workReview?'workReviewDone':d.revised?'reviewCutDone':'done')}
function reviewed(d){return !!mem[d.i]?.[reviewKey(d)]}""")
data=data.replace('[d.workReview?"workReviewDone":d.revised?"reviewCutDone":"done"]:done.checked','[reviewKey(d)]:done.checked')
data=data.replace("const old=el('a','Compare with the previous video ↗');","const old=el('a',d.priorReview?'Compare with the published video ↗':'Compare with the previous video ↗');")
data=data.replace("if(d.round2&&[36,38,43].includes(d.i)){","""if(d.priorReview){
   const old=el('a','Open the earlier review cut ↗');old.href=d.priorReview;old.target='_blank';old.rel='noopener';pane.append('   ·   ',old);
 }
 if(d.round2&&[36,38,43].includes(d.i)){""")
data=data.replace("if((d.workReview?m.reviewCutDone:m.done)&&!d.detail)", "if((d.reviewKey?m.workReviewDone||m.reviewCutDone:d.workReview?m.reviewCutDone:m.done)&&!d.detail)")
data=data.replace("a.href=d.workReview?d.previous:d.published||d.previous;","a.href=d.priorReview||(d.workReview?d.previous:d.published||d.previous);")
md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Where AI Works Best]')]+f'## [Where AI Works Best](original-style/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Your Home Base]'):]
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[8]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

