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
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/16.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
row=j['films'][15]
old=row['src'];assert row['i']==16 and old=='work-with-ai/when-you-need-more.mp4'
new='work-with-ai/thinking-research/'+outfile.name
assert (E/row['previous']).resolve()==live.resolve() and live.exists()
priorLength=row['length']
note='Thinking & Research replaces When You Need More. Compare meeting notes with scheduling four teammates, then compare drive times with choosing a physics program. The new narration skips both extra lines. Watch for the two editors and the link from the report to a university website.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
jumps=[[0,'Regular chat'],[13,'Conflicting deadlines'],[19.77,'App and plan'],[25.17,'Thinking'],[29.72,'Less Thinking'],[37.41,'Meeting checklist'],[42.7,'More Thinking'],[55.03,'Video project'],[65.07,'Check both editors'],[74.03,'Research'],[82.68,'Drive from Dallas'],[89.79,'Choose a school'],[93.34,'Physics prompt'],[106.1,'Build a report'],[115.89,'Before trusting it'],[122.67,'Open the sources'],[133.61,'Two takeaways']]
row.update(title='Thinking & Research',src=new,priorReview=old,reviewKey='thinkingResearchDone',workReview=True,length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=[],jumps=jumps,snapshotTime=70.95)
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([24.35,71.75,91.46]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row.update(pic=img,poster=img)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 16 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
sheet=sheet.replace('8 updated cuts · 24 frames','9 updated cuts · 27 frames').replace('</main>','<section><h2><b>16</b><span>Thinking &amp; Research</span></h2><div class="grid">'+''.join(items)+'</div></section></main>')
lines=[backup(trans).splitlines()[0].replace('When You Need More',row['title'])]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
md=md.replace('When You Need More','Thinking & Research').replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
txt=txt.replace('These eight review copies','These nine review copies').replace('Beyond the First Answer is ready for review.', 'Beyond the First Answer and Thinking & Research are ready for review.')
txt+='\n## [Thinking & Research](thinking-research/thinking-and-research.mp4) · 2:22\n\n'+note+'\n'
cues=sum(x['vtt'].count('-->') for x in j['films'])
data=data.replace('2,498 English cues',f'{cues:,} English cues').replace('films.slice(7,15)','films.slice(7,16)').replace('Beyond the First Answer is ready for review.', 'Beyond the First Answer and Thinking & Research are ready for review.').replace(' Open When You Need More for a separate Thinking & Research narration preview. The previous video is still in place.','')
data=data.replace('function showEdits(d,pane){','function showEdits(d,pane){\n if(d.i===16)return;')
data=data.replace("o.label==='Visual direction'||(o.label==='Teaching point'&&d.i!==16)","d.i===16||o.label==='Visual direction'||o.label==='Teaching point'")
a=data.index("  const voice=el('p');",data.index(' if(d.i===16){'))
data=data[:a]+data[data.index("  const src=el('p','Physics course catalogs",a):]
oldVoice=E/'thinking-and-research-visuals.html'
backup(oldVoice)
redirect='<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=index.html?lesson=16&amp;revision=thinking"><title>Thinking &amp; Research</title><a href="index.html?lesson=16&amp;revision=thinking">Review Thinking &amp; Research</a></html>'
assert row['length']=='2:22' and len(lines)==47 and new in md and '2:23 ↗' not in data
print('Cues',cues)
outputs={oldVoice:redirect,index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[15]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

