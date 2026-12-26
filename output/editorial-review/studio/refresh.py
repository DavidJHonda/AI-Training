from common import *
import difflib
# Notes stay keyed to their original IDs. Times here are on the current edits.
pending={
18: (107,'The picture crosses out two outcomes. Consider adding “The first flip was heads, so only two outcomes still fit.” The voice already explains why the denominator changed.'),
20: (146,'The screen explains that 4719 is an example ID for one tokenizer. Include that point in the narration so listeners know another tokenizer could split or number “cat” differently.'),
30: (46,'The picture compares two rules. The voice still says the AI pulled the standard limit. Describe what we can observe. “The answer used the regular-season limit and missed the tournament exception.”'),
43: (84,'The screen labels the calculation counts as estimates for a worked example. Say “In this example” before the first number so listeners know that actual counts vary.'),
46: (216,'The closing screen now says “Check what you type and upload.” The voice still says “Guard what you type.” Use the full on-screen rule in the narration so it covers the homework photo.'),
47: (145,'The voice still says AI will do exactly what it is asked to do. Use the lesson wording in the narration and on screen. “AI can do what it’s asked while still harming people.” The choice of goal matters even when a system follows instructions.'),
51: (12,'Curiosity and What’s Next? both open on basketball. Consider opening What’s Next? on a league sign-up deadline, then cutting to the team. Keep the new drama club commitment at the end.'),
53: (138,'The comparison is now on screen and in the transcript. Give listeners the same explanation before Goodhart’s law. “Once people were paid for tails, the count stopped telling officials how many rats were gone.”')}
principles=[
 ['Course identity','Use the slim navy footer with the course logo and lesson title. Omit it for an occasional full-screen animation when that helps students see the example. Keep the conversational voice and silent URL outro. Leave background music out.'],
 ['Teaching clarity','Use the complete sentence when students need to repeat a prompt, explain a cause, distinguish two ideas or remember an exception. Give them time to read it.'],
 ['Visual storytelling','Use the picture to show what changed. Let students inspect the evidence or make a choice before revealing the answer.'],
 ['Narration','Lead with the idea. Keep spoken directions when they help students locate evidence. Make the lesson understandable by listening alone.'],
 ['Visual variety','Match the setting to the problem. Use a court for a replay, a chat for a conversation and a document for a source check. Reserve sticky notes for ideas students could rearrange.'],
 ['Pacing','Keep a return to an example when students can do something new with it. Cut repeated conclusions and introductions that only describe the layout. Preserve useful pauses.']]
sectionText=[
 'Start with familiar decisions and show how a student uses judgment. Keep the explanations and examples accessible by ear.',
 'Follow Maya’s project across the lessons. Show the student changing a question, adding context and checking the result.',
 'Use the dog question to trace the path from tokens through prediction. Keep the full sentence in view when a word changes meaning.',
 'Let students inspect an answer, find the problem and see a specific next move. Leave room to check the evidence before the reveal.',
 'Separate forecasts from events. Return to the coastline to compare different outcomes and the role people play.',
 'Give students time to make a choice in a real situation, then show the consequences. Finish with a commitment they can make this week.',
 'Keep all seven false claims in quiz order. In Hanoi, compare the tally with the real goal and connect that distinction to the AI tutor.']
def timecode(s):return '%d:%02d'%divmod(round(s),60)
def prepare(data,pic):
 manifests=[]
 for sub in ['start-smarter/detail/checks','work-with-ai/checks','understand-ai','avoid-traps','navigate-the-future','build-your-skills','companions']:
  manifests.extend(json.loads((E/sub/'manifest.json').read_text()))
 assert len(manifests)==len(data['films'])==53
 data['summary'][:-1]=principles
 data['sections']=sectionText
 data['first']=[]
 for f,info in zip(data['films'],manifests):
  i=f['i'];cur=E/f['src'];prev=E/f['previous']
  assert info['id']==i and sha(cur)==info['sha256'] and sha(prev)==info.get('source_sha256',info.get('source')),i
  with av.open(str(prev)) as before, av.open(str(cur)) as after:
   orig=before.streams.video[0].frames;now=after.streams.video[0].frames
   assert now==info['frames'] and round(now/30)==round(info['seconds'])
  assert f['vtt'].strip()==cur.with_suffix('.en.vtt').read_text().strip()
  f['oldLength']=timecode(orig/30)
  if i<=7:
   values={'why':147,'blank':23,'rest':30,'four':92}
   ops=[(round(30*t),0,values[b]) if b in values else (round(30*t),round((b-t)*30),0) for t,b in info['edits']]
  elif i<=16:
   ops=[(a,b-a,0)for a,b in info['cuts']]+[(a,0,d)for a,d in info['pauses']]
  else:
   ops=[(round(a*30),round((b-a)*30),round(d*30))for a,b,d in f['timeline']]
  offset=0;edits=[]
  kinds={2:['Restored the narrator’s introduction','Pause before the policy example'],4:['Pause for the prediction'],7:['Pause before the upload','Introduction to the four moves'],39:['Phone reads the menu'],49:['Brainstorming pause','Pause after “Third”','School radio trailer','Time to judge the idea'],51:['Time to complete the sentence'],52:['Transition to Claude','Quiz invitation and outro'],53:['Time to compare the tally and the goal','Tutor question and outro']}
  inserts=iter(kinds.get(i,[]))
  for a,drop,gap in sorted(ops):
   text=next(inserts,'Pause') if gap else 'Cut'
   if i==7 and drop>100:text='Shortened the silence'
   at=(a+offset)/30
   edits.append([round(at,3),round(a/30,3),text,round((drop or gap)/30,2)])
   offset+=gap-drop
  assert orig+offset==now,(i,orig+offset,now)
  f['editLog']=edits
  if i in pending:
   when,copy=pending[i]
   f['pending']={'time':when,'copy':copy,'label':'Visual direction' if i==51 else 'Teaching point'}
   f['pending']['pic']=pic(grab(cur,when+.5)) if i!=51 else ''
  if i in (4,7,12,16):
   t={4:23,7:163,12:160,16:158}[i]
   f['snapshotTime']=t;f['pic']=pic(grab(cur,t))
  if i==30:f['revised']=f['revised'].split(' The explanation now')[0]+' The cut removes one claim about retrieval. A second line still needs review.'
  if i==47:f['revised']+=' The wording about following instructions still needs review.'
  if i==46:f['revised']+=' The closing image now mentions uploads.'
  if i==53:f['revised']+=' The comparison and final question are on screen and in the transcript.'
  if i==18:f['revised']='Watch the odds change when Spot joins the sentence. The second set of predictions is illustrative.'
  if i==37:f['revised']=f['revised'].replace('three illustrative dog clips','illustrations of two dogs')
def inject(h):
 def sub(a,b):
  nonlocal h
  assert a in h,a
  h=h.replace(a,b,1)
 sub('let narrationOnly=false;', (S/'current.js').read_text()+'\nlet narrationOnly=false;')
 sub("const courseNotes=summary.slice(0,-1).map", "const courseNotes=summary.slice(0,-1).map")
 sub("call:courseCalls[i]}));","call:'Guideline'}));")
 sub("const all=[...courseNotes,...sectionItems,...films.flatMap(d=>d.items)];","const all=[...sectionItems,...films.flatMap(d=>d.items)];")
 sub("...notes.map(note),...courseNotes.map(note)","...notes.map(note),el('p',sections[groups.indexOf(current.g)]),standards()")
 sub("These suggestions are shared across the section or course. Your choices apply everywhere they appear.","The section direction and production guidelines are references for this review.")
 sub("if(d.round2){\n   const old=", "if(!d.detail){\n   const old=")
 sub("const earlier=pastEdits(d),m=mem[d.i]||{};","showEdits(d,pane);\n const earlier=pastEdits(d),m=mem[d.i]||{};")
 sub("img.src=film.pic","img.src=item.frame||film.pic")
 sub("d.detail?'Updated cut · '","d.detail?'Published · '")
 sub("d.revised?'Review copy · English captions'", "d.detail?'Published cut · English captions':d.revised?'Review copy · English captions'")
 sub("d.detail?' · Updated cut'","d.detail?' · Published cut'")
 sub("if(d.detail)lines.push('Earlier notes may refer to the first review cut. See the updated scene guide.');","if(d.detail||!m.reviewCutStarted)lines.push('Earlier timestamps may refer to the previous cut. See the current scene guide.');")
 sub("for(const [label,items] of [['Course',courseNotes],['Sections',sectionItems]]){","const archived=courseEdits();if(archived.length)lines.push('## Earlier course notes',...archived);\n for(const [label,items] of [['Sections',sectionItems]]){")
 sub("mem[d.i]?.text?.trim()||mem[d.i]?.done","mem[d.i]?.text?.trim()||reviewed(d)")
 sub("list.append(el('summary','Narration cuts · '","list.append(el('summary','Narration suggestions · '")
 sub("Reviewed all '+films.length+' videos for references to graphics. Keep directions that help students find evidence or compare examples.", "These notes cover wording, timing and references to graphics in the current cuts.")
 sub("const active=first.filter(([i,t])=>films[i-1].items.some(o=>o.at===t&&!choices[o.id]?.removed));","const active=all.filter(o=>o.call==='Recommended change'&&!choices[o.id]?.removed&&!choices[o.id]?.accepted);")
 sub("over.replaceChildren(narrationIndex());", """over.replaceChildren(el('p','7 published Start Smarter videos · 46 local review cuts · 2,500 English cues'),narrationIndex());
 if(active.length){
  over.append(el('h3','Recommended changes still open'));
  for(const item of active)over.append(choice(item.film.i,item.at,choices[item.id]?.text??item.text));
 }""")
 sub("over.append(el('span','Start Smarter · Review cuts'),","over.append(el('span','Start Smarter · Published'),")
 sub("over.children[2].className='tag';","over.children[over.children.length-2].className='tag';")
 a=h.index(' if(active.length){\n  over.append(el(\'span\',\'Recommended changes to revisit first')
 b=h.index(" const grid=el('div')",a)
 h=h[:a]+" over.append(standards());\n"+h[b:]
 sub("over.append(el('span','Section notes'));over.lastChild.className='tag';over.append(...sectionItems.map(note),el('h3',summary.at(-1)[0]),el('p',summary.at(-1)[1]));","over.append(el('h3',summary.at(-1)[0]),el('p',summary.at(-1)[1]));")
 sub("const txt=state.text??item.text;", "const txt=state.text??item.text;")
 sub("if(earlier.length){","if(earlier.length){")
 sub('</style>',"""#updates details{margin-top:10px;border-top:1px solid #bdd7c9;padding-top:8px;font-size:14px}
 #updates details summary,.standards summary{cursor:pointer;font-weight:650;color:#075b57}
 #updates .edit-entry{display:grid;grid-template-columns:66px 1fr auto;align-items:center;gap:8px;padding:5px 0;font-variant-numeric:tabular-nums}
 #updates .edit-entry a{white-space:nowrap;font-size:13px}
 #updates .edit-entry button{text-align:center;min-height:33px}
 #updates .jumps{margin-bottom:8px}
 .standards{margin:12px 0 18px;font-size:15px}
 .standards p{white-space:pre-wrap;overflow-wrap:anywhere}
 @media(max-width:520px){#updates .edit-entry{grid-template-columns:53px 1fr}#updates .edit-entry a{grid-column:2}}
 </style>""")
 return h

