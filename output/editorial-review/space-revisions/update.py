"""Update the local screening room, its revision shortcuts and comparison sheet."""
from render import *
import base64,io
from html import escape
guide={
3:('The first difference fills the space under the heading. It moves up as the second difference arrives. The password decision tree stays anchored.',[(11,'Two differences'),(15,'First point'),(19,'Second point enters'),(20.5,'Both points')],[15,20.5]),
4:('The first example starts lower. Each new example lifts the stack by a smaller amount so the final four rows sit near the center above the footer.',[(59,'Examples begin'),(61,'First strip'),(63,'List builds'),(66,'Four examples')],[61,63,66]),
7:('“Who does the thinking?” starts in the center and moves up for “You do.” The final line sits closer to the answer, above the controls.',[(195.5,'Closing question'),(198,'Question alone'),(200,'Answer'),(201.5,'Next step')],[198,201.5]),
13:('Nate’s pickup-truck clue starts larger in the center. The circled clue slides left as the truck arrives. The model name sits directly below the truck.',[(53,'Earlier chat'),(55,'Clue'),(59,'Circled preference'),(60.7,'Truck enters'),(64,'Clue and truck')],[55,59,64]),
14:('“Match the check to the task” takes center stage, then moves up for the Fact, Draft and Plan examples. The numbered Dig Deeper heading stays fixed.',[(108,'Dig Deeper'),(110,'Match the check'),(112,'Fact'),(114,'Draft'),(116,'Plan')],[110,114,116]),
21:('The coffee and Coke rows have more space under the heading and between rows. The Fizz explanation moves to the heading while the Fizz label and Coke’s 10 light up together.',[(43,'Two drinks'),(48,'Column names'),(59,'Ratings'),(65,'Mystery drink'),(69,'Vector'),(73,'Fizz and 10'),(76,'Third drink')],[51,65,73,76])}
def pic(path,t,width=640):
 with av.open(str(path)) as c:
  s=c.streams.video[0];s.thread_count=3;c.seek(round(t/s.time_base),stream=s)
  img=next(f for f in c.decode(s) if f.time>=t-.001).to_image()
 buf=io.BytesIO();img.resize((width,round(width*9/16)),Image.Resampling.LANCZOS).save(buf,format='JPEG',quality=91)
 return 'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def clock(t):return '%d:%02d'%divmod(int(t),60)
def save(path,s):
 tmp=path.with_suffix('.stage');tmp.write_text(s);tmp.replace(path)
def update():
 index=E/'index.html';s=index.read_text();raw=s.split('cuts}=',1)[1].splitlines()[0][:-1];o=json.loads(raw)
 docs=E/'Review-cuts.md';md=docs.read_text()
 sheet='space-revisions-visuals.html'
 head=(E/'start-numbers-visuals.html').read_text().split('<h1')[0].replace('Start Smarter · Numbered teaching points','Using the full frame')
 html=[head,'<h1 id="top">Using the full frame</h1><p>Compare the same moment in each version. Select a revised frame to open the tracker at that time. The course videos, narration and captions are unchanged.</p><nav>']
 html.extend(f'<a href="#lesson-{i}">{escape(o["films"][i-1]["title"])}</a>' for i in guide)
 html.append('</nav>')
 for i,(desc,jumps,snaps) in guide.items():
  f=o['films'][i-1];before=live(i);movie=OUT/before.name;cap=movie.with_suffix('.en.vtt')
  assert sha(before)==f['installedSha256'] and f['vtt'].strip()==cap.read_text().strip() and cap.read_bytes()==before.with_suffix('.en.vtt').read_bytes()
  if not f.get('fullFrameReview'):
   assert sha(E/f['src'])==sha(before)
   f['beforeFullFrame']={k:f.get(k) for k in ('src','installedReview','previousReviewKey','layoutComparison','layoutVersion','jumps','reviewKey','revised','snapshotTime','spaceInstalled','queued')}
  old=f['beforeFullFrame']
  src=str(movie.relative_to(E))
  f.update(fullFrameReview=True,spaceReview=True,spaceInstalled=False,queued=False,src=src,installedReview=old['src'],
           previousReviewKey='fullFrameDone' if i==4 else old['reviewKey'],reviewKey='balancedListDone' if i==4 else 'fullFrameDone',layoutComparison=sheet,layoutVersion=sha(movie)[:12],
           snapshotTime=snaps[0],pic=pic(movie,snaps[0],360),revised=desc,jumps=jumps)
  html.append(f'<section id="lesson-{i}"><h2>{escape(f["title"])}</h2><p>{escape(desc)}</p><a href="index.html?lesson={i}&amp;revision=space&amp;at={jumps[0][0]}">Review the full sequence from {clock(jumps[0][0])} →</a>')
  for t in snaps:
   html.append('<div class="row">')
   for file,label,href in [(before,'Course',f['installed']+f'#t={t}'),(movie,'Revised',f'index.html?lesson={i}&revision=space&at={t}')]:
    html.append(f'<a href="{escape(href)}">{label} · {clock(t)}<img src="{pic(file,t)}" alt="{label} frame at {clock(t)}"></a>')
   html.append('</div>')
  html.append('<a href="#top">All six videos ↑</a></section>')
  md=md.replace(old['src'][:-4]+'.',src[:-4]+'.')
 if 'function fullFrameQueue(' not in s:
  s=s.replace('function reviewLabel(d){',"""function reviewLabel(d){
 if(d.fullFrameReview)return 'Screen space review';""")
  s=s.replace("d.spaceReview?(d.varyPair?", "d.spaceReview?(d.fullFrameReview?'Using the full frame':d.varyPair?")
  s=s.replace("if(d.numberReview){\n  const old=el('details')","if(d.numberReview||d.fullFrameReview){\n  const old=el('details')")
  s=s.replace('of (d.learningLoop?[[0,','of (d.fullFrameReview?d.beforeFullFrame.jumps:d.learningLoop?[[0,')
  s=s.replace('if(!d.retained)showEdits(d,pane);','if(!d.retained&&!d.fullFrameReview)showEdits(d,pane);')
  s=s.replace("const msg=el('p',d.spaceReview?(d.numberReview?", "const msg=el('p',d.spaceReview?(d.fullFrameReview?'Your notes are saved. This review has its own checkmark. The course video is unchanged. ':d.numberReview?")
  s=s.replace("function overview(){","""function fullFrameQueue(){
 const pending=films.filter(d=>d.spaceReview&&d.fullFrameReview);
 if(!pending.length)return;
 over.append(el('h3','Screen space review · '+pending.length+' videos'));
 const compare=el('a','Compare all six videos ↗');
 compare.href='space-revisions-visuals.html';compare.target='_blank';compare.rel='noopener';over.append(compare);
 for(const d of pending)over.append(choice(d.i,d.jumps[0][0],d.revised));
}
function overview(){""")
  s=s.replace("6 published · 20 shipped locally · 1 retained original · 26 review cuts · 2,509 English cues'),narrationIndex());","53 videos · 2,509 English cues'),narrationIndex());\n fullFrameQueue();")
  a=s.index(" over.append(el('span','Start Smarter · Review complete')")
  b=s.index(' over.append(standards());',a)
  s=s[:a]+""" for(const group of new Set(films.map(d=>d.g))){
   const other=films.filter(d=>d.g===group&&!(d.spaceReview&&d.fullFrameReview));
   if(!other.length)continue;
   over.append(el('span',group+' · '+other.length+' videos'));over.lastChild.className='tag';
   for(const d of other)over.append(choice(d.i,d.jumps?.[0]?.[0]??0,d.revised));
 }
"""+s[b:]
  s=s.replace("function title(d){return (reviewed(d)?'✓ ':'')+String(d.i).padStart(2,'0')+'   '+d.title}", "function title(d){return (reviewed(d)?'✓ ':'')+String(d.i).padStart(2,'0')+'   '+d.title+(d.fullFrameReview&&d.spaceReview?' · Screen space':'')}")
  md=md.replace('[December 26 publication checks]', '[Review the six screen space edits](space-revisions-visuals.html) · [Start with AI is Different](index.html?lesson=3&revision=space&at=11). The course files stay unchanged until approval.\n\n[December 26 publication checks]')
 s=s.replace(raw,json.dumps(o,ensure_ascii=False).replace('</','<\\/'),1)
 save(E/sheet,'\n'.join(html));save(docs,md);save(index,s)
if __name__=='__main__':update()
