from render import *
from io import BytesIO
import base64,html,hashlib
from PIL import ImageDraw
E=W.parent
ts=[[11.4,24.8,62.8],[28,69,104],[43,70,174],[109,131,156],[86,129,179],[57.8,99,199],[33,87,185],[85,211,220]]
changes=[
"Removed the two repeated setup passages. Compare two replies to the same study task, then look for the sandwich in the phone camera. All three closing questions remain.",
"Watch the code and draft earn different grades. Follow the same date from the notes into the study guide and check the scholarship deadline against the application.",
"Compare Saturday fares directly with the timetable. Look for the moment when the apps agree but the source says something different.",
"The quality stays above each example as the question changes. Follow the basketball play, the first-period question and the decision about joining debate.",
"Each move has one heading. Watch the student’s own instructions change in the essay, lacrosse caption and Space Race examples.",
"Compare Luke’s and Nate’s chats without an extra subtitle or footer. Watch the earlier message appear, then see which information the app can use.",
"The two questions appear with the narration. The checklist sits beside the answer, and the three choices stay next to the evidence.",
"The AI asks both follow-up questions inside its reply. Compare the two rounds of the summer business conversation, then watch what a rainy day does to sales."
]
def pic(m,w=900):
 b=BytesIO();m.resize((w,w*9//16),Image.Resampling.LANCZOS).save(b,'JPEG',quality=89)
 return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def capture(i,t):
 with av.open(str(file(i))) as c:
  v=c.streams.video[0];v.thread_count=3
  c.seek(int(t/v.time_base),stream=v)
  return next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
def hm(t):return f'{int(t)//60}:{int(t)%60:02d}'
def original(path):
 old=D/('before-'+path.name)
 if not old.exists():shutil.copy2(path,old)
 return old.read_text()
def transcript(f):
 out=[f['title']+'   /   Work With AI']
 for cue in f['vtt'].strip().split('\n\n')[1:]:
  stamp,text=cue.split('\n',1)
  out.append(hm(clock(stamp.split(' --> ')[0]))+'   '+text.replace('\n',' '))
 (E/'transcripts/08.txt').write_text('Be Smarter Than the Tool   /   Work With AI   /   Work With AI\n\n'+'\n\n'.join(out[1:])+'\n')
def update():
 records=json.loads((D/'manifest.json').read_text())
 page=E/'index.html'
 content=original(page);raw=content.split('cuts}=',1)[1].splitlines()[0][:-1];data=json.loads(raw)
 board=E/'work-with-ai-visuals.html';sheet=original(board)
 guide=E/'Review-cuts.md';md=original(guide)
 rows=[];grid=Image.new('RGB',(1152,1728))
 text=['# Work With AI · Layout review','[Open tracker](../index.html?lesson=8) · [Compare frames](../work-with-ai-visuals.html)','These eight review copies keep the navy course bar. Scenes extend to the bottom, with labels and examples placed where they are used. The previous review cuts remain available through the tracker. The course has not been updated.','The opener moves from the practical question to “Same tool, different results” and the photo example. The new cuts remove 8.6 seconds and 4.33 seconds. All other audio and caption tracks are unchanged.']
 for j,f in enumerate(data['films'][7:15]):
  i=j+8;rec=records[j];assert rec['id']==i and rec['sha256']==hashlib.sha256(file(i).read_bytes()).hexdigest()
  old=f['src'];f['previous']=old;f['src']='work-with-ai/simple/'+file(i).name
  f['oldLength']=f['length'];f['length']=hm(round(rec['seconds']));f['editLog']=[]
  f['vtt']=file(i).with_suffix('.en.vtt').read_text();f['revised']=changes[j]
  md=md.replace('('+old+') | '+f['oldLength']+' |','('+f['src']+') | '+f['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+f['src'][:-4]+'.en.vtt)')
  if i==8:
   f['editLog']=[[10.067,10.067,'Cut',8.6],[12.533,21.133,'Cut',4.333]]
   f['jumps']=[[6,'Compare the replies'],[22,'See the sandwich'],[44,'Compare the photos'],[49,'Frame the prompt'],[64,'Three questions']]
   transcript(f)
  if i==11:f['jumps']=[[92,'Open-minded'],[111,'Specific'],[137,'On target'],[158,'Open-ended']]
  if i==12:f['jumps']=[[44,'Share your situation'],[61,'Give it the material'],[98,'Describe the answer'],[130,'One job at a time'],[166,'Build the prompt']]
  if i==13:f['jumps']=[x for x in f['jumps'] if x[0]!=152]+[[153,'Add the missing detail']]
  if i==15:f['jumps'].insert(1,[79,'Read the AI follow-up'])
  f['jumps'].sort(key=lambda x:x[0])
  items=[]
  for k,t in enumerate(ts[j]):
   m=capture(i,t)
   if k==0:f['poster']=pic(m)
   if k==1:f['pic']=pic(m)
   grid.paste(m.resize((384,216),Image.Resampling.LANCZOS),(384*k,216*j))
   items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {hm(t)} in a new tab"><div><img src="{pic(m)}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
  rows.append(f'<section><h2><b>{i:02}</b><span>{html.escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
  text.append(f'## [{f["title"]}](simple/{file(i).name}) · {f["length"]}\n\n'+changes[j])
 grid.save(D/'contact.jpg',quality=92)
 sheet=sheet[:sheet.index('<section>')]+''.join(rows)+sheet[sheet.index('</main>'):]
 sheet=sheet.replace('9 review cuts · 27 frames','8 updated cuts · 24 frames')
 content=content.replace(raw,json.dumps(data,ensure_ascii=False).replace('</','<\\/'),1)
 content=content.replace("d.i===13&&o.label==='Trim'", "(d.i===13||d.i===8)&&o.label==='Trim'")
 content=content.replace("openFilm(1);","openFilm(Number(new URLSearchParams(location.search).get('lesson'))||1);")
 content=content.replace('The opener and eight lessons are ready for review. Follow Maya’s debate assignment from Questions Matter through Evaluation Matters.', 'Eight updated cuts through Beyond the First Answer. The last slot still holds the previous video while Thinking & Research awaits a new recording.')
 content=content.replace('for(const d of films.slice(7,16))over.append','for(const d of films.slice(7,15))over.append')
 content=content.replace("if(d.i===16){\n  const src", "if(d.i===16){\n  pane.prepend(el('p','Previous lesson only. Thinking & Research is awaiting a fresh NotebookLM recording.'));\n  const src")
 original(E/'transcripts/08.txt') if False else None
 original(W/'REVIEW.md')
 (W/'REVIEW.md').write_text('\n\n'.join(text)+'\n')
 board.write_text(sheet);guide.write_text(md);page.write_text(content)
if __name__=='__main__':
 original(E/'transcripts/08.txt')
 update()
