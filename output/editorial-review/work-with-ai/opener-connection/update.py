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
assert row['i']==8 and row['src']=='work-with-ai/opener-goal/'+outfile.name
old=row['src'];new='work-with-ai/opener-connection/'+outfile.name
note='The photos stay side by side while the narrator explains why the results differ. The two students’ chats return in the same positions. Watch how “Ask one question at a time” changes the reply. The two practical steps and three questions follow.'
rec=json.loads(Path('manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
row.update(src=new,previous=old,workReview=True,oldLength=row['length'],length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=[[49.10,49.10,'Photo comparison',camera/30],[53.37,50.937,'Student comparison',round(chat/30,3)]],jumps=[[6,'Compare the replies'],[22,'See the sandwich'],[44,'Compare the photos'],[48,'What changed?'],[51,'Same AI, different results'],[57,'Give it a clear goal'],[59,'Check the answer'],[61,'Three questions'],[75,'Work with it']])
items=[]
with av.open(str(outfile)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([50.2,56.65,60.56]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  img=pic(m)
  if k==1:row['pic']=img
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 8 from {hm(t)} in a new tab"><div><img src="{img}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
p=sheet.index('<section><h2><b>08')
sheet=sheet[:p]+'<section><h2><b>08</b><span>Work With AI</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('<section><h2><b>09'):]
lines=[backup(trans).splitlines()[0]]
for cue in row['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);lines.append(hm(clock(t.split(' --> ')[0]))+'   '+words.replace('\n',' '))
data=data.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
md=md.replace('('+old+') | '+row['oldLength']+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Work With AI]')]+f'## [Work With AI](opener-connection/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Where AI Works Best]'):]
outputs={index:md,trans:'\n\n'.join(lines)+'\n',readme:txt,board:sheet,page:data}
for p in outputs:assert p.read_text()==backup(p)
for p,body in outputs.items():
 tmp=X/('staged-'+p.name);tmp.write_text(body);tmp.replace(p)

