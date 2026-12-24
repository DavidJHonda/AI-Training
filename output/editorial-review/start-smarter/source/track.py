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
 [[17,'Silent brainstorm'],[52,'Choose an existing song'],[70,'Create a new song'],[86,'Shorter daily-life transition']],
 [[47,'Press to desktop publishing'],[66,'Revise the concert poster'],[75,'Why start now?']],
 [[84,'What training code does'],[94,'Straight into the kitchen'],[144,'Compare the two playlists'],[198,'Catch the extra song']],
 [[76,'Compare two prompts'],[82,'Predict the next word'],[89,'Check both completions']],
 [[44,'Follow the note'],[73,'What does a reply prove?'],[88,'Investigate the pizza answer'],[94,'Read the paraphrased reply']],
 [[45,'Check profit per bottle'],[59,'Rewrite the subject'],[71,'Compare two sources'],[85,'Review both plans']],
 [[91,'Connect school and work'],[132,'Build a study notebook'],[154,'Copy the complete prompt'],[163,'Answer the quiz'],[170,'Verify the citation']]
]
summaries=[
 'Kept the desk, silent topic list and music comparison. The five icons now appear as the narrator goes straight to where AI already fits into your day.',
 'Follow the printing press through desktop publishing to a student revising a concert poster. The narrator goes straight to the three reasons to start.',
 'The training explanation now connects people’s code to the examples the model learns from. The kitchen follows directly. Compare the handwriting with the generated playlist before the extra song is marked.',
 'A pause after “banana” leaves room for a prediction. Both examples stay visible and the captions wait for the reveal.',
 'The Chinese Room exchange stays in view with a more precise conclusion. Read the paraphrased Reddit reply before the joke is revealed.',
 'Follow one launch through the price calculation, email revision and comparison of illustrative evidence. The two plans stay together for review.',
 'The launch decision leads into checking schoolwork. Follow the full quiz prompt, a student’s final answer and the citation back to a line in a sample handout.'
]
ts=[[10,60,90],[49,60,73],[92,107,202],[34,85,90],[60,79,96],[57,69,83],[96,161,175]]
data=json.loads(tracker.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))
selected=[55,73,94,23,79,57,161]
sheet=(S/'visuals-original.html').read_text()
rows=[]
for i,f in enumerate(data['films'][:7],1):
 f['previous']=f['src'];f['src']='start-smarter/'+dest(i).name
 f['vtt']=dest(i).with_suffix('.en.vtt').read_text()
 with av.open(str(dest(i))) as c:
  f['length']=hm(c.streams.video[0].frames/30)
 f['poster']=pic(capture(i,ts[i-1][0]))
 f['pic']=pic(capture(i,selected[i-1]))
 f['revised']=summaries[i-1];f['jumps']=changes[i-1]
 f['offset']=list(edit[i])
 items=[]
 for t in ts[i-1]:
  m=capture(i,t)
  items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {hm(t)} in a new tab"><div><img src="{pic(m)}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
 rows.append(f'<section><h2><b>{i:02}</b><span>{html.escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
sheet=sheet[:sheet.index('<section>')]+''.join(rows)+sheet[sheet.index('</main>'):]
sheet=sheet.replace('play the original scene','play the revised scene').replace('7 videos · 21 frames','7 review cuts · 21 frames')
data['summary'][-1][1]='Start Smarter now plays seven local review cuts. Use the scene buttons under each player to check the new material. Earlier notes keep their original timestamps. The rest of the review still covers the course copies at 24ca5019. The findings are editorial judgments based on captions, frames and selected playback. They have not been tested with students.'
data['films'][3]['notes'][0][1:4]=['0:23',23,'For “Large,” consider changing “a huge number” to “billions of internal settings” to match the voice. Keep the complete model definition that follows.']
data['films'][6]['notes'][0][1:4]=['2:41',161,'The full source-only prompt now stays on screen through the instruction to wait.']
h=tracker
def sub(a,b):
 global h
 assert h.count(a)==1,(a[:88],h.count(a))
 h=h.replace(a,b,1)
def block(start,end,new):
 a=h.index(start);b=h.index(end,a);sub(h[a:b],new)
sub(tracker.split('cuts}=',1)[1].splitlines()[0][:-1],json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
sub('</style>', '''#updates{margin:10px 0 0;padding:13px 16px;border-radius:10px;background:#e6f1eb;color:#174d46}
#updates h2{font-size:16px;line-height:1.3;margin:0}
#updates p{font-size:14px;margin:5px 0 9px}
#updates .jumps{display:flex;gap:7px;flex-wrap:wrap}
#updates button{font-size:13px;background:white;border-color:#a6c9bd;text-align:left;padding:6px 9px}
#updates button:hover{border-color:#09695c;color:#09695c}
#prior summary{cursor:pointer;color:#136659;font-size:14px;font-weight:650}
#prior p{white-space:pre-wrap;font-size:14px;overflow-wrap:anywhere}
#prior{margin-top:10px}
@media(max-height:825px) and (min-width:881px){article:has(#updates:not([hidden])){position:static}}
</style>''')
sub('Local course copy · English captions','<span id="sourceLabel">Local course copy · English captions</span>')
sub('</article>','<section id="updates" aria-label="Changes in this cut" hidden></section></article>')
sub('<div class="divider"></div>','<details id="prior" hidden><summary>Earlier review notes</summary><div></div></details><div class="divider"></div>')
sub('function progress(){',"""function reviewed(d){return !!mem[d.i]?.[d.revised?'reviewCutDone':'done']}
function progress(){""")
sub('films.filter(d=>mem[d.i]?.done)','films.filter(reviewed)')
sub("mem[d.i]?.done?'✓ '","reviewed(d)?'✓ '")
sub('text:box.value,done:done.checked','text:box.value,[d.revised?"reviewCutDone":"done"]:done.checked')
sub('done.checked=!!mem[d.i]?.done;', 'done.checked=reviewed(d);changesFor(d);')
sub("if(m.done||m.text?.trim()||rows.length){","if(reviewed(d)||m.text?.trim()||rows.length||old.length){")
sub("const m=mem[d.i]||{},rows=entries(d.items);","const m=mem[d.i]||{},rows=entries(d.items),old=pastEdits(d);")
sub("d.title+(m.done?' ✓':'')", "d.title+(d.revised?' · Review cut':'')+(reviewed(d)?' ✓':'')")
sub('lines.push(...rows)\n  }','''lines.push(...rows)
   if(old.length)lines.push('### Earlier reviewer edits · original timestamps',...old);
  }''')
sub(":'All deleted';",":(current.revised&&!current.items.length?'No pending suggestions':'All deleted');")
sub("if(!plan)return [item];","if(item.label==='Start Smarter')return [];\n if(!plan)return [item];")
block("const startPlan=agreed({","const workPlan=agreed({","""// Approved Start Smarter directions are now reflected in the cuts and scene guide.
const priorItems=new Map();
for(const d of films.slice(0,7)){
 const done=d.items.filter(o=>o.label==='Visual direction'||(o.label==='Teaching point'&&d.i!==4));
 d.items=d.items.filter(o=>!done.includes(o));
 done.push({id:'plan-start-'+d.i,label:'Lesson direction'});
 if(d.i===1)done.push({id:'section-0',label:'Start Smarter'},{id:'plan-start-smarter',label:'Section plan'});
 priorItems.set(d.i,done);
}
films[6].items.unshift({film:films[6],id:'7-study-choice',at:75,time:'1:15',label:'Tool choice',call:'Optional change',text:'At the earlier choice, add “Use your sources to review. Ask a coach for hints when you’re stuck.”'});
""")
sub("['Start Smarter',startPlan],","")
sub("for(const [time,at,text,call] of narrationCuts[d.i]||[]){","""for(const [time,at,text,call] of narrationCuts[d.i]||[]){
  if(d.i<=3){priorItems.get(d.i).push({id:d.i+'-narration-'+at,label:'Narration',time});continue}""")
block("    if(id==='1-narration-88'){","    if(label==='Teaching point')","")
sub("function openFilm(i,at=null,selected=null){","""function pastEdits(d){
 return (priorItems.get(d.i)||[]).flatMap(o=>{
  const m=choices[o.id];
  if(m?.removed||!m?.text?.trim())return [];
  return [[o.label,o.time,m.accepted?'Accepted':'Edited'].filter(Boolean).join(' · ')+'\\n'+m.text];
 });
}
function changesFor(d){
 const pane=$('#updates'),prior=$('#prior');
 pane.replaceChildren();pane.hidden=!d.revised;prior.hidden=true;prior.open=false;
 $('#sourceLabel').textContent=d.revised?'Review copy · English captions':'Local course copy · English captions';
 if(!d.revised)return;
 const links=el('div');links.className='jumps';
 for(const [at,name] of d.jumps)links.append(button(clock(at)+'  '+name,'jump',()=>seek(at)));
 pane.append(el('h2','What changed'),el('p',d.revised),links);
 const earlier=pastEdits(d),m=mem[d.i]||{};
 if(m.done)earlier.unshift('You marked the earlier cut reviewed. Review status for this cut is separate.');
 if(m.text?.trim()&&!m.reviewCutStarted)earlier.unshift('Existing personal notes above have been kept. Earlier timestamps refer to the previous cut.');
 if(earlier.length){
  const a=el('a','Open previous video ↗');a.href=d.previous;a.target='_blank';a.rel='noopener';
  prior.querySelector('div').replaceChildren(...earlier.map(s=>el('p',s)),a);
  prior.hidden=false;
 }
}
function openFilm(i,at=null,selected=null){""")
sub("cuts.includes(i)?'Revised · '","d.revised?'Review cut · ':cuts.includes(i)?'Revised · '")
sub('text:box.value,[d.revised?', 'text:box.value,...(d.revised?{reviewCutStarted:true}:{}),[d.revised?')
sub('cue the original just before the line','cue the current video just before the line')
sub("over.append(links);","""over.append(links);
 over.append(el('span','Start Smarter · Review cuts'),el('p','The agreed changes are in all seven review copies. Select a video to see its scene guide. The published course is unchanged.'));
 over.children[2].className='tag';
 for(const d of films.slice(0,7))over.append(choice(d.i,d.jumps[0][0],d.revised));""")

(S/'tracker-next.html').write_text(h)
(S/'visuals-next.html').write_text(sheet)
print([d['length'] for d in data['films'][:7]])
