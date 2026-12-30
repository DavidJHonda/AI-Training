"""Register the nine tracker cuts with links to both earlier editions."""
from build import *
from io import BytesIO
from html import escape
import base64
sheet='navigate-the-future-updated-visuals.html'
guide={
35: ('The opening recap is gone. The map now follows two possible routes from today’s shoreline. The three questions lead into the closing boat animation.',
[(10.6,'New opening'),(45,'Uncharted water'),(84,'Two routes'),(115,'Three questions'),(131.7,'Closing')],[13,94,129]),
36: ('Compare Amodei’s prediction with Hinton’s warning and see where they agree. Each uncertainty now leads to one action a student can take. The narrator introduces the speakers by name and skips the recap about columns.',
[(0,'Opening'),(26.3,'Dario Amodei'),(61.5,'Geoffrey Hinton'),(93,'Common ground'),(113.32,'Student choices'),(165.97,'Closing')],[43,101,145]),
37: ('The same dog prompt now has two realistic illustrations. Give students a moment to spot the extra legs, ears and misspelled sign. The narrator explains the second image. Look for the three reasons AI improves and the separate discussion of possible futures.',
[(0,'Opening'),(9.5,'Two responses'),(25.24,'Dog prompt'),(32.96,'Second image'),(104.05,'Three reasons'),(158.2,'Possible futures'),(209.1,'Closing')],[34.9,116,188]),
38: ('Three numbered risks separate problems with control, misuse and goals. Watch the safeguards build one at a time and compare the assignment with what happened during the safety test. A new line introduces the voice cloning scam before the first step.',
[(0,'Opening'),(18.55,'Control'),(54.15,'Safeguards'),(79.25,'Misuse'),(110.16,'Voice cloning'),(170.25,'Goals'),(179.1,'Safety test'),(218,'Red teams'),(247.1,'Closing')],[21,70,204]),
39: ('At 0:15 the narrator introduces all four examples, including flood preparation. Each number returns with its example. The menu readout and forecast stay in place. The conclusion goes straight to what the four examples have in common.',
[(0,'Opening'),(14.95,'Four examples'),(28.7,'Investigate disease'),(79.65,'Find cancer'),(109.9,'Read a menu'),(145.3,'Prepare for a flood'),(182.4,'Common thread'),(187.1,'Closing')],[22.7,104,167]),
40: ('Watch for the tailless rat on the street in Hanoi. Three shorter examples show how the result can differ from the intention. The map returns with a third route, followed by a shorter closing about staying curious.',
[(0,'Hanoi'),(48.4,'A rat without a tail'),(99.66,'Texting'),(120.4,'GPS'),(149,'Wider highways'),(191.5,'Back to the map'),(218.98,'Closing')],[55,117,212]),
41: ('The first minute follows a single phone layout from request to review. The transcript button runs off the edge, then fits. The shorter explanation of goal, plan, act and check returns to the same example and leaves the final decision with you.',
[(0,'Opening'),(6.44,'What an agent does'),(13.43,'Our course'),(27.45,'Request'),(34.8,'Phone test'),(41.32,'Correction'),(59.25,'Other jobs'),(125,'Work changes'),(131.43,'How it works'),(135.62,'Goal'),(140.1,'Plan'),(144.72,'Act'),(148.64,'Check'),(173.95,'Closing')],[26,37,45]),
42: ('Watch one assignment move from sorting 500 reviews to making a recommendation. Compare a broken cable with the AI summary, then try the travel deadline example before the summary appears. The opening guidance and ending are shorter.',
[(0,'Opening'),(27.06,'First job'),(44.46,'Assignment'),(56.33,'Routine work'),(76.43,'Spot the error'),(91.61,'Judgment'),(133.35,'Automate or augment'),(177,'Building expertise'),(212.35,'Read the review'),(229,'Compare the summary'),(245.6,'Closing')],[78,163,235]),
43: ('Follow the spreadsheet from storage to a question about March. The train ticket is part of the sample budget. Calculation counts are framed as a rough example. The focus shifts from the chip to the building, then to four effects on neighbors. Extra title strips and spoken directions are gone.',
[(0,'One file'),(36.9,'March expenses'),(57.5,'Tokens and context'),(84.64,'Rough estimate'),(107,'Compute'),(123.36,'Data center'),(134.16,'Size'),(150.3,'Server racks'),(158.65,'Neighbors'),(168.27,'Electricity'),(179.56,'Water'),(195.3,'Noise'),(205.4,'Jobs'),(234.34,'Closing')],[55,82,199])}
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
def register():
 html=E/'index.html';s=html.read_text()
 raw=s.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 md=(E/'Review-cuts.md').read_text()
 reports=[]
 parts=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Navigate the Future · Compare the cuts</title>
<style>*{box-sizing:border-box}body{background:#faf8f2;color:#14233f;margin:0 auto;padding:2rem 4%;max-width:1280px;font:17px/1.48 system-ui}a{color:#006758;font-weight:650;text-underline-offset:.2em}h1,h2{line-height:1.12;letter-spacing:-.025em;margin-bottom:.5em}h1{font-size:clamp(2.15rem,6vw,4rem)}p{max-width:48em}nav{display:flex;gap:.6em 1.3em;flex-wrap:wrap}section{border-top:2px solid #cdd3d1;margin:2rem 0;padding:1rem 0}.pair{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1.5rem 0}img{display:block;width:100%;border-radius:9px;margin-top:.5rem}small{font-weight:700;color:#893526}@media(max-width:680px){.pair{grid-template-columns:1fr}}</style>
<header><a href="index.html?lesson=35&amp;revision=future&amp;at=0">Open review tracker ↗</a><h1>Navigate the Future</h1><p>Select an earlier frame to watch the original scene. Select a revised frame to open the same moment in the tracker.</p><nav>''',
 ''.join(f'<a href="#lesson-{i}">{i} · {titles[i]}</a>' for i in names),'</nav></header>']
 for i in names:
  d=obj['films'][i-1];assert d['i']==i and d['previous'].endswith('/'+src(i).name)
  assert not d.get('localRelease') and not d.get('spaceInstalled')
  m=json.loads((work(i)/'report.json').read_text());reports.append(m)
  assert m['source']==sha(src(i)) and m['sha256']==sha(out(i)) and m['captions']==sha(vtt(i))
  with av.open(str(src(i))) as f: m['priorSeconds']=f.streams.video[0].frames/30
  checks=json.loads((work(i)/'guard/transition-guard.json').read_text())['boundaries']
  m['reviewedWipes']=[a['frame'] for a in checks if not a['pass']]
  text,jumps,stills=guide[i]
  times=[at(i,t) for t in stills];snap=times[0]
  d.setdefault('beforeFuture',{k:d.get(k) for k in ('src','reviewKey','length','revised','jumps','timeline','editLog')})
  assert d['beforeFuture']['src']==str(src(i).relative_to(E))
  timeline=[[x['start'],x['end'],x['duration']] for x in m['edits']]
  d.update(src=str(out(i).relative_to(E)),length=clock(round(m['seconds'])),oldLength=clock(round(m['priorSeconds'])),
   vtt=vtt(i).read_text(),poster=pic(out(i),snap,784),pic=pic(out(i),snap,384),snapshotTime=snap,proofTimes=times,
   revised=text,jumps=[[at(i,t),label] for t,label in jumps],timeline=timeline,
   editLog=[[round(edit['output'],2),a,'New narration' if g else 'Cut',g or round((b-a)*30)/30,d['beforeFuture']['src']] for (a,b,g),edit in zip(timeline,m['edits'])],
   round2=True,futureReview=True,spaceReview=True,spaceInstalled=False,queued=False,
   reviewKey='futureStyleDone',previousReviewKey='reviewCutDone',layoutVersion=m['sha256'][:12],
   layoutComparison=sheet,installed=d['previous'],installedReview=d['beforeFuture']['src'],
   captionRoom=True,captionLines=[[0,m['seconds'],1]])
  put(E/'transcripts'/f'{i}.txt','Be Smarter Than the Tool   /   Navigate the Future   /   '+d['title']+'\n\n'+'\n\n'.join(f'{clock(a)}   {w}' for a,b,w in rows(vtt(i)))+'\n')
  root=f'index.html?lesson={i}&amp;revision=future&amp;at='
  parts.append(f'''<section id="lesson-{i}"><nav><a href="#">↑ All nine</a><a href="{root}0">Review from the start ↗</a></nav>
<h2>{i} · {d["title"]}</h2><strong>{d["oldLength"]} → {d["length"]}</strong>''')
  parts.append(f'<p>{escape(text)}</p>')
  refs={
   36:("Hinton’s Newsthink interview, August 2026 · Business Insider","https://tech.yahoo.com/ai/articles/godfather-ai-says-very-scary-110327887.html"),
   38:("OpenAI’s account of the safety test","https://openai.com/index/hugging-face-incident-and-the-road-ahead/"),
   43:("Berkeley Lab’s electricity projections","https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025")}
  if i in refs:
   label,url=refs[i]
   parts.append(f'<p><a href="{url}" target="_blank" rel="noopener">{escape(label)} ↗</a></p>')
  for t,u in zip(stills,times):
   parts.append(f'''<div class="pair"><a href="{d['installedReview']}#t={t}">Earlier · {clock(t)}<img alt="{d['title']} original scene" src="{pic(src(i),t)}"></a>
<a href="{root}{u}">Review · {clock(u)}<img alt="{d['title']} revised scene" src="{pic(out(i),u)}"></a></div>''')
  parts.append('</section>')
  md,n=re.subn(fr'^\| {i} \| .*$',f"| {i} | [{d['title']}]({d['src']}) | {d['length']} | [Transcript](transcripts/{i}.txt) · [VTT]({vtt(i).relative_to(E)}) |",md,flags=re.M);assert n==1
  print(i,d['oldLength'],d['length'],times,flush=True)
 put(B/'manifest.json',json.dumps(reports,indent=2)+'\n')
 put(E/sheet,'\n'.join(parts)+'</html>')
 review='[Review all nine Navigate the Future cuts](index.html?lesson=35&revision=future&at=0) · [Compare earlier and revised frames]('+sheet+') · [Section notes](navigate-the-future/updated/REVIEW.md)'
 md=md.replace('[View frames](navigate-the-future-visuals.html) · [Section notes](navigate-the-future/REVIEW.md)',review)
 total=sum(int(d['length'].split(':')[0])*60+int(d['length'].split(':')[1]) for d in obj['films'])
 cues=sum(d['vtt'].count('-->') for d in obj['films'])
 md=re.sub('All 53 videos · .*',f'All 53 videos · {total//3600} hours {round(total%3600/60)} minutes · {cues:,} English cues',md)
 def change(before,after):
  nonlocal s
  if after in s:return
  assert s.count(before)==1,before
  s=s.replace(before,after,1)
 change("['Navigate the Future','navigate-the-future-visuals.html']","['Navigate the Future','"+sheet+"']")
 change(" if(d.trapsReview)return 'Avoid Traps review';"," if(d.futureReview)return 'Navigate the Future review';\n if(d.trapsReview)return 'Avoid Traps review';")
 change("d.spaceReview?(d.trapsReview?'What changed in this cut'", "d.spaceReview?((d.futureReview||d.trapsReview)?'What changed in this cut'")
 change("+(d.trapsReview&&d.spaceReview?' · New cut':'')", "+((d.futureReview||d.trapsReview)&&d.spaceReview?' · New cut':'')")
 change("const resolved=d.trapsReview||","const resolved=d.futureReview||d.trapsReview||")
 change(" v.classList.toggle('traps-player',!!current?.trapsReview);"," v.classList.toggle('traps-player',!!(current?.futureReview||current?.trapsReview));")
 change("d.g===group&&!(d.spaceReview&&(d.fullFrameReview||d.trapsReview))","d.g===group&&!(d.spaceReview&&(d.fullFrameReview||d.trapsReview||d.futureReview))")
 change(" fullFrameQueue();",""" fullFrameQueue();
 const future=films.filter(d=>d.futureReview&&d.spaceReview);
 if(future.length){
  over.append(el('h3','Navigate the Future review · '+future.length+' videos'),sheetLink('Navigate the Future'));
  for(const d of future)over.append(choice(d.i,0,d.revised));
 }""")
 s=s.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
 old=clock(round(sum(r['priorSeconds'] for r in reports)))
 new=clock(round(sum(r['seconds'] for r in reports)))
 print(old,new,cues)
 put(B/'REVIEW.md',f"""# Navigate the Future · Review copies

[Start with the opener](../../index.html?lesson=35&revision=future&at=0) · [Compare scenes](../../{sheet})

The latest tracker drafts ran {old}. The new versions run {new}. Earlier drafts and course copies are still available.

"""+'\n\n'.join(f"**[{titles[i]}](../../index.html?lesson={i}&revision=future&at=0)** · {obj['films'][i-1]['length']}\n\n{guide[i][0]}" for i in names)+"""

## Production notes

The source clocks refer to the previous tracker videos in the parent folder. The renderer uses the animation sources, the approved footer and course outro. Narration takes and timing are recorded in edits.py and manifest.json. The dog comparison uses generated illustrations. The train fare is an invented detail in the example budget.

Run build.py render, then check.py allchecks, then tracker.py in the project video environment. Keep the previous drafts and narration recordings available.
""")
 put(E/'Review-cuts.md',md)
 put(html,s)
if __name__=='__main__':register()
