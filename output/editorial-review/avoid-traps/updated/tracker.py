"""Register the eight review versions and build a time-linked comparison."""
from build import *
from io import BytesIO
from html import escape
import base64
sheet='avoid-traps-updated-visuals.html'
guide={
27: ('Listen to the new read of the opening sentence. The circle moves from the rip current to the 18% claim. After “Your goal is to spot them before you get pulled in,” the waves stay on screen for one second before the three questions.',
[(0,'New opening'),(25.23,'An invented statistic'),(32,'Read the water'),(42,'Spot the current'),(43.29,'Continue after swim'),(79.2,'AI’s hidden rip currents'),(84.8,'Your goal'),(89.4,'Three questions'),(104.35,'Takeaway')],[42,87,102]),
28: ('Take 9 explains why 18% can fit the sentence without evidence. Follow the student through three checks. Identify the claim, ask AI for a citation and link, then open the link and verify the fact. The playlist offer stays on screen through a one-second pause.',
[(0,'Playlist question'),(22.92,'Playlist offer'),(28.6,'Why trust it?'),(74.23,'Three reasons'),(88.3,'Predicting 18%'),(104.15,'Probable and true'),(137.39,'How to check'),(140.12,'Identify the claim'),(145.6,'Ask for the source'),(152.07,'Verify the fact'),(164.57,'Unverified'),(171.3,'Takeaway')],[23.83,90.92,149.15,158.33,168.02]),
29: ('The science teacher example now comes before the definition. Watch for the repeated advice and the missing work shift. The first clue leads into ten real founders. The second move returns to that list and asks who else might be on it.',
[(0,'Study advice'),(24.8,'Three perspectives'),(30,'Science teacher websites'),(36,'Training bias'),(45.1,'Two ways'),(47.6,'Shows up too often'),(57.4,'Gets left out'),(77.3,'First clue'),(81.2,'Ten entrepreneurs'),(85.3,'Read the list'),(86.3,'Why all tech?'),(93.1,'Three moves'),(96.5,'What’s missing?'),(99.85,'Ask for exceptions'),(109.5,'Outside tech'),(113.27,'Remove the famous'),(124.8,'Takeaway')],[11.9,34.8,44.36,56.4,71.9,80.1,85.6,91.7,111.2,128.4]),
30: ('Listen for a one-second pause after the tournament answer and another after Tip 4. The transition now says “The document trap goes beyond basketball.” The lease, contract and aid letter stay in view through the explanation.',
[(0,'Five fouls?'),(31.6,'Compare the pages'),(40.58,'Tournament exception'),(72,'What AI may retrieve'),(93.1,'Revised prompt'),(106.4,'Pause before four tips'),(109.04,'Four tips'),(117.55,'Name the section'),(124,'Ask one thing'),(129.42,'Share what matters'),(135.93,'Ask for the quote'),(141.35,'Pause after Tip 4'),(150.38,'Beyond basketball'),(160.56,'One condition'),(166,'Takeaway')],[41.7,112.6,142.61,163.5,170.3]),
31: ('At 0:23, the notebook stays on screen beside Mom’s point. “Being somewhere you’ll ask for help matters.” The narration and timing are unchanged.',
[(0,'How much should you trust AI?'),(17.4,'Dinner and chat'),(23.8,'Mom’s answer'),(27.6,'Getting stuck'),(30.06,'Asking for help'),(38,'Chatbot’s answer'),(48.4,'What it missed'),(54.98,'Which one?'),(62.4,'Read it closely'),(65.62,'Three students'),(71,'Trust Trap'),(76.28,'Why we trust AI'),(84.4,'First reason'),(99.45,'Second reason'),(139.6,'Takeaway')],[14.2,26.62,32.58,51,69.36,73.49,82.82]),
32: ('At 1:05, follow the underline in the AI response as the narrator explains the topic, missing position and thesis question. The essay stays unmarked. At 2:02, the training explanation leads straight into the three moves. The rubric comes in Move 3.',
[(0,'Opening'),(23.4,'Flattery Trap'),(26.57,'Example'),(33.7,'Gatsby draft'),(43.75,'Empty praise'),(58.8,'Useful feedback'),(61.42,'Named the topic'),(63.10,'Missing position'),(67.80,'Thesis question'),(72.49,'One-second pause'),(73.3,'Sycophancy'),(83.7,'ChatGPT’s response'),(96.26,'Why it happens'),(112.75,'Human reviewers'),(115.04,'Praise can win'),(119.2,'Training'),(127.50,'Three moves'),(130.92,'Share your opinion last'),(144.37,'Ask for the gaps'),(164.99,'Use a rubric'),(179.9,'Takeaway')],[25.8,37.5,55,62.65,65.5,69.8,75.5,97.6,113.8,117.8,122,129.5,141.5,160.5,176.5,183.8]),
33: ('The three situations are numbered on teal. Watch how the student practices talking to Mom. Navy starts with Danger. Sophie’s story uses a turned photo frame and a phone with no readable messages. Listen for “If someone may be in danger, get help now.” The U.S. numbers stay through the first move, followed by the counselor’s door and a reminder about safety and secrecy.',
[(0,'Opening'),(66.16,'Three situations'),(76.2,'Venting'),(90.1,'Preparation'),(95.26,'What to say to Mom'),(103.75,'Danger'),(119.86,'Content warning'),(122.75,'Sophie’s story'),(134.9,'The conversations'),(161.25,'What the family found'),(165.7,'A black box'),(169.16,'Get help now'),(189.18,'Leave the chat'),(200.48,'Do it now'),(210.12,'Tell someone anyway'),(217.1,'Safety outranks secrecy'),(221.13,'The next move'),(226.6,'Takeaway')],[70,101.8,107,124.7,131,141,164.55,168,169.23,196,208,214,219.3,223,231]),
34: ('The female course narrator now carries the full lesson. A one-second pause separates the detector warning from the three checks. The group chat gives you a moment to decide what to say. Compare the dates on the clip and the school website. A real video can have a misleading caption. Listen for the student’s request for help at 1:45.',
[(0,'Opening'),(4.04,'Half-second pause'),(47.32,'Two ways to get fooled'),(55.2,'Suspect a fake?'),(90.23,'Emotional cue'),(100.4,'Detector limits'),(106.57,'Three checks'),(110.1,'Source'),(115.14,'Context'),(123.45,'Corroboration'),(129.2,'Group chat challenge'),(135.33,'Compare dates'),(140.1,'Different weeks'),(140.69,'A real clip can mislead'),(146.08,'Unverified'),(154,'A fake about you?'),(160.27,'Asking for help'),(160.53,'Reporting'),(167.36,'Image safety'),(187.7,'Resources'),(191.8,'Takeaway')],
[53,72,94,112.93,121.5,126.8,134.3,139.85,140.8,148.8,154.16,160.37,165.7,178,190.3,195.5])}
def at(i,t):
 return round(float(np.searchsorted(np.fromfile(work(i)/'clock.bin',np.int32),round(30*t)))/30,2)
def clock(t):
 return f'{int(t)//60}:{int(t)%60:02d}'
def pic(path,t,width=640):
 with av.open(str(path)) as f:
  v=f.streams.video[0];v.thread_count=2;f.seek(int(t/v.time_base),stream=v)
  img=next(x for x in f.decode(v) if x.time>=t-.001).to_image()
 b=BytesIO()
 img.resize((width,width*9//16),Image.Resampling.LANCZOS).save(b,format='JPEG',quality=88)
 return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def put(path,data):
 temp=W/('register-'+path.name)
 temp.write_text(data);temp.replace(path)
def register(selected=None):
 html=E/'index.html';s=html.read_text();baseline=s
 raw=s.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 md=(E/'Review-cuts.md').read_text()
 reports=[]
 parts=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Avoid Traps · Compare the cuts</title>
<style>*{box-sizing:border-box}body{background:#faf8f2;color:#14233f;margin:0 auto;padding:2rem 4%;max-width:1280px;font:17px/1.48 system-ui}a{color:#006758;font-weight:650;text-underline-offset:.2em}h1,h2{line-height:1.12;letter-spacing:-.025em;margin-bottom:.5em}h1{font-size:clamp(2.15rem,6vw,4rem)}p{max-width:48em}nav{display:flex;gap:.6em 1.3em;flex-wrap:wrap}section{border-top:2px solid #cdd3d1;margin:2rem 0;padding:1rem 0}.pair{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1.5rem 0}img{display:block;width:100%;border-radius:9px;margin-top:.5rem}small{font-weight:700;color:#893526}@media(max-width:680px){.pair{grid-template-columns:1fr}}</style>
<header><a href="index.html?lesson=27&amp;revision=traps&amp;at=0">Open review tracker ↗</a><h1>Avoid Traps</h1><p>Select a course frame to watch the original scene. Select a revised frame to open the same moment in the tracker.</p><nav>''',
 ''.join(f'<a href="#lesson-{i}">{i} · {titles[i]}</a>' for i in names),'</nav></header>']
 for i in names:
  d=obj['films'][i-1];assert d['i']==i and d['previous'].endswith('/'+src(i).name)
  if (d.get('spaceInstalled') and d.get('localRelease')) or (selected and i not in selected):
   # Leave approved cuts and their original comparison links intact during later edits.
   report=next(v for v in json.loads((B/'manifest.json').read_text()) if v['id']==i)
   assert report['sha256']==sha(out(i))
   if d.get('spaceInstalled'):assert report['sha256']==d['installedSha256']
   reports.append(report)
   previous=(E/sheet).read_text()
   start=previous.index(f'<section id="lesson-{i}"')
   parts.append(previous[start:previous.index('</section>',start)+len('</section>')])
   continue
  m=json.loads((work(i)/'report.json').read_text());reports.append(m)
  assert m['source']==sha(src(i)) and m['sha256']==sha(out(i)) and m['captions']==sha(vtt(i))
  with av.open(str(src(i))) as f: m['courseSeconds']=f.streams.video[0].frames/30
  checks=json.loads((work(i)/'guard/transition-guard.json').read_text())['boundaries']
  m['reviewedWipes']=[a['frame'] for a in checks if not a['pass']]
  if i==27:
   # A continuous three-color wipe crosses the question transition.
   assert all(abs(j-at(i,89.38)*30)<12 or abs(j-at(i,31.76)*30)<12 for j in m['reviewedWipes'])
  elif i==29:
   # Reviewed three wipes, the slide into the definition and the list contracting to make room for its summary.
   assert m['reviewedWipes']==[1070,1291,2197,2653,2781]
  else:assert m['reviewedWipes']=={28:[3349],30:[3877],32:[2336,3033,3676]}.get(i,[])
  text,jumps,stills=guide[i]
  times=[at(i,t) for t in stills];snap=times[0]
  if i==33:times[stills.index(169.23)]=round(m['pickup']['outputStart']+1,2)
  d.setdefault('beforeTraps',{k:d.get(k) for k in ('src','reviewKey','length','revised','jumps','timeline','editLog')})
  timeline=sorted([[a,b,0] for a,b in cuts[i]]+[[a,a,round(g*30)/30] for a,g in holds[i]])
  d.update(src=str(out(i).relative_to(E)),length=clock(round(m['seconds'])),oldLength=clock(round(m['courseSeconds'])),
   vtt=vtt(i).read_text(),poster=pic(out(i),snap,784),pic=pic(out(i),snap,384),snapshotTime=snap,proofTimes=times,
   revised=text,jumps=[[at(i,t),label] for t,label in jumps],timeline=timeline,
   editLog=[[at(i,a),a,'Pause' if g else 'Cut',g or round((b-a)*30)/30] for a,b,g in timeline],
   round2=True,trapsReview=True,spaceReview=True,spaceInstalled=False,queued=False,
   reviewKey='trapsStyleDone',previousReviewKey='reviewCutDone',layoutVersion=m['sha256'][:12],
   layoutComparison=sheet,installed=d['previous'],installedReview=d['beforeTraps']['src'],
   captionRoom=True,captionLines=[[0,m['seconds'],1]])
  if i==28:
   d.update(previousReviewKey='trapsChecksDraftDone',reviewKey='trapsChecksVoiceDone',installedReview='avoid-traps/updated/hallucination-checks-draft.mp4')
  if i==29:
   d.update(previousReviewKey='trapsBiasClueDone',reviewKey='trapsBiasFlowDone',installedReview='avoid-traps/updated/training-bias-before-flow.mp4')
   d['editLog']=[[new,old,label,seconds,d['installedReview']] for new,old,label,seconds in [
    (29.8,31.7,'Teacher websites before the definition',6),(35.8,44.6,'Definition',9.2),
    (47.6,53.1,'Repetition and omission',25.7),(77.3,102.1,'First clue before the list',3.8),
    (81.1,85.5,'Ten entrepreneurs',11.7),(85.3,90.73,'Pause',1),
    (93.1,109.73,'Three moves',3.2),(109.5,122.83,'Outside tech',3.5),(124.8,145.77,'Closing message',4.5)]]
  if i==30:
   d.update(previousReviewKey='trapsDocumentTipsDone',reviewKey='trapsDocumentPausesDone',installedReview='avoid-traps/updated/document-trap-before-pauses.mp4')
   d['editLog']=[x for x in d['editLog'] if x[1]!=108.82]
   d['editLog'].extend([[at(i,108.60),101.15,'Pause before four tips',1,d['installedReview']],
                        [at(i,143.72),128.46,'Pause after Tip 4',1,d['installedReview']]])
  if i==31:
   d.update(previousReviewKey='trapsCollegeDone',reviewKey='trapsHelpDone',installedReview='avoid-traps/updated/trust-trap-before-help.mp4')
   d['editLog']=[x for x in d['editLog'] if x[1]!=56.35]
   d['editLog'].append([at(i,56.16),45.98,'Pause before the comparison',1,'avoid-traps/updated/trust-trap-before-college.mp4'])
   d['editLog'].append([at(i,29.76),at(i,29.76),'Mom’s takeaway',3.82,d['installedReview']])
  if i in (28,30,31):
   labels=[part['label'] for part in m['passages']] if i in (30,31) else ['Three reasons and the 18% example','Being helpful','Probability and truth','Identify the claim','Ask for the source and verify the fact','An unverified result','When to leave it out']
   assert len(labels)==len(m['passages'])
   for read,label in zip(m['passages'],labels):
    start,end=read['anchors'][0][1],read['anchors'][-1][1]
    dur=read['outputEnd']-read['outputStart']
    d['timeline'].append([start,end,dur])
    d['editLog'].append([read['outputStart'],start,label,round(dur,2)])
   d['timeline'].sort()
   d['editLog'].sort()
  if i in (32,34):
   d.update(previousReviewKey='trapsStyleDone',reviewKey='trapsLessonCloseDone' if i==32 else 'trapsCalendarDone')
  if i in (27,32,33):
   d.update(previousReviewKey=d['reviewKey'],reviewKey='trapsVoiceDone')
  if i==32:
   d.update(previousReviewKey='trapsFlatteryTake4Done',reviewKey='trapsFlatteryFeedbackDone',installedReview='avoid-traps/updated/flattery-trap-before-feedback.mp4')
   d['timeline']=[[122.53,126.85,0]]
   d['editLog']=[[64.22,64.22,'Underline the useful feedback',13.64,d['installedReview']],
                 [122.53,122.53,'Cut the early rubric example',4.32,d['installedReview']]]
  if i==27:
   d.update(previousReviewKey='trapsOpeningDone',reviewKey='trapsCurrentDone',installedReview='avoid-traps/updated/opener-before-bridge.mp4')
   read=m['opening']
   d['timeline'].append([read['anchors'][0][1],read['anchors'][-1][1],read['outputEnd']])
   d['timeline'].sort()
   d['editLog'].append([0,0,'Full opening sentence',read['outputEnd'],d['installedReview']])
  if i==33:
   d.update(previousReviewKey=d['reviewKey'],reviewKey='trapsSupportTransitionDone')
  if 'donor' in m:
   donor=m['donor']
   start,end=donor['anchors'][0][1],donor['anchors'][-1][1]
   duration=donor['outputEnd']-donor['outputStart']
   d['timeline'].append([start,end,duration])
   d['timeline'].sort()
   d['editLog'].append([donor['outputStart'],start,'Alternate narration',round(duration,2)])
   if i==27:
    d['editLog'][-1]=[donor['outputStart'],44.33,'Rip current transition',duration-1,d['installedReview']]
    d['editLog'].append([m['bridgePause'][0],49.48,'Pause before questions',1,d['installedReview']])
   d['editLog'].sort()
  if i==33:
   d.update(previousReviewKey='trapsSupportTransitionDone',reviewKey='trapsSupportStoryDone',installedReview='avoid-traps/updated/support-trap-before-story.mp4')
   read=m['pickup']
   assert abs(read['quietEnd']-read['outputEnd']-1)<.001
   d['editLog']=[[at(i,66.16),62.5,'Numbered situations',5.5,d['installedReview']],
    [at(i,95.26),88.37,'Practice talking to Mom',8.4,d['installedReview']],
    [at(i,122.75),114.85,'Sophie’s story',29.8,d['installedReview']],
    [read['outputStart'],144.74,'Spoken transition',round(read['outputEnd']-read['outputStart'],2),d['installedReview']],
    [read['outputEnd'],147.46,'Pause',1,d['installedReview']],
    [at(i,200.48),158.77,'Counselor’s office',9.6,d['installedReview']],
    [at(i,210.12),168.4,'Safety outranks secrecy',11,d['installedReview']]]
  if i==34:
   d.update(previousReviewKey='trapsFakeFocusDone',reviewKey='trapsFakeNarratorDone',installedReview='avoid-traps/updated/fake-trap-before-narrator.mp4')
   v=m['voiceEdits']
   d['editLog']=[[v[j]['output'],before,label,v[j]['duration'],d['installedReview']] for j,before,label in [
    (3,22.933,'Suspect a fake?'),(7,64.033,'Group chat challenge'),(9,76.90,'What the dates tell you'),
    (11,96.1,'A fake about you?'),(13,105.167,'Asking an adult for help')]]
   d['editLog'].insert(1,[40.7,40.7,'Pause before the three checks',14/30,'avoid-traps/updated/fake-trap-before-pause.mp4'])
   d['timeline']=[[4.3,4.3,.5],[14.51,47.32,0],[55.22,90.23,v[3]['duration']],
                  [106.79,106.79,14/30],[106.79,110.12,v[5]['duration']],[128.91,136.78,v[7]['duration']],
                  [140.98,140.98,v[9]['duration']],[153.96,154.39,v[11]['duration']],[160.35,160.38,v[13]['duration']]]
  if i in (30,32):
   d['pageClose']='data:image/jpeg;base64,'+base64.b64encode((R/'course-assets'/names[i]/(names[i]+'-close.jpg')).read_bytes()).decode()
   d['closeCopy']='Uploaded doesn’t mean fully read. Check the original before you rely on the answer.' if i==30 else list(rows(vtt(i)))[-1][2]
  put(E/'transcripts'/f'{i}.txt','Be Smarter Than the Tool   /   Avoid Traps   /   '+d['title']+'\n\n'+'\n\n'.join(f'{clock(a)}   {w}' for a,b,w in rows(vtt(i)))+'\n')
  root=f'index.html?lesson={i}&amp;revision={m["sha256"][:12]}&amp;at='
  warn={33:'This lesson discusses suicide.',34:'This lesson discusses harmful fake images and reporting.'}.get(i)
  parts.append(f'''<section id="lesson-{i}"><nav><a href="#">↑ All eight</a><a href="{root}0">Review from the start ↗</a></nav>
<h2>{i} · {d["title"]}</h2><strong>{d["oldLength"]} → {d["length"]}</strong>''')
  if warn:parts.append(f'<p><small>Content note · {warn}</small></p>')
  parts.append(f'<p>{escape(text)}</p>')
  if i in (30,32):
   end=at(i,170.7 if i==30 else 183.8)
   closeStart=at(i,165.83 if i==30 else 179.9)
   parts.append(f"""<div id="closing-{i}" class="pair"><div><strong>On-page lesson</strong><img alt="{escape(d['closeCopy'])}" src="{d['pageClose']}"></div>
<a href="{root}{closeStart}">Video · {clock(closeStart)}<img alt="Spoken conclusion" src="{pic(out(i),end)}"></a></div>""")
  # The new Training Bias animation follows its own recording. Compare by topic.
  original=[11.9,33.9,48.8,69,84.3,107.4,97.8,102.4,108.1,153.4] if i==29 else stills
  if i==32:original=[24.8,36,49,67,69,71,129.8,76,103,111,121,158,170,192,211,236.2]
  if i==34:original=[53,47.9,94,112.93,121.5,126.8,19.6,139.85,141,148.8,155.65,158.9,165.7,178,190.3,195.5]
  assert len(original)==len(times)
  for t,u in zip(original,times):
   parts.append(f'''<div class="pair"><a href="{d['previous']}#t={t}">Course · {clock(t)}<img alt="{d['title']} original scene" src="{pic(src(i),t)}"></a>
<a href="{root}{u}">Review · {clock(u)}<img alt="{d['title']} revised scene" src="{pic(out(i),u)}"></a></div>''')
  parts.append('</section>')
  md,n=re.subn(fr'^\| {i} \| .*$',f"| {i} | [{d['title']}]({d['src']}) | {d['length']} | [Transcript](transcripts/{i}.txt) · [VTT]({vtt(i).relative_to(E)}) |",md,flags=re.M);assert n==1
  print(i,d['oldLength'],d['length'],times,flush=True)
 put(B/'manifest.json',json.dumps(reports,indent=2)+'\n')
 put(E/sheet,'\n'.join(parts)+'</html>')
 review='[Review all eight Avoid Traps cuts](index.html?lesson=27&revision=traps&at=0) · [Compare course and review frames]('+sheet+') · [Section notes](avoid-traps/updated/REVIEW.md)'
 if '[Flattery Trap conclusion]' not in md:
  md=md.replace('## Avoid Traps\n','## Avoid Traps\n\n[Flattery Trap conclusion](avoid-traps-updated-visuals.html#closing-32) · [Fake Trap date comparison](index.html?lesson=34&revision=traps&at=104)\n')
 md=md.replace('[View frames](avoid-traps-visuals.html) · [Section notes](avoid-traps/REVIEW.md)',review)
 if selected is None or 34 in selected:
  latest=obj['films'][33]
  md=re.sub(r'lesson=34&revision=[^&]+&at=\d+',f"lesson=34&revision={latest['layoutVersion']}&at={int(at(34,135.33))}",md)
 total=sum(int(d['length'].split(':')[0])*60+int(d['length'].split(':')[1]) for d in obj['films'])
 cues=sum(d['vtt'].count('-->') for d in obj['films'])
 md=re.sub('All 53 videos · .*',f'All 53 videos · {total//3600} hours {round(total%3600/60)} minutes · {cues:,} English cues',md)
 def change(before,after):
  nonlocal s
  if after in s:return
  # Later section reviews share the existing tracker controls and overview.
  if "if(d.trapsReview)return 'Avoid Traps review';" in s and 'const traps=films.filter' in s and 'd.futureReview' in s:return
  assert s.count(before)==1,before
  s=s.replace(before,after,1)
 change("['Avoid Traps','avoid-traps-visuals.html']","['Avoid Traps','"+sheet+"']")
 change(" if(d.fullFrameReview)return 'Screen space review';"," if(d.trapsReview)return 'Avoid Traps review';\n if(d.fullFrameReview)return 'Screen space review';")
 change("d.spaceReview?(d.fullFrameReview?'Using the full frame'","d.spaceReview?(d.trapsReview?'What changed in this cut':d.fullFrameReview?'Using the full frame'")
 change("+(d.fullFrameReview&&d.spaceReview?' · Screen space':'')}","+(d.fullFrameReview&&d.spaceReview?' · Screen space':'')+(d.trapsReview&&d.spaceReview?' · New cut':'')}")
 change("const resolved=(d.learningLoop","const resolved=d.trapsReview||(d.learningLoop")
 change("el('p','53 videos · 2,509 English cues')","el('p',films.length+' videos · '+films.reduce((sum,d)=>sum+d.vtt.split('-->').length-1,0).toLocaleString('en-US')+' English cues')")
 change(" v.classList.toggle('caption-room',"," v.classList.toggle('traps-player',!!current?.trapsReview);\n v.classList.toggle('caption-room',")
 change("</style>",""" @media(max-width:620px){
  /* Keep the paused player's controls below the artwork in this review. */
  video#player.traps-player:not(:fullscreen){aspect-ratio:16/11.6;object-fit:contain;object-position:center top;background:#101623}
  video#player.traps-player.caption-room:not(:fullscreen){aspect-ratio:16/13.3;object-position:center 39%}
 }
</style>""")
 change(" if(d.spaceReview||d.spaceInstalled){\n  const link=el('a',d.spaceInstalled?",""" if(d.pageClose&&d.spaceReview){
  const show=el('a','Compare the lesson and video conclusions ↗');
  show.href=d.layoutComparison+'#closing-'+d.i;
  const preview=el('img');preview.src=d.pageClose;preview.alt=d.closeCopy;
  preview.style.cssText='display:block;max-width:100%;width:400px;height:auto;margin:.6em auto;border-radius:8px';
  show.append(preview);pane.append(show);
 }
 if(d.spaceReview||d.spaceInstalled){
  const link=el('a',d.spaceInstalled?""")
 change(" fullFrameQueue();",""" fullFrameQueue();
 const traps=films.filter(d=>d.trapsReview&&d.spaceReview);
 if(traps.length){
  over.append(el('h3','Avoid Traps review · '+traps.length+' videos'),sheetLink('Avoid Traps'));
  for(const d of traps)over.append(choice(d.i,0,d.revised));
 }""")
 change("d.g===group&&!(d.spaceReview&&d.fullFrameReview)","d.g===group&&!(d.spaceReview&&(d.fullFrameReview||d.trapsReview))")
 s=s.replace("show.href=d.layoutComparison+'#closing-32';","show.href=d.layoutComparison+'#closing-'+d.i;")
 s=s.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
 put(E/'Review-cuts.md',md)
 old=clock(round(sum(r['courseSeconds'] for r in reports)))
 new=clock(round(sum(r['seconds'] for r in reports)))
 print(old,new,cues)
 put(B/'REVIEW.md',f"""# Avoid Traps · Review copies

[Start with the opener](../../index.html?lesson=27&revision=traps&at=0) · [Compare scenes](../../{sheet})

Eight course videos ({old}) edited to {new}. The opener shipped locally in `620123c5` and is queued for batch deployment. It uses a continuous take of the opening sentence and a new line about spotting hidden rip currents. Hallucination shipped locally in `4321d0fd` and is queued for batch deployment. It uses take 9 for the explanations and verification steps. Flattery Trap uses take 4 through the introduction to the three moves, then the previous cut from Move 1 through the closing line. Support Trap introduces three numbered situations, illustrates Sophie’s story without recreating any messages and adds a spoken prompt to get help now. The U.S. numbers remain visible throughout the first move. The live videos are unchanged. Document Trap shipped locally in `fba6262a` and is queued for batch deployment. Its four tips and closing message match the lesson. Trust Trap shipped locally in `4affb9c0` and is queued for batch deployment. Training Bias shipped locally in `b6043eaf` and is queued for batch deployment. Support Trap shipped locally in `f209a409` and is queued for batch deployment. Flattery Trap shipped locally in `3e244db2` and is queued for batch deployment. Earlier drafts are still available from the tracker. Each new cut has a separate review checkmark.

"""+'\n\n'.join(f"**[{titles[i]}](../../index.html?lesson={i}&revision=traps&at=0)** · {obj['films'][i-1]['length']}  \n{obj['films'][i-1]['revised']}" for i in names)+"""

## Production notes

Run the following from the project root with the video environment. The original course files must still match the source hashes. The renderer uses the original animation projects, slim course footer and silent URL outro. Training Bias follows a new timeline assembled from takes 4 and 5, the third bridge recording and the earlier course audio. Fake Trap uses the original female narration, the preserved three-checks line, take 3 for the group chat and help request, and take 2 for the different weeks. The export includes a 1080p master, a 720p review copy and matching English captions for each video.

```sh
dir=output/editorial-review/avoid-traps/updated
.video-venv/bin/python "$dir/build.py" render
.video-venv/bin/python "$dir/check.py" allchecks
.video-venv/bin/python "$dir/tracker.py"
node "$dir/verify.cjs"
```

For the last step, serve the tracker on port 18974 with Playwright and Chrome available. The test uses isolated browser contexts. The manifest includes frame counts, source and export hashes, audio correlations, caption counts and edit boundaries. Cuts and holds use the original timeline. The review marks in the tracker use the revised timeline. Flagged wipes are checked frame by frame before the tracker is updated.
""")
 assert html.read_text()==baseline, 'Tracker edited concurrently. Register again using current file.'
 put(html,s)
if __name__=='__main__': register()
