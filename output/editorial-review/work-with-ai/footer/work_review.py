"""Refresh the nine Work With AI review copies without replacing any course file."""
from work_verify import *
from html import escape
sys.path.insert(0,str(E/'understand-ai/second'))
from tracker import pic,clock
from functools import lru_cache
digest=lru_cache(None)(sha)
guide={
8:("The two photos and the two study requests move up together. The camera comparison still leads into the example of two students using the same AI.",[4,15,43,49.6,55,73,81]),
9:("The grade examples, the numbered tasks and the trip budget move up. The amounts stay together above the footer.",[5,13,54,65,80,102,133]),
10:("The three apps, burger comparison and train ticket use the former header space. The course recommendation and transfer example keep their timing.",[5,25,52,83,115,154,160]),
11:("The library, search and AI examples move up with the numbered questions. The basketball and debate examples keep the full questions in view.",[6,24,48,84,107,149,160]),
12:("The move numbers, prompts and supporting graphics move up together. The one-second pauses between moves are unchanged.",[7,51,68,83,114,145,176]),
13:("The side-by-side replies and the five sources of context move up. The notebook, memory and laptop examples keep their original timing.",[4,29,43,83,114,128,162,199,208]),
14:("Each step number moves up with its title. “2 · Dig Deeper” stays at the top throughout the examples. The checks and decisions sit above the footer.",[8,43,70,91,110,137,163,184,201]),
15:("The revised student and AI exchange keeps its centered layout. The summer business, follow-up request and closing question move up with the rest of the animation.",[5,48,55,59.8,64,95,157,195]),
16:("Both examples retain the sentence-by-sentence reveals from the latest review. The project schedule and school comparison move up above the footer.",[4,18,58,63,70,96,105,126,137])}
def still(path,t,width=784):
 cache=K/f'{path.stem}-{digest(path)}-{t}-{width}.txt'
 if not cache.exists():cache.write_text(pic(grab(path,t),width))
 return cache.read_text()
def cache_frames(i):
 snaps=guide[i][1]
 for t in snaps:still(original(i),t,640)
 for t in snaps:still(review(i),t,640)
 for t in snaps[:2]:still(review(i),t)
def update():
 path=E/'index.html';html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 index=E/'Review-cuts.md';md=index.read_text()
 proofs=[]
 sheet=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Work With AI · Slim footer · Before and after</title>
<style>body{margin:auto;max-width:1120px;background:#faf9f5;color:#14284b;font:17px/1.45 system-ui;padding:24px}h1,h2{font-family:Georgia,serif;font-weight:500}h1{font-size:2.4em}h2{font-size:2em;margin:0}a{color:#106458;font-weight:650}nav{display:flex;gap:18px;flex-wrap:wrap}section{border-top:1px solid #c6ceda;margin:32px 0;padding-top:22px}.row{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0}img{width:100%;display:block;border-radius:8px;margin-top:6px}@media(max-width:720px){.row{grid-template-columns:1fr}body{padding:14px}}</style>
<h1 id="top">Work With AI · Slim footer</h1><p>Compare the previous header and the slim footer at the same moment. Choose a revised frame to play that scene in the tracker.</p><nav>''']
 for i in guide:sheet.append(f'<a href="#lesson-{i}">{escape(obj["films"][i-1]["title"])}</a>')
 sheet.append('</nav>')
 for i,(desc,snaps) in guide.items():
  f=obj['films'][i-1];old=original(i);movie=review(i)
  assert movie.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
  proof=json.loads((K/f'verified-{i}.json').read_text())
  assert sha(movie)==proof['sha256'] and sha(old)==proof['prior']
  if i!=16:assert sha(E/f['installed'])==sha(old)
  if not f.get('workFooter'):
   assert sha(E/f['src'])==sha(old)
   f['beforeWorkFooter']={key:f[key] for key in ['spaceInstalled','spaceReview','installedReview','previousReviewKey','reviewKey','queued','revised','jumps','src','captionLines'] if key in f}
   f.update(previousReviewKey=f.get('reviewKey','workReviewDone'),installedReview=f['src'],installedQueued=f.get('queued',False))
  md=md.replace(f['installedReview'].removesuffix('.mp4')+'.','work-with-ai/footer/'+movie.stem+'.')
  # Keep the previously shipped version of Beyond the First Answer in the deployment queue.
  f.update(workFooter=True,spaceInstalled=False,queued=False,spaceReview=True,captionRoom=True,captionLines=[[0,proof['seconds'],1]],src='work-with-ai/footer/'+movie.name,revised=desc,snapshotTime=snaps[1],poster=still(movie,snaps[0]),pic=still(movie,snaps[1]),reviewKey='slimFooterDone',layoutVersion=proof['sha256'][:12],layoutComparison='work-footer-visuals.html')
  extra={8:[[0,'Opening']],15:[[0,'Opening'],[96,'Learn with AI'],[193,'Closing question']]}.get(i,[])
  f['jumps']=sorted(f['beforeWorkFooter']['jumps']+extra)
  proof.update(captionLines=f['captionLines'],scenes=snaps)
  proofs.append(proof)
  sheet.append(f'<section id="lesson-{i}"><h2>{escape(f["title"])}</h2><p>{escape(desc)}</p>')
  for t in snaps:
   sheet.append(f'<div class="row"><a href="{f["installedReview"]}#t={t}">Before · {clock(t)}<img src="{still(old,t,640)}" alt="Earlier scene"></a><a href="index.html?lesson={i}&amp;revision=space&amp;at={t}">Review · {clock(t)}<img src="{still(movie,t,640)}" alt="Revised scene"></a></div>')
  sheet.append('<a href="#top">Back to lessons ↑</a></section>')
 (X/'manifest.json').write_text(json.dumps(proofs,indent=2)+'\n')
 (E/'work-footer-visuals.html').write_text('\n'.join(sheet)+'</html>\n')
 md=md.replace('[View frames](work-with-ai-visuals.html)','[View frames](work-footer-visuals.html)').replace('Thinking & Research now has a new review copy for the two prompt changes.', '[Review the nine slim footer versions](work-footer-visuals.html). Thinking & Research retains the revised prompts. The installed videos are unchanged.')
 html=html.replace("['Work With AI','work-with-ai-visuals.html']","['Work With AI','work-footer-visuals.html']")
 html=html.replace('7 published cuts · 14 queued · 32 review cuts','13 shipped locally · 40 review cuts')
 html=html.replace('Work With AI · One queued and one in review','Work With AI · Slim footer review')
 pos=html.index(" over.append(el('p',",html.index('Work With AI · Slim footer review'))
 end=html.index('\n',pos)
 html=html[:pos]+""" over.append(el('p','The opener and eight lessons have slim footer review copies. The installed videos are unchanged. The previous Beyond the First Answer cut is still queued for deployment. Thinking & Research includes the two revised prompts. Earlier notes and checkmarks are preserved.'));"""+html[end:]
 html=html.replace("if(d.localRelease){\n   const msg=", "if(d.localRelease&&!(d.workFooter&&d.spaceReview)){\n   const msg=")
 html=html.replace("}else if(d.layoutComparison&&!d.localRelease){","""}else if(d.workFooter&&d.spaceReview){
  const row=el('p','The installed video is unchanged. This review has its own checkmark. ');
  const installed=el('a','Open installed video ↗');installed.href=d.installed;installed.target='_blank';installed.rel='noopener';row.append(installed);
  if(d.i===16){
    const previous=el('a','Open previous review ↗');previous.href=d.installedReview;previous.target='_blank';previous.rel='noopener';row.append(' · ',previous);
  }
  pane.append(row);
 }else if(d.layoutComparison&&!d.localRelease){""") if 'else if(d.workFooter&&d.spaceReview)' not in html else html
 index.write_text(md)
 out=path.with_suffix('.stage')
 out.write_text(html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1))
 out.replace(path)
if __name__=='__main__':update()
