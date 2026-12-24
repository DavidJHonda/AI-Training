from build import *
from io import BytesIO
import base64,html
def capture(i,t):
 with av.open(str(dest(i))) as c:
  v=c.streams.video[0];v.thread_count=4
  c.seek(int(t/v.time_base),stream=v)
  return next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
def pic(m,w=960):
 buf=BytesIO()
 m.resize((w,w*9//16),Image.Resampling.LANCZOS).save(buf,'JPEG',quality=89,optimize=True)
 return 'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
def hm(t):return f'{int(t)//60}:{int(t)%60:02d}'
changes=[
 [[18,"Compare two study replies"],[58,"Compare the photos"],[64,"Frame the prompt"],[70,"Check the answer"]],
 [[15,"Why the grades differ"],[58,"Turn notes into a guide"],[77,"Choose an essay angle"],[95,"Verify the deadline"],[111,"Test the trip budget"]],
 [[66,"Meet the apps"],[156,"Run one trip search"],[164,"Check the travel day"],[169,"When both apps agree"]],
 [[92,"Reframe Maya’s question"],[116,"Work through the trap"],[144,"Question the assumption"]],
 [[44,"Add the situation"],[61,"Attach the draft"],[88,"Use Maya’s scores"],[109,"Edit the team caption"],[150,"Stop at the thesis"],[166,"Build the complete prompt"]],
 [[13,"Keep the question fixed"],[55,"Find Nate’s earlier message"],[80,"Trace the possible sources"],[119,"Compare saved memory"],[152,"Add Maya’s missing detail"],[181,"Watch the window fill"]],
 [[25,"Accuracy and usefulness"],[34,"Three decisions"],[54,"Inspect Maya’s reply"],[76,"Check the outings"],[172,"Decide what to do"],[188,"If the fix fails"]],
 [[56,"Explore summer jobs"],[100,"Calculate profit"],[150,"Ask for a starting point"],[186,"Compare the two rounds"],[199,"Read the complete plan"],[215,"What if it rains?"]],
 [[12,"Check app availability"],[45,"Choose a model"],[76,"Organize meeting notes"],[91,"Schedule four people"],[130,"Compare the drives"],[138,"Check the course catalogs"]]
]
summaries=[
 "Compare a general study plan with a single mitosis question. The sandwich photos return as framing guides around the prompt. Then check the answer against class notes.",
 "See why a working button and a confusing draft earned different grades. Reorganize notes, choose an essay angle, check a fictional scholarship deadline and see what a trip budget allows.",
 "The app nicknames now come with a reminder that their skills overlap. Ask two apps about the same Saturday trip. Read the fare table before checking the answers, even when both apps agree.",
 "Maya replaces a request for proof with an open question for her class debate. Watch the reply change. The basketball and first-period examples show the full revised questions.",
 "Maya builds a prompt from her debate question and quiz scores. The reply changes with each instruction. The essay, lacrosse caption and Space Race examples show what to include and where to stop.",
 "Compare the same car question in two chats, trace optional sources and watch an earlier detail leave the context window. Maya supplies the missing detail about the second quiz. The narration skips the claim that we know exactly what the app can see.",
 "Check Maya’s answer against her request before the flaw is marked. The quick review has its own checklist. Find the missing outing and prices, then compare a successful fix with one that still fails.",
 "Follow the summer business conversation from a broad request to a lawn care plan. The rain question now changes the sales estimate and the student’s schedule. The college prompt stays in view with the reply.",
 "Compare a quick recommendation with a planning task. Fit four schedules and two editors around a deadline. Then follow the same two campuses from a map into a physics research comparison."
]
ts=[[24,61,75],[35,70,105],[43,168,174],[110,128,156],[86,128,179],[61,174,200],[85,187,194],[124,211,220],[88,111,156]]
selected=[24,105,69,128,160,99,84,211,111]
data=json.loads(tracker.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))
sheet=(S/'visuals-original.html').read_text()
rows=[]
grid=Image.new('RGB',(1068,1602))
for j,f in enumerate(data['films'][7:16]):
 i=f['i'];f['previous']=f['src'];f['src']='work-with-ai/'+dest(i).name
 f['vtt']=dest(i).with_suffix('.en.vtt').read_text()
 with av.open(str(dest(i))) as c:f['length']=hm(c.streams.video[0].frames/30)
 f['poster']=pic(capture(i,ts[j][0]));f['pic']=pic(capture(i,selected[j]))
 f['revised']=summaries[j];f['jumps']=changes[j]
 items=[]
 for k,t in enumerate(ts[j]):
  m=capture(i,t);grid.paste(m.crop((0,80,1280,720)).resize((356,178)),(356*k,j*178))
  items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {hm(t)} in a new tab"><div><img src="{pic(m)}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
 rows.append(f'<section><h2><b>{i:02}</b><span>{html.escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
grid.save(W/'checks/contact.jpg',quality=92)
sheet=sheet[:sheet.index('<section>')]+''.join(rows)+sheet[sheet.index('</main>'):]
sheet=sheet.replace('play the original scene','play the revised scene').replace('Opener + 8 lessons · 27 frames','9 review cuts · 27 frames')
data['summary'][-1][1]=data['summary'][-1][1].replace('Start Smarter now plays seven local review cuts.', 'Start Smarter and Work With AI now play 16 local review cuts.')
data['first']=[r for r in data['first'] if r[0] not in (12,13)]
def update(i,j,a,b,text,call='Optional change'):
 item=data['films'][i-1]['notes'][j]
 item[1:]=[hm(a)+('–'+hm(b) if b else ''),a,text,call]
update(8,1,10,18,'Try moving from “How do you actually work with that?” straight to “Same tool, different results.” Keep all three closing questions.')
update(10,0,76,None,'Consider labeling the app nicknames as ways to think about each app. Their capabilities overlap.')
update(10,1,156,None,'Keep both outcomes. Disagreement prompts investigation. Agreement tempts you to skip it.', 'Keep as is')
update(12,0,160,None,'The complete thesis prompt now includes a stopping point.', 'Keep as is')
update(12,1,88,98,'The recap now shows Maya adding her scores. Try going directly from “What is unclear or generic?” to “Move 3” only if the final demonstration is enough on its own.')
update(15,1,177,186,'Try going from “improve the next” to “Give me ideas for a summer business.” Keep both rounds so the student’s revision is visible.')
update(16,0,158,None,'Try ending with three questions. “Which model? How much effort? Do I need a report from several sources?”')
update(16,1,67,76,'Test shortening the explanation of thinking time while keeping the distinction from human thought and the app and plan caveat.')
h=tracker
def sub(a,b):
 global h
 assert h.count(a)==1,(a[:48],h.count(a))
 h=h.replace(a,b,1)
def block(start,end,new):
 a=h.index(start);b=h.index(end,a);sub(h[a:b],new)
sub(tracker.split('cuts}=',1)[1].splitlines()[0][:-1],json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
block("const workPlan=agreed({","const understandPlan=agreed({","""// The Work With AI scene guides replace the original section plan.
for(const d of films.slice(7,16)){
 const done=d.items.filter(o=>o.label==='Visual direction'||(o.label==='Teaching point'&&d.i!==16)||(d.i===13&&o.label==='Trim'));
 d.items=d.items.filter(o=>!done.includes(o));
 done.push({id:'plan-work-'+d.i,label:'Lesson direction'});
 if(d.i===8)done.push({id:'section-1',label:'Work With AI'},{id:'plan-work-with-ai',label:'Section plan'});
 priorItems.set(d.i,done);
}
""")
sub("['Work With AI',workPlan],","")
sub("if(item.label==='Start Smarter')return []","if(item.label==='Start Smarter'||item.label==='Work With AI')return []")
sub("if(d.i<=3){priorItems", "if(d.i<=3||(d.i>=8&&d.i<=16&&call==='Recommended change')){priorItems")
sub("  d.items.push({film:d,id:d.i+'-narration-'+at,label:'Narration',time,at,text,call,narration:true});","""  const cue=({14:{59:53},15:{110:109,200:197}})[d.i]?.[at]??at;
  d.items.push({film:d,id:d.i+'-narration-'+at,label:'Narration',time:cue===at?time:clock(cue),at:cue,text,call,narration:true});""")
sub("for(const d of films.slice(0,7))over.append(choice(d.i,d.jumps[0][0],d.revised));","""for(const d of films.slice(0,7))over.append(choice(d.i,d.jumps[0][0],d.revised));
 over.append(el('span','Work With AI · Review cuts'));over.lastChild.className='tag';
 over.append(el('p','The opener and eight lessons are ready for review. Follow Maya’s debate assignment from Questions Matter through Evaluation Matters.'));
 for(const d of films.slice(7,16))over.append(choice(d.i,d.jumps[0][0],d.revised));""")
sub("const earlier=pastEdits(d),m=mem[d.i]||{};","""if(d.i===16){
  const src=el('p','Physics course catalogs   ');
  for(const [name,link] of [['Texas A&M','https://catalog.tamu.edu/undergraduate/course-descriptions/phys/'],['UT Austin','https://catalog.utexas.edu/general-information/coursesatoz/phy/']]){
   const a=el('a',name+' ↗');a.target='_blank';a.rel='noopener';a.href=link;src.append(a,'   ');
  }
  pane.append(src);
 }
 const earlier=pastEdits(d),m=mem[d.i]||{};""")
(S/'tracker-next.html').write_text(h)
(S/'visuals-next.html').write_text(sheet)
