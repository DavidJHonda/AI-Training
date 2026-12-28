"""Update only Start Smarter. Keep the published cuts and their review state available."""
from produce import *
sys.path.insert(0,str(E/'understand-ai/second'))
from tracker import pic,clock,escape
guide={
1:('The notebook, history ideas and phone examples move up with the scene. The opening and closing desk illustrations keep their full width.',
 [[0,'History project'],[22,'Ten ideas'],[55,'Recommendations'],[104,'Navigation']],[3,22.8,56,103.8,132]),
2:('The printing press, poster and three reasons to start now move up together. The poster editor reaches the top edge, with the labels centered in its toolbar.',
 [[0,'The scribe'],[17,'Printing press'],[70,'Spring show poster'],[135,'Closing message']],[7,18,72,81,136.4]),
3:('The robot and chef keep the whole counter in view. The two versions of the playlist stay side by side. The music player fills the space above the new footer.',
 [[0,'Second try'],[114,'Robot and chef'],[139,'Two formats']],[25,109,146,185,203]),
4:('The lunch order and its next word move a little higher to leave more room above the footer. The closing “one word at a time” label also moves up.',
 [[0,'Finish the phrase'],[33,'Model'],[65,'Four examples'],[112,'Next word'],[144,'Closing message']],[4,34,65.8,112,129.8,144]),
5:('The Chinese Room and the pizza example move up. The search strip now meets the top edge, leaving the explanation below the result clear of the footer.',
 [[0,'AI chat'],[92,'Check the context'],[138,'Choosing words']],[6,61,100,139,178]),
6:('The bottle launch uses the top edge for the project name. The price, email and audience examples move up with the two plans.',
 [[0,'Graduation'],[56,'Pricing'],[66,'Email'],[76,'Audience']],[11,58,70,94,166]),
7:('The study choices and notebook move up. The subject, sources and quiz stay together beneath the notebook toolbar. The last three actions sit above the footer.',
 [[0,'To-do list'],[119,'Study aids'],[143,'Notebook'],[208,'Closing message']],[7,51,118,141,171,209])}
from functools import lru_cache
digest=lru_cache(None)(sha)
def still(path,t,width=784):
 # Cache by content so a second review refresh can reuse unmodified stills.
 cache=K/(f'{path.stem}-{digest(path)}-{t}-{width}.txt')
 if not cache.exists():cache.write_text(pic(grab(path,t),width))
 return cache.read_text()
def update():
 bands={i:[[0,count(i)/30,1]] for i in guide}
 proofs=json.loads((X/'manifest.json').read_text())
 path=E/'index.html';html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 index=E/'Review-cuts.md';md=index.read_text()
 sheet=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Start Smarter · Slim footer · Before and after</title>
<style>body{margin:auto;max-width:1120px;background:#faf9f5;color:#14284b;font:17px/1.45 system-ui;padding:24px}h1,h2{font-family:Georgia,serif;font-weight:500}h1{font-size:2.4em}h2{font-size:2em;margin:0}a{color:#106458;font-weight:650}nav{display:flex;gap:18px;flex-wrap:wrap}section{border-top:1px solid #c6ceda;margin:32px 0;padding-top:22px}.row{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0}img{width:100%;display:block;border-radius:8px;margin-top:6px}@media(max-width:720px){.row{grid-template-columns:1fr}body{padding:14px}}</style>
<h1 id="top">Start Smarter · Slim footer</h1><p>Compare the previous header and the slim footer at the same moment. Choose a frame to play that scene in the tracker.</p><nav>''']
 for i in guide:sheet.append(f'<a href="#lesson-{i}">{escape(obj["films"][i-1]["title"])}</a>')
 sheet.append('</nav>')
 for i,(desc,points,snaps) in guide.items():
  f=obj['films'][i-1];old=dst(i);movie=review(i)
  if f.get('thinkComparison') or f.get('numberReview'):
   # Retain the footer archive while later animation passes have their own reviews.
   archive=(E/'start-footer-visuals.html').read_text()
   start=archive.index(f'<section id="lesson-{i}">')
   sheet.append(archive[start:archive.index('</section>',start)+10])
   continue
  assert movie.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
  proof=next(entry for entry in proofs if entry['id']==i)
  assert sha(movie)==proof['sha256'] and sha(old)==proof['prior']
  assert sha(E/f['published'])==proof['sha256' if f.get('spaceInstalled') else 'prior']
  if not f.get('installedReview'):
   assert sha(E/f['src'])==sha(old)
   f.update(installed=f['published'],previousReviewKey='reviewCutDone',installedReview=f['src'],priorLayoutDescription=f['revised'],priorLayoutJumps=f['jumps'])
  md=md.replace(f['installedReview'].removesuffix('.mp4')+'.','start-smarter/footer/'+movie.stem+'.')
  times=sorted(f['priorLayoutJumps']+points)
  f.update(captionRoom=True,src='start-smarter/footer/'+movie.name,spaceReview=not f.get('spaceInstalled',False),revised=desc,jumps=times,captionLines=bands[i],snapshotTime=snaps[1],poster=still(movie,snaps[0]),pic=still(movie,snaps[1]),reviewKey='slimFooterDone',layoutVersion=proof['sha256'][:12],layoutComparison='start-footer-visuals.html')
  sheet.append(f'<section id="lesson-{i}"><h2>{escape(f["title"])}</h2><p>{escape(desc)}</p>')
  old=E/f['installedReview']
  status='Installed' if f.get('spaceInstalled') else 'Review'
  for t in snaps:
   sheet.append(f'<div class="row"><a href="{f["installedReview"]}#t={t}">Before · {clock(t)}<img src="{still(old,t,640)}" alt="Earlier scene"></a><a href="index.html?lesson={i}&amp;revision=space&amp;at={t}">{status} · {clock(t)}<img src="{still(movie,t,640)}" alt="Revised scene"></a></div>')
  sheet.append('<a href="#top">Back to lessons ↑</a></section>')
 (E/'start-footer-visuals.html').write_text('\n'.join(sheet)+'</html>\n')
 md=md.replace('Start Smarter includes the detailed review edits already pushed.', '[Compare the seven Start Smarter slim footer reviews](start-footer-visuals.html). The published videos are unchanged. Each review has its own checkmark.\n\n')
 html=html.replace("['Start Smarter','start-smarter-visuals.html']","['Start Smarter','start-footer-visuals.html']")
 html=html.replace("if(d.detail){","if(d.detail&&!d.layoutComparison){")
 html=html.replace("if(d.layoutComparison&&!d.localRelease){","""if(d.detail&&d.layoutComparison&&!d.localRelease){
  const row=el('p','The course video is unchanged. Your earlier notes are saved. This review has its own checkmark. ');
  const installed=el('a','Open the published video ↗');
  installed.href=d.installedReview;installed.target='_blank';installed.rel='noopener';
  row.append(installed);pane.append(row);
 }else if(d.layoutComparison&&!d.localRelease){""") if 'if(d.detail&&d.layoutComparison&&!d.localRelease)' not in html else html
 html=html.replace('14 published cuts · 7 queued · 32 review cuts','7 published cuts · 7 queued · 39 review cuts')
 html=html.replace('Start Smarter · Published','Start Smarter · Slim footer review').replace('All seven videos include the detailed review edits. Scene buttons use the updated times. Your original notes and review progress are preserved. The Start Smarter edits have been pushed.','All seven review copies use the slim footer. Narration, captions and timing match the published videos. Your earlier notes and checkmarks are saved separately.')
 # Add space outside the picture only when native captions are showing.
 if 'function syncCaptionRoom()' not in html:
  html=html.replace('</style>',"""video#player.caption-room:not(:fullscreen){
 aspect-ratio:16/10.5;object-fit:contain;object-position:center bottom;background:#101623
}
</style>""",1)
  html=html.replace('function openFilm(i,at=null,selected=null){',"""function syncCaptionRoom(){
 v.classList.toggle('caption-room',!!current?.captionRoom&&v.textTracks[0]?.mode==='showing')
}
v.textTracks.addEventListener('change',syncCaptionRoom);
function openFilm(i,at=null,selected=null){""").replace("track.track.mode=cc?'showing':'hidden';","track.track.mode=cc?'showing':'hidden';syncCaptionRoom();")
 index.write_text(md.replace('\n\n The Work With AI opener','\n\nThe Work With AI opener'))
 out=path.with_suffix('.stage')
 out.write_text(html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1))
 out.replace(path)
if __name__=='__main__':update()
