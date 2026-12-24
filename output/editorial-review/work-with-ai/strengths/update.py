from film import *
import shutil
X=root
outfile=movie
vtt=side
from publish import pic,hm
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
assert row['i']==9 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/strengths/'+outfile.name
note='Watch the code become a working course page, then see why the lesson draft earned a C−. The opening has an extra second to breathe. Each strength gets its own setting. The spoken essay and fundraiser examples are gone. Follow the train fare and hotel cost to see which choice fits the budget.'
rec=json.loads(Path('manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=old,workReview=True,oldLength=row['length'],length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits9(),jumps=[[8,'Opening pause'],[12,'Code becomes a course'],[18.4,'The lesson draft'],[28,'Test the button'],[33,'Reorder the lesson'],[51,'Reshape your material'],[68.5,'Explore possibilities'],[81,'Find what matters'],[96.8,'Work through problems'],[110,'The student decides']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([17.8,73.6,107.3]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==0:row['pic']=img
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 9 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>09')
sheet=sheet[:p]+'<section><h2><b>09</b><span>Where AI Works Best</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>10'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
md=md.replace('('+old+') | '+row['oldLength']+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Where AI Works Best]')]+f'## [Where AI Works Best](strengths/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Your Home Base]'):]
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
assert new[:-4]+'.en.vtt' in md
before=json.loads(raw)['films']
after=json.loads(data.split('cuts}=',1)[1].splitlines()[0][:-1])['films']
assert len(before)==len(after)==53 and [i for i,(a,b) in enumerate(zip(before,after)) if a!=b]==[8]
assert row['vtt'].count(' --> ')==rec['captions']==len(lines)-1
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

