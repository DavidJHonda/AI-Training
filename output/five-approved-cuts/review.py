from pathlib import Path
import re,json,shutil,base64,cv2
D=Path('output/five-approved-cuts')
p=Path('output/editorial-review/index.html')
original=D/'review-baseline.html'
if not original.exists():shutil.copy2(p,original)
s=original.read_text()
raw=s.split('cuts}=',1)[1].split(';\nconst $=',1)[0]
data=json.loads(raw)
times={
 11:(133,85,163,'“Questions didn’t” now leads straight into what separates strong and weak questions. All four rewrites remain.'),
 14:(63,25,86,'The unworkable plan leads directly to the two evaluation questions.'),
 32:(236,238,63,'The narration now ends on improving the work. The standard URL outro follows.'),
 40:(87,149,198,'Three examples now follow Hanoi. The freeway is third, with a new transition from GPS.'),
 2:(115,115.5,73,'The printing press and desktop publishing remain. The voice now moves from transferable skills directly to the policy quotation.')}
def tm(t):return '%d:%02d'%divmod(int(t),60)
for i in data['cuts']:
 d=data['films'][i-1];f=(p.parent/d['src']).resolve()
 notes=d['notes'];a,b,c,msg=times[i]
 if i==2:notes[0][3]='“Take those skills with you” closes the three reasons to start now. If you want to make that more concrete, bring back the poster and show “You can try a first draft sooner. You still decide what’s worth keeping.”'
 if i==32:notes[0][3]='The strongest line now gets the last word. Keep the contrast between approval and improvement. Earlier, soften “will simply default” to “may agree too readily.”'
 if i==14:notes[0][3]=notes[0][3].replace('0:51','0:32')
 notes[0][1:3]=tm(a),a
 notes[1]=['Cut applied',tm(b),b,msg]
 notes[2][1:3]=tm(c),c
 cap=cv2.VideoCapture(str(f));d['length']=tm(round(cap.get(7)/30));cap.set(1,round(a*30));ok,img=cap.read();assert ok;cap.release()
 d['pic']='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',cv2.resize(img,(544,306),interpolation=cv2.INTER_AREA))[1]).decode()
 d['vtt']=f.with_suffix('.en.vtt').read_text()
 d.pop('clip',None);d.pop('caption',None)
for ent in data['first']:
 if ent[0]==32:ent[1:]=[236,'The revised ending focuses on improving the work.']
data['summary'][-1][1]+=' Five approved cuts are now applied locally. The player uses the revised timings. Your previously typed timestamps still refer to the versions you watched.'
s=s.replace(raw,json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
s=s.replace('Five cuts to audition','Five cuts applied').replace('These windows total about 1 minute 50 seconds. Choose a lesson, then play the short preview under Priority cut.','The five changes save 1 minute 49 seconds. Choose a lesson to cue the new transition.').replace('choice(i,t,time+\' · \'+s)','choice(i,t,s)').replace('Select a time to cue the scene. Cut windows are approximate. The original video stays intact.', 'Select a time to cue the scene. Suggested cut windows are approximate.').replace("$('#duration').textContent=d.length","$('#duration').textContent=(cuts.includes(i)?'Revised · ':'')+d.length")
s=re.sub(r'<dialog id="audition".*?</dialog>','',s)
s=s[:s.index("const audition=")]+s[s.index('function openFilm('):]
s=s[:s.index(" if(k==='Priority cut')")]+s[s.index(' fb.append(wrap)'):]
p.write_text(s)
md=p.with_name('Review.md');body=md.read_text()
if 'Original review ·' not in body:
 md.write_text(body.replace('51 lesson videos and 2 companion clips','**Original review · The five priority cuts have been applied.** [Open the current player](index.html) for updated captions and timing. The written notes and audition clips below refer to the earlier versions.\n\n51 lesson videos and 2 companion clips'))
for d in data['films']:
 assert d['vtt']==(p.parent/d['src']).with_suffix('.en.vtt').read_text()
print(len(data['films']),sum(d['vtt'].count(' --> ') for d in data['films']))
