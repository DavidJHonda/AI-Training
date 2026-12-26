"""Refresh review-only data, comparisons and jump points after verification."""
from build import *
from tracker import pic,clock,escape
guide={
 17:('The two math examples and the dog exchange are larger. “Three questions” starts in the center and moves up as the list appears.',
 [[0,'Calculus'],[5.6,'Arithmetic'],[50,'Name the dog'],[55,'Three questions']], [4,9,53,56,65],
 [[0,10,12.2],[49.25,58.5,12.2],[58.5,66.5,23.2]]),
 18:('The dog question moves up when the answer begins. Both sets of choices sit lower, with a wider gap below “You could name him.” The closing sentence is centered.',
 [[103.3,'Dog question'],[106.4,'Unfinished reply'],[113.3,'Name probabilities'],[123,'Next prediction'],[131,'Closing message']],[104,111,120,128,135],
 [[103,113,12.2],[113,130.9,25.6],[130.9,137,12.2]]),
 19:('The training loop starts in the center. The wrong answer moves aside so the correction can sit beside it. The captions clear both messages in the example with Spot.',
 [[59,'Training loop'],[62.4,'Guess, Check, Adjust'],[172.1,'Check the math'],[179.2,'Fixed weights']],[61,68,174,177,187],
 [[57,70,12.2],[172,179,12.2],[179,188,23.2]]),
 20:('There is more room below “What comes to mind?” and “In this tokenizer.” Each token lines up with its ID as the question splits and the reply comes back together. The closing lines are centered as they appear.',
 [[111.8,'What comes to mind?'],[118,'In this tokenizer'],[120,'Token 4719'],[129.6,'Send the question'],[136.3,'Split into tokens'],[143,'Match the IDs'],[153.3,'Decode the reply'],[163.4,'Closing message']],[116,123,131,147,160,168],
 [[111.8,129.55,26.5],[129.55,163,23.2],[163,170,12.2]]),
 15:('The student and AI take turns in the center of the screen. Both replies stay above the phone controls.',
 [[46.4,'Summer business'],[52.1,'First reply'],[58,'Student follow-up'],[62,'Second reply']],[47,56,59,64],
 [[46.3,71.95,27.9]])
}
def update():
 path=E/'index.html';html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 index=E/'Review-cuts.md';md=index.read_text()
 sheet=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lesson layouts · Before and after</title>
<style>body{margin:auto;max-width:1120px;background:#faf9f5;color:#14284b;font:17px/1.45 system-ui;padding:24px}h1,h2{font-family:Georgia,serif;font-weight:500}h1{font-size:2.4em}h2{font-size:2em;margin:0}a{color:#106458;font-weight:650}nav{display:flex;gap:18px;flex-wrap:wrap}section{border-top:1px solid #c6ceda;margin:32px 0;padding-top:22px}.row{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0}img{width:100%;display:block;border-radius:8px;margin-top:6px}@media(max-width:720px){.row{grid-template-columns:1fr}body{padding:14px}}</style>
<h1 id="top">Lesson layouts</h1><p>The same moment before and after each layout change. Choose a revised frame to play that scene in the tracker.</p><nav>''']
 for i in guide:sheet.append(f'<a href="#lesson-{i}">{escape(obj["films"][i-1]["title"])}</a>')
 sheet.append('</nav>')
 for i,(desc,points,snaps,lines) in guide.items():
  f=obj['films'][i-1];old=original(i);movie=U/old.name
  assert (E/f['installed']).resolve()==old and movie.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
  if not f.get('installedReview'):
   assert sha(E/f['src'])==sha(old)
   f['previousReviewKey']=f['reviewKey']
   f['installedReview']=f['src']
  md=md.replace(f['installedReview'].removesuffix('.mp4')+'.','screen-space/'+movie.stem+'.')
  f.update(src='screen-space/'+movie.name,spaceReview=not f.get('spaceInstalled',False),reviewKey='spaceReviewDone',revised=desc,jumps=points,captionLines=lines,snapshotTime=snaps[1],poster=pic(grab(movie,snaps[0])),pic=pic(grab(movie,snaps[1])))
  if f.get('pending'):f['pending']['pic']=pic(grab(movie,f['pending']['time']))
  sheet.append(f'<section id="lesson-{i}"><h2>{escape(f["title"])}</h2><p>{escape(desc)}</p>')
  old=E/f['installedReview']
  status='Installed' if f.get('spaceInstalled') else 'Review'
  for t in snaps:
   sheet.append(f'<div class="row"><a href="{f["installedReview"]}#t={t}">Before · {clock(t)}<img src="{pic(grab(old,t),640)}" alt="Earlier scene"></a><a href="index.html?lesson={i}&amp;revision=space&amp;at={t}">{status} · {clock(t)}<img src="{pic(grab(movie,t),640)}" alt="Revised scene"></a></div>')
  sheet.append('<a href="#top">Back to lessons ↑</a></section>')
 (E/'screen-space-visuals.html').write_text('\n'.join(sheet)+'</html>\n')
 if 'screen-space-visuals.html' not in md:
  md=md.replace('Open **Video transcript**','[Compare the five layout reviews](screen-space-visuals.html) for lessons 15 and 17–20. The table links to the new review copies. The installed versions are unchanged.\n\nOpen **Video transcript**')
 index.write_text(md)
 path.write_text(html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1))
if __name__=='__main__':update()
