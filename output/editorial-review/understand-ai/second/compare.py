"""Build a local earlier/revised comparison from decoded web video frames."""
from tracker import *
times={17:9.27,18:144.24,19:42,20:170,21:147.6,22:172,23:115.34,24:111.04,25:143.45,26:83.35}
def comparison():
 guide=json.loads((B/'guide.json').read_text())
 films=json.loads((E/'index.html').read_text().split('cuts}=',1)[1].splitlines()[0][:-1])['films']
 title=lambda i:escape(films[i-1]['title'])
 template=(E/'understand-ai-style-visuals.html').read_text()
 page=template.split('<header id="top">',1)[0].replace('Video review','Revised animations')
 page+='''<header id="top"><div><small>Be Smarter Than the Tool &nbsp; / &nbsp; Revised animations</small><h1>Understand AI</h1><p>Compare matching scenes from the earlier and revised cuts. Probability &amp; Prediction is 21.8 seconds shorter. Tokens is 22.4 seconds shorter. Choose a scene to open it in the tracker with your notes.</p></div></header><main><section>
<div class="tools"><a class="review" href="index.html?lesson=17&amp;revision=second">Start the review ↗</a><a href="understand-ai-visuals.html">View all 30 frames ↗</a></div><nav>'''
 page+=''.join(f'<a href="#lesson-{i}">{title(i)}</a>' for i in times)+'</nav></section>'
 for i,t in times.items():
  f=films[i-1];d,w,prior,out=files(i);desc,cues,_=guide[str(i)]
  page+=f'<article id="lesson-{i}"><small>{i-16:02} &nbsp; / &nbsp; {f["length"]}</small><h2>{title(i)}</h2><p>{escape(desc)}</p><div class="pair">'
  if i in (18,20,21):prior,out=out,E/f['src']
  if i==21:prior=E/f['priorReview']
  for label,path in [('Earlier review',prior),('Revised',out)]:
   if i==18:t=156.4 if path==prior else 134.6
   if i==20:t=189 if path==prior else 166.6
   if i==21:t=124.43 if label=='Earlier review' else 118.5
   a=pic(grab(path,t),864);link=str(path.relative_to(E))+'#t='+str(max(0,int(t)-2))
   page+=f'<figure><figcaption>{label} · {clock(t)}</figcaption><a href="{link}"><img alt="Play {title(i)} near {clock(t)}, {label.lower()}" width="864" height="486" style="height:auto" src="{a}"></a></figure>'
  page+='</div><nav>'
  for at,name in cues:page+=f'<a href="index.html?lesson={i}&amp;revision=second&amp;at={at}">{clock(at)} {escape(name)}</a>'
  page+=f'</nav><div class="tools"><a class="review" href="index.html?lesson={i}&amp;revision=second">Review in tracker ↗</a><a href="#top">Back to top ↑</a></div></article>'
 page+='''<footer>See the tracker for each lesson’s release status. The tracker also links to the published lesson and the earlier review. <a href="understand-ai-style-visuals.html">Original evaluation ↗</a></footer></main></html>'''
 replace_file(E/'understand-ai-revised-visuals.html',page+'\n')
if __name__=='__main__':comparison()
