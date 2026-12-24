from cut import *
import html,base64
def pic(im):
 b=io.BytesIO();im.resize((960,540)).save(b,'JPEG',quality=89,optimize=True)
 return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def hm(t):return f'{int(t)//60}:{int(t)%60:02d}'
changes=[
[[125,'Go straight to the closing question']],
[[75,'Why start now?'],[111,'Pause before the policy example']],
[[15,'Wait for “Second”'],[46,'Stay with the password'],[181,'Inspect the draft playlist'],[195,'Fix the song and order']],
[[43,'Predict the missing word']],
[[42,'Follow the note'],[48,'Inside the room'],[55,'Match the reply'],[107,'Shorter pizza conclusion']],
[[81,'Compare both plans'],[157,'Go straight to the invitation']],
[[53,'Hold both study paths'],[96,'Focus on the study tool'],[108,'Pause before the upload'],[128,'Introduce the four moves'],[161,'Quiz to citation']]
]
summaries=[
"Removed the line about the course’s focus and its graphic. The everyday examples lead directly back to the student’s history project.",
"The original narrator introduces the three reasons to start now as each card appears. The one-second pause before the July 2025 example stays in place.",
"The second difference appears with “Second.” The password example continues without the calculator and spreadsheet aside. A new player shows the extra song being removed and the last track moving into place.",
"Added a short pause after “Once upon a…” and delayed both the answer and its caption until the narrator says “time.”",
"The note, chart and reply carry the Chinese Room sequence without spoken step numbers. The pizza story ends with “The Reddit comment was real. The cooking advice was not.”",
"Cut the repeated introduction to the two plans and kept the comparison on screen. The invitation to choose something to learn now follows “Find something that interests you and master it.”",
"Both study paths stay visible. Removed “entirely” and “On the left side.” An extra second separates “sources your teacher gave you” from “You upload your materials.” The narrator introduces the four Gemini Notebook moves. The quiz now leads into the citation check without the long silence."
]
ts=[[10,60,90],[49,73,81],[20,105,198],[34,46.8,91],[58,76,94],[57,69,95],[57,132,174]]
data=records(tracker)
sheet=(S/'visuals-original.html').read_text();rows=[]
for j,f in enumerate(data['films'][:7]):
 i=j+1;f['published']=f['previous'];f['previous']=f['src'];f['src']='start-smarter/detail/'+dst(i).name
 f['vtt']=dst(i).with_suffix('.en.vtt').read_text()
 with av.open(str(dst(i))) as c:f['length']=hm(c.streams.video[0].frames/30)
 f['revised']=summaries[j];f['jumps']=changes[j];f['detail']=True
 f['priorOffset']=f.pop('offset',None)
 if i!=4:f['pic']=pic(grab(dst(i),ts[j][-1]))
 if i==7:f['pic']=pic(grab(dst(i),163))
 items=[]
 for t in ts[j]:
  m=grab(dst(i),t)
  items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {hm(t)} in a new tab"><div><img src="{pic(m)}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
 rows.append(f'<section><h2><b>{i:02}</b><span>{html.escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
sheet=sheet[:sheet.index('<section>')]+''.join(rows)+sheet[sheet.index('</main>'):]
sheet=sheet.replace('7 review cuts · 21 frames','7 updated cuts · 21 frames')
data['films'][6]['notes'][0][1:3]=['2:43',163]
data['films'][6]['notes'][1][1]='1:38–1:51'
h=tracker
def sub(a,b):
 global h
 assert h.count(a)==1,(a[:61],h.count(a))
 h=h.replace(a,b,1)
sub(tracker.split('cuts}=',1)[1].splitlines()[0][:-1],json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
sub('let narrationOnly=false;',"""// Retire completed cuts and the trim that would remove the requested prediction pause.
for(const d of films.slice(0,7)){
 const closed=d.items.filter(o=>['3-Try a trim','4-Try a trim','5-Try a trim','6-Try a trim','7-narration-110'].includes(o.id));
 priorItems.get(d.i).push(...closed);
 d.items=d.items.filter(o=>!closed.includes(o));
 for(const o of d.items){
  if(o.id==='5-narration-118'){o.at=111;o.time='1:51';o.text='Try dropping “This table directly compares what happens when you think with what an AI does.” Allow a beat after the pizza example before “First, look at experience and meaning.”'}
  if(o.id==='6-narration-129'){o.at=125;o.time='2:05'}
 }
}
let narrationOnly=false;""")
sub("pane.append(el('h2','What changed'),el('p',d.revised),links);","""pane.append(el('h2',d.detail?'What changed after your review':'What changed'),el('p',d.revised),links);
 if(d.detail){
  const old=el('a','Compare with the previous cut ↗');old.href=d.previous;old.target='_blank';old.rel='noopener';
  const guide=el('p','Your original notes and review checkmark are preserved. Use the buttons above for the new times. ');
  guide.append(old);pane.append(guide);
 }""")
sub("if(m.done)earlier.unshift","if(m.done&&!d.detail)earlier.unshift")
sub("if(m.text?.trim()&&!m.reviewCutStarted)earlier.unshift","if(m.text?.trim()&&!m.reviewCutStarted&&!d.detail)earlier.unshift")
sub("const a=el('a','Open previous video ↗');a.href=d.previous;","const a=el('a',d.detail?'Open published version ↗':'Open previous video ↗');a.href=d.published||d.previous;")
sub("The agreed changes are in all seven review copies. Select a video to see its scene guide. The published course is unchanged.","All seven videos include the detailed review edits. Scene buttons use the updated times. Your original notes and review progress are preserved. The published course is unchanged.")
sub("d.revised?'Review cut · ':cuts.includes(i)","d.detail?'Updated cut · ':d.revised?'Review cut · ':cuts.includes(i)")
sub("d.revised?' · Review cut':''","d.detail?' · Updated cut':d.revised?' · Review cut':''")
sub("if(m.text?.trim())lines.push(m.text);","""if(m.text?.trim()){
    if(d.detail)lines.push('Earlier notes may refer to the first review cut. See the updated scene guide.');
    lines.push(m.text);
   }""")
assert records(h)['films'][7:]==records(tracker)['films'][7:]
(S/'tracker-next.html').write_text(h)
(S/'visuals-next.html').write_text(sheet)
