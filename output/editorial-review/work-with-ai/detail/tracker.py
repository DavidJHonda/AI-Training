from build_detail import *
from publish import hm,pic
import hashlib,html,shutil
E=W.parent
guide={
9:("The narrator opens with “AI does some things better than others.” Follow the date into the study guide and choose what to give up on the trip. The experiment and training inventory are gone. The new close uses the narrator’s earlier comparison.",[(8,"What AI does well"),(13,"Compare the grades"),(50,"Turn notes into a guide"),(68,"Choose an essay angle"),(87,"Verify the deadline"),(102,"Test the budget"),(145,"Same AI, different jobs")],[27,58,148.9]),
10:("Both apps quote the same fare. Check it against Saturday’s price in the railway table. The line about disagreement is gone.",[(66,"Meet the apps"),(156,"Ask about Saturday"),(164,"Compare the answers"),(167,"Check the fare table")],[43,70,169]),
11:("The opening goes straight to “Answers got cheap. Questions didn’t.” Each quality keeps its heading as the student revises the question. Read the full first-period and debate questions.",[(61,"Where the work changed"),(73,"Open-minded"),(92,"Specific"),(118,"On target"),(139,"Open-ended")],[114,137,154]),
12:("Each move keeps its heading while the prompt changes. Read the essay opening with the assignment, the complete caption instructions and the request to work on the thesis first. The extra recap after move two is gone.",[(36,"Share your situation"),(61,"Give it the material"),(81,"Read the essay prompt"),(88,"Describe the answer"),(120,"One job at a time"),(157,"Build the prompt")],[86,118,150]),
13:("Trace the five sources as the narrator names them. Watch Nate add his pickup preference to a new chat, then restore the same detail when it falls out of a long chat.",[(12,"Two chats, one question"),(55,"Nate’s earlier message"),(80,"Five sources"),(117,"Compare saved memory"),(151,"Add the missing detail"),(166,"A new chat"),(179,"One long chat"),(195,"Restore the preference")],[58,99.6,198.5]),
14:("There’s a one-second pause before the two questions. The quick review keeps its introduction. Watch the student use a correct answer, fix the arithmetic, check it again and take a different question to a teacher.",[(24,"Pause and reflect"),(31,"Two questions"),(54,"Quick review"),(76,"Check the outings"),(172,"Make your move"),(182,"Fix the calculation"),(189,"Ask a teacher")],[34,87,194]),
15:("A yearbook changes the group’s history claim. The four moves appear as the student uses them. Both questions are inside the reply. The profit recap is shorter. When rain threatens a sixth lawn, the student keeps Friday open.",[(9,"Revise the history claim"),(31,"Explore summer jobs"),(65,"Read both questions"),(86,"Calculate profit"),(130,"Find a starting point"),(166,"Early round"),(178,"Read the revised plan"),(194,"Plan for rain")],[21,70,197])}
def capture(i,t):
 with av.open(str(target(i))) as c:
  v=c.streams.video[0];v.thread_count=3
  c.seek(int(t/v.time_base),stream=v)
  return next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
def backup(p):
 b=X/('before-'+p.name)
 if not b.exists():shutil.copy2(p,b)
 return b.read_text()
def update():
 page=E/'index.html';board=E/'work-with-ai-visuals.html';index=E/'Review-cuts.md';readme=W/'REVIEW.md'
 content=backup(page);sheet=backup(board);md=backup(index)
 txt=backup(readme).split('## [Where AI Works Best]')[0].replace('Layout review','Detailed review').replace('?lesson=8','?lesson=9').replace('All other audio and caption tracks are unchanged.','The seven lessons below use edited versions of the original recordings. Each has updated captions, a transcript and its own review checkmark.')
 raw=content.split('cuts}=',1)[1].splitlines()[0][:-1];data=json.loads(raw)
 assert content==page.read_text()
 rows=[];outputs={};grid=Image.new('RGB',(1152,1512))
 for rec in json.loads((X/'manifest.json').read_text()):
  i=rec['id'];f=data['films'][i-1];src=target(i)
  assert f['i']==i and rec['sha256']==hashlib.sha256(src.read_bytes()).hexdigest()
  old=f['src'];assert old=='work-with-ai/simple/'+src.name
  note,jumps,ts=guide[i]
  f.update(previous=old,src='work-with-ai/detail/'+src.name,oldLength=f['length'],length=hm(round(rec['seconds'])),vtt=src.with_suffix('.en.vtt').read_text(),revised=note,jumps=jumps,workReview=True,editLog=log(i))
  if i==9:f['editLog'][-1][-1]=1.7
  if i==15:
   for x in f['notes']:
    if x[0]=='Try a trim':x[1:3]=['2:37–2:46',157]
  md=md.replace('('+old+') | '+f['oldLength']+' |','('+f['src']+') | '+f['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+f['src'][:-4]+'.en.vtt)')
  assert '('+f['src']+')' in md
  tr=E/'transcripts'/f'{i:02}.txt';lines=[backup(tr).splitlines()[0]]
  for cue in f['vtt'].strip().split('\n\n')[1:]:
   stamp,text=cue.split('\n',1);lines.append(hm(clock(stamp.split(' --> ')[0]))+'   '+text.replace('\n',' '))
  outputs[tr]='\n\n'.join(lines)+'\n'
  items=[]
  for k,t in enumerate(ts):
   m=capture(i,t)
   grid.paste(m.resize((384,216),Image.Resampling.LANCZOS),(384*k,216*(i-9)))
   if k<2:f['pic' if k else 'poster']=pic(m)
   items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {hm(t)} in a new tab"><div><img src="{pic(m)}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
  rows.append(f'<section><h2><b>{i:02}</b><span>{html.escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
  txt+=f'## [{f["title"]}](detail/{src.name}) · {f["length"]}\n\n{note}\n\n'
 assert len(rows)==7
 grid.save(X/'contact.jpg',quality=92)
 sheet=sheet[:sheet.index('<section><h2><b>09')]+''.join(rows)+sheet[sheet.index('</main>'):]
 content=content.replace(raw,json.dumps(data,ensure_ascii=False).replace('</','<\\/'),1)
 def patch(a,b):
  nonlocal content
  assert a in content,a
  content=content.replace(a,b,1)
 patch("d.revised?'reviewCutDone':'done'","d.workReview?'workReviewDone':d.revised?'reviewCutDone':'done'")
 patch('[d.revised?"reviewCutDone":"done"]','[d.workReview?"workReviewDone":d.revised?"reviewCutDone":"done"]')
 patch('if(m.done&&!d.detail)','if((d.workReview?m.reviewCutDone:m.done)&&!d.detail)')
 patch('m.text?.trim()&&!m.reviewCutStarted&&!d.detail','m.text?.trim()&&(d.workReview||!m.reviewCutStarted)&&!d.detail')
 patch('if(d.detail||!m.reviewCutStarted)','if(d.workReview||d.detail||!m.reviewCutStarted)')
 patch('// Retire completed cuts',"""// Keep original note IDs and choices for the previous Work With AI cuts.
for(const d of films.filter(d=>d.workReview)){
 const completed=d.items.filter(o=>o.label==='Narration'||(o.label==='Trim'&&[9,12].includes(d.i))||(d.i===10&&o.label==='Pacing'));
 priorItems.get(d.i).push(...completed);
 d.items=d.items.filter(o=>!completed.includes(o));
}
// Retire completed cuts""")
 patch('Eight updated cuts through Beyond the First Answer.', 'The opener and seven revised lessons are ready. The seven lessons have fresh review checkmarks. Your earlier notes are preserved.')
 patch('a.href=d.published||d.previous','a.href=d.workReview?d.previous:d.published||d.previous')
 outputs.update({readme:txt.rstrip()+'\n',board:sheet,index:md,page:content})
 for p,s in outputs.items():assert p.read_text()==backup(p),p
 for p,s in outputs.items():
  tmp=X/('staged-'+p.name);tmp.write_text(s);tmp.replace(p)
if __name__=='__main__':update()
