from build_opener import *
from publish import pic,hm
import hashlib
E=W.parent
def backup(p):
 b=X/('before-'+p.name)
 if not b.exists():shutil.copy2(p,b)
 return b.read_text()
page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md';trans=E/'transcripts/08.txt'
data=backup(page);sheet=backup(board);md=backup(index);txt=backup(readme)
raw=data.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
row=j['films'][7]
assert row['i']==8 and row['src']=='work-with-ai/simple/'+outfile.name
old=row['src'];new='work-with-ai/opener/'+outfile.name
note='The phone comparison now leads straight back to AI. Listen for “The same goes for AI” at 0:49. The three questions follow immediately. The goal-setting and fact-checking preview is gone.'
rec=json.loads(Path('manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=old,workReview=True,oldLength=row['length'],length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=[[49.033,49.033,'Shorter transition',round(delta,3)]],jumps=[[6,'Compare the replies'],[22,'See the sandwich'],[44,'Compare the photos'],[48,'Back to AI'],[51,'Three questions'],[65,'Work with it']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([11.4,47.7,50.49]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k<2:row['pic' if k else 'poster']=img
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 8 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>08')
sheet=sheet[:p]+'<section><h2><b>08</b><span>Work With AI</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>09'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
data=data.replace('The opener and seven revised lessons are ready. The seven lessons have fresh review checkmarks.', 'The revised opener and seven lessons are ready for review. Each has a separate review checkmark.')
md=md.replace('('+old+') | '+row['oldLength']+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('The opener moves')]+'''The opener and seven lessons use edited course recordings. Each has updated captions, a transcript and a separate review checkmark.

## [Work With AI](opener/work-with-ai-opener.mp4) · 1:16

'''+note+'\n\n'+txt[txt.index('## [Where AI Works Best]'):]
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)
import preview
