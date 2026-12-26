"""Refresh the first five Understand AI review copies without replacing any course file."""
from first_render import *
from html import escape
sys.path.insert(0,str(E/'understand-ai/second'))
from tracker import pic,clock
from functools import lru_cache
digest=lru_cache(None)(sha)
guide={

17:("The calculations, dog example and three questions move up together, leaving the teaching area clear above the footer.",[3,9,23,35,51,64,70]),
18:("The two coins and the dog names use the former header space. The gap between the sentence and the four choices stays intact.",[4,23,57,84,108,120,126,134]),
19:("The training loop and its labels move together. The numbers stay aligned as the model adjusts the weights.",[5,34,67,132,154,175,188,194]),
20:("The examples keep the added space below “What comes to mind?” and “In this tokenizer.” The token IDs move up with their words.",[5,26,66,90,114,128,143,154,168]),
21:("The taste test and the learned values keep their separate rows. The comparison moves up as a unit.",[4,33,63,88,111,119,123,128,145,169,177]),
22:("Already installed. This is the approved slim footer reference. The sentence box, attention and transformation examples are unchanged.",[30,56,141,145,172,189,253])}
def still(path,t,width=784):
 cache=K/f'{path.stem}-{digest(path)}-{t}-{width}.txt'
 if not cache.exists():cache.write_text(pic(grab(path,t),width))
 return cache.read_text()
def update():
 path=E/'index.html';html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 index=E/'Review-cuts.md';md=index.read_text()
 proofs=[]
 sheet=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Understand AI · Slim footer · Before and after</title>
<style>body{margin:auto;max-width:1120px;background:#faf9f5;color:#14284b;font:17px/1.45 system-ui;padding:24px}h1,h2{font-family:Georgia,serif;font-weight:500}h1{font-size:2.4em}h2{font-size:2em;margin:0}a{color:#106458;font-weight:650}nav{display:flex;gap:18px;flex-wrap:wrap}section{border-top:1px solid #c6ceda;margin:32px 0;padding-top:22px}.row{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0}img{width:100%;display:block;border-radius:8px;margin-top:6px}@media(max-width:720px){.row{grid-template-columns:1fr}body{padding:14px}}</style>
<h1 id="top">Understand AI · Slim footer</h1><p>Compare the previous header and the slim footer at the same moment. The first five videos are ready for review. Transformer is already installed. Choose a revised frame to play that scene in the tracker.</p><nav>''']
 for i in guide:sheet.append(f'<a href="#lesson-{i}">{escape(obj["films"][i-1]["title"])}</a>')
 sheet.append('</nav>')
 for i,(desc,snaps) in guide.items():
  f=obj['films'][i-1]
  if i==22:
   old=E/f['installedReview'];movie=E/f['src']
   assert f['spaceInstalled'] and sha(movie)==sha(E/f['installed'])
  else:
   old=original(i);movie=review(i)
   proof=json.loads((K/f'verified-{i}.json').read_text())
   assert sha(movie)==proof['sha256'] and sha(old)==proof['prior']==sha(E/f['installed']), i
   assert movie.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
   if 'beforeFirstFooter' not in f:
    assert sha(E/f['src'])==sha(old)
    f['beforeFirstFooter']={k:f[k] for k in ('spaceInstalled','spaceReview','installedReview','previousReviewKey','reviewKey','queued','revised','jumps','src','captionLines') if k in f}
    f.update(previousReviewKey=f['reviewKey'],installedReview=f['src'],installedQueued=f['queued'])
   md=md.replace(f['installedReview'].removesuffix('.mp4')+'.','understand-ai/footer/'+movie.stem+'.')
   f.update(spaceInstalled=False,queued=False,spaceReview=True,captionRoom=True,captionLines=[[0,proof['seconds'],1]],src='understand-ai/footer/'+movie.name,revised=desc,snapshotTime=snaps[1],poster=still(movie,snaps[0]),pic=still(movie,snaps[1]),reviewKey='slimFooterDone',layoutVersion=proof['sha256'][:12],layoutComparison='understand-footer-visuals.html')
   extra={18:[[0,'Opening'],[120,'Name choices']],19:[[0,'Opening'],[34,'Gather data']],20:[[0,'Opening']]}.get(i,[])
   f['jumps']=sorted(f['beforeFirstFooter']['jumps']+extra)
   proof.update(captionLines=f['captionLines'],scenes=snaps)
   proofs.append(proof)
  label='Installed' if i==22 else 'Review'
  sheet.append(f'<section id="lesson-{i}"><h2>{escape(f["title"])}</h2><p>{escape(desc)}</p>')
  for t in snaps:
   sheet.append(f'<div class="row"><a href="{f["installedReview"]}#t={t}">Before · {clock(t)}<img src="{still(old,t,640)}" alt="Earlier scene"></a><a href="index.html?lesson={i}&amp;revision=space&amp;at={t}">{label} · {clock(t)}<img src="{still(movie,t,640)}" alt="Slim footer"></a></div>')
  sheet.append('<a href="#top">Back to lessons ↑</a></section>')
 (X/'manifest.json').write_text(json.dumps(proofs,indent=2)+'\n')
 sheet.insert(1,'<a href="understand-layout-visuals.html#lesson-23">Remaining four lessons →</a>')
 (E/'understand-footer-visuals.html').write_text('\n'.join(sheet)+'</html>\n')
 md=md.replace('[View frames](understand-ai-visuals.html)','[View frames](understand-footer-visuals.html)').replace('The remaining videos are local review copies.', '[Compare the first six slim footers](understand-footer-visuals.html). Lessons 17–21 have new review copies. Transformer retains its approved footer.').replace('Compare the five layout reviews','See the earlier spacing comparisons')
 html=html.replace("['Understand AI','understand-ai-visuals.html']","['Understand AI','understand-footer-visuals.html']").replace('22 shipped locally · 31 review cuts','17 shipped locally · 36 review cuts')
 start=html.index("if(group==='Understand AI')over.append")
 html=html[:start]+"""if(group==='Understand AI')over.append(el('p','The opener through Embeddings have five new slim footer reviews. The earlier versions remain installed. Transformer already shipped with its slim footer. Layers through Why Answers Vary are still ready for review.'));"""+html[html.index('\n',start):]
 index.write_text(md)
 out=path.with_suffix('.stage')
 out.write_text(html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1))
 out.replace(path)
if __name__=='__main__':update()
