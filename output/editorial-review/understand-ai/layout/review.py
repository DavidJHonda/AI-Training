"""Refresh the five review copies and their side-by-side comparisons."""
from build import *
from tracker import pic,clock,escape
guide={
22:('The slim navy footer replaces the header throughout Transformer. The logo and text are 20% smaller. Compare the example at 2:25 with the previous review, then check the closing message and the full-screen URL card. The narration and caption text are unchanged. Some captions now use the space above the example.',
 [[0,'Essay exchange'],[28.5,'Light'],[47.2,'Cat or milk?'],[84,'One word at a time'],[109.8,'Transition to parallel reading'],[133.7,'Attention'],[145,'Transformation'],[157,'Compare light'],[175,'Compare pronouns'],[204,'Bus example'],[216,'Word order'],[232,'Position numbers'],[248.3,'Closing message']],
 [3.7,30,56,111.4,141,145,158,172,189,240,253],
 [[0,5.5,23.2],[5.5,10,12.2],[10,16.6,2],[16.6,38.4,23.2],[38.4,43,2],[43,74.5,23.2],[74.5,83,2],[83,93.5,23.2],[93.5,107,2],[107,133,23.2],[133,153,38.6],[153,156.9,12.2],[156.9,212.7,23.2],[212.7,216,2],[216,248,23.2],[248,256,12.2]]),
23:('The rainstorm example uses the same white sentence box as Transformer at 2:16. At 1:40, the green line connects “cat” to “It” above the changing values. The box stays in place through the result.',
 [[4.4,'First read'],[16,'Read it again'],[31,'Missing idea'],[83,'Follow “It”'],[91.3,'Starting values'],[96.8,'First update'],[100,'Cat and “It”'],[102.6,'Layer 2'],[109.1,'More layers'],[119.6,'Result'],[139.5,'A few reads'],[165.6,'Closing message']],
 [8,18,85,89,94,100,105,115,126],
 [[4.3,19.5,12.2],[19.5,38.6,23.2],[58.6,77,23.2],[82.7,129.6,2],[133.8,148,23.2],[158,167,23.2],[167,175,12.2]]),
24:('Coordinates and distance clues appear above the city map. The drink scores and citrus comparison have more room below the question. The pronoun moves across the lower part of the frame while the sentence stays visible.',
 [[11,'Starting and final values'],[32,'City map'],[75,'Seven ratings'],[103.4,'Drink A'],[108,'Matching scores'],[111,'Predict the citrus score'],[120.2,'Compare the gaps'],[130,'Drink B'],[169.5,'Position of “cat”'],[179.5,'Move “It”'],[195,'Closing message']],
 [40,78,110,116,122,133,185],
 [[4.4,19.4,23.2],[25.3,68,23.2],[75.1,149.2,23.2],[164.8,169.4,23.2],[169.4,201,12.2]]),
25:('The question starts centered. Its tokens rise to make room for the positions, vectors and connections. The two question marks line up. The reply and the choices below it move as each new token arrives.',
 [[12.5,'One question'],[20,'Tokens and positions'],[30,'Layers'],[52,'Question mark'],[62,'Compare questions'],[91,'Jelly or pepper?'],[113,'First prediction'],[123,'Follow “You”'],[142,'Predict “could”'],[169,'Name choices'],[185,'Finish the reply'],[197,'Closing message']],
 [14,28,41,65,142,177,187],
 [[3.6,8.3,12.2],[8.3,12.4,23.2],[12.4,19.9,12.2],[19.9,47.5,23.2],[47.5,50.9,12.2],[50.9,105.9,23.2],[110.5,203,12.2]]),
26:('The first two chats use larger question and answer lines. The odds and draws sit lower, with the selected names aligned to the chart. The repeated replies move up as new ones appear. The temperature comparison keeps all three columns visible.',
 [[0,'First chat'],[5.3,'New chat'],[35,'Next token'],[44,'Example odds'],[57,'22 out of 100'],[69,'Five draws'],[80,'Draw four'],[95,'Repeating answers'],[103,'Different choices'],[112,'Rex or Biscuit?'],[135,'Temperature'],[166,'Compare Spot'],[176,'Closing message']],
 [12,47,63,84,101,158,181],
 [[0,14.4,23.2],[29,34.4,23.2],[34.4,43.8,12.2],[43.8,56.8,23.2],[56.8,65.9,12.2],[73.3,130.8,23.2],[135.2,165.5,22.7],[165.5,182,23.2]])}
# Use the open top edge for captions that would otherwise cover a footer or chart.
for lesson in range(23,27):
 desc,points,snaps,bands=guide[lesson]
 filled=[];start=0
 for a,b,pos in bands:
  if start<a:filled.append([start,a,2])
  filled.append([a,b,pos]);start=b
 prefix='' if lesson==23 else 'The slim footer replaces the header. Caption placement uses the new space above the examples. '
 guide[lesson]=(prefix+desc,points,snaps,filled)

def update():
 path=E/'index.html';html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 index=E/'Review-cuts.md';md=index.read_text()
 sheet=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Understand AI · Slim footer · Before and after</title>
<style>body{margin:auto;max-width:1120px;background:#faf9f5;color:#14284b;font:17px/1.45 system-ui;padding:24px}h1,h2{font-family:Georgia,serif;font-weight:500}h1{font-size:2.4em}h2{font-size:2em;margin:0}a{color:#106458;font-weight:650}nav{display:flex;gap:18px;flex-wrap:wrap}section{border-top:1px solid #c6ceda;margin:32px 0;padding-top:22px}.row{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0}img{width:100%;display:block;border-radius:8px;margin-top:6px}@media(max-width:720px){.row{grid-template-columns:1fr}body{padding:14px}}</style>
<h1 id="top">Understand AI · Slim footer</h1><p>Compare matching scenes from the earlier and revised cuts. Choose a revised frame to play that scene in the tracker.</p><nav>''']
 for i in guide:sheet.append(f'<a href="#lesson-{i}">{escape(obj["films"][i-1]["title"])}</a>')
 sheet.append('</nav>')
 for i,(desc,points,snaps,lines) in guide.items():
  f=obj['films'][i-1];old=original(i);movie=U/old.name
  # Later edits have their own scene clocks. Preserve their comparison rows.
  if f.get('vectorCut') or f.get('answersCut') or f.get('varyCut'):
   comparison=(E/f['layoutComparison']).read_text()
   start=comparison.index(f'<section id="lesson-{i}">')
   sheet.append(comparison[start:comparison.index('</section>',start)+10])
   continue
  assert movie.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
  assert sha(movie)==next(r['sha256'] for r in json.loads((U/'manifest.json').read_text()) if r['id']==i)
  if not f.get('installedReview'):
   f['installed']=f['previous']
   assert sha(E/f['src'])==sha(old)
   f['previousReviewKey']=f['reviewKey']
   f['installedReview']=f['src']
  md=md.replace(f['installedReview'].removesuffix('.mp4')+'.','understand-ai/layout/'+movie.stem+'.')
  snapshot=100 if i==23 else snaps[1]
  f.update(src='understand-ai/layout/'+movie.name,spaceReview=not f.get('spaceInstalled',False),revised=desc,jumps=points,captionLines=lines,snapshotTime=snapshot,poster=pic(grab(movie,snaps[0])),pic=pic(grab(movie,snapshot)))
  f['reviewKey']='transformerFooterDone' if i==22 else 'slimFooterDone'
  f.setdefault('preLayoutReview',f['installedReview'])
  f['installedReview']='understand-ai/layout/'+movie.stem+'-header.mp4'
  f['layoutVersion']=sha(movie)[:12]
  if i!=22:f['previousReviewKey']='spaceReviewDone'
  if i==23:
   f.update(installedReview='understand-ai/layout/layers-before-box.mp4',previousReviewKey='slimFooterDone',reviewKey='layersBoxDone')
  f['layoutComparison']='understand-layout-visuals.html'
  if f.get('pending'):f['pending']['pic']=pic(grab(movie,f['pending']['time']))
  sheet.append(f'<section id="lesson-{i}"><h2>{escape(f["title"])}</h2><p>{escape(desc)}</p>')
  old=E/f['installedReview']
  status='Installed' if f.get('spaceInstalled') else 'Review'
  for t in snaps:
   sheet.append(f'<div class="row"><a href="{f["installedReview"]}#t={t}">Before · {clock(t)}<img src="{pic(grab(old,t),640)}" alt="Earlier scene"></a><a href="index.html?lesson={i}&amp;revision=space&amp;at={t}">{status} · {clock(t)}<img src="{pic(grab(movie,t),640)}" alt="Revised scene"></a></div>')
  sheet.append('<a href="#top">Back to lessons ↑</a></section>')
 (E/'understand-layout-visuals.html').write_text('\n'.join(sheet)+'</html>\n')
 if 'understand-layout-visuals.html' not in md:
  md=md.replace('Open **Video transcript**','[Compare the remaining Understand AI · Slim footer](understand-layout-visuals.html) for Transformer through Why Answers Vary. Playback uses the new review layouts with the same timing as the previous review.\n\nOpen **Video transcript**')
 index.write_text(md)
 html=html.replace("v.src=d.src;$('#direct').href=d.src;", "v.src=d.spaceReview&&d.layoutVersion?d.src+'?v='+d.layoutVersion:d.src;$('#direct').href=v.src;")
 path.write_text(html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1))
if __name__=='__main__':update()
