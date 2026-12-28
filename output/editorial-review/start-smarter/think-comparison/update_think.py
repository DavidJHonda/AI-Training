"""Point lesson 5 at the approved-for-review export without touching the course."""
from think import *
from review_start import clock,pic,escape
def save(path,text):
 temp=path.with_suffix('.stage')
 temp.write_text(text)
 temp.replace(path)
movie=N/live.name
meta=json.loads((N/'manifest.json').read_text())
index=E/'index.html';html=index.read_text()
raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
f=obj['films'][4]
assert f['title']=='Does AI Think?' and sha(E/f['installed'])==sha(live)==meta['prior']
assert sha(movie)==meta['sha256'] and f['vtt'].strip()==movie.with_suffix('.en.vtt').read_text().strip()
assert f['src'] in [str(file.relative_to(E)) for file in (live,movie)]
if not f.get('thinkComparison'):
 f['beforeThinkComparison']={key:f[key] for key in ['src','installedReview','previousReviewKey','layoutComparison','layoutVersion','jumps','reviewKey','revised','oldLength','snapshotTime']}
desc='The pizza question, the unsafe answer and the Reddit joke now appear in sequence. At 1:51, three rows compare you and AI. Each number returns with its heading. The voice and timings are unchanged.'
points=[[0,'AI chat'],[42,'Follow the note'],[55,'Match the reply'],[85,'Pizza question'],[89.5,'AI’s suggestion'],[94.6,'Reddit comment'],[103.2,'Missing the joke'],[111.5,'Three differences'],[115.8,'1  Experience and meaning'],[130.5,'2  Word choice'],[140.1,'3  Uncertainty'],[149.8,'Different processes']]
f.update(thinkComparison=True,spaceReview=True,spaceInstalled=False,src=str(movie.relative_to(E)),installedReview=str(live.relative_to(E)),previousReviewKey='slimFooterDone',reviewKey='thinkComparisonDone',layoutComparison='think-comparison-visuals.html',layoutVersion=meta['sha256'][:12],snapshotTime=87,pic=pic(grab(movie,87)),revised=desc,jumps=points,oldLength=f['length'])
assert f['installedSha256']==meta['prior']
html=html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
html=html.replace("d.spaceReview?(d.layoutVersion?'Slim footer review", "d.spaceReview?(d.thinkComparison?'Comparison review':d.layoutVersion?'Slim footer review")
html=html.replace("?'Comparison review':d.layoutVersion?'Slim footer review · English captions'", "?'Comparison review · English captions':d.layoutVersion?'Slim footer review · English captions'")
html=html.replace("?'Comparison review':d.layoutVersion?'Slim footer review · '", "?'Comparison review · ':d.layoutVersion?'Slim footer review · '")
html=html.replace("d.spaceReview?' · Slim footer review':d.queued", "d.spaceReview?(d.thinkComparison?' · Comparison review':' · Slim footer review'):d.queued")
html=html.replace('24 published · 1 shipped locally · 28 review cuts','23 published · 1 shipped locally · 29 review cuts')
html=html.replace('Start Smarter · Published','Start Smarter · One review cut').replace('All seven slim footer videos are published and verified. The previous cuts and review notes are preserved.', 'Does AI Think? has a new comparison to review. All seven published videos are unchanged.')
html=html.replace("const closed=d.items.filter(o=>['3-Try a trim'","const closed=d.items.filter(o=>(d.thinkComparison&&o.id==='5-narration-118')||['3-Try a trim'")
sheet=(E/'start-footer-visuals.html').read_text().split('<h1')[0].replace('Start Smarter · Slim footer · Before and after','Does AI Think? · Before and after')
sheet+='<section id="lesson-5"><h1>Does AI Think?</h1><p>'+escape(desc)+'</p>\n'
for t in [87,93,101,106,110,113,127,139,148]:
 sheet+=f'<div class="row"><a href="{f["installedReview"]}#t={t}">Published · {clock(t)}<img src="{pic(grab(live,t),640)}" alt="Published scene"></a><a href="index.html?lesson=5&amp;revision=space&amp;at={t}">Review · {clock(t)}<img src="{pic(grab(movie,t),640)}" alt="Revised scene"></a></div>\n'
save(E/f['layoutComparison'],sheet+'</section></html>\n')
md=E/'Review-cuts.md'
text=md.read_text().replace('start-smarter/footer/does-ai-think.', 'start-smarter/think-comparison/does-ai-think.')
if 'think-comparison-visuals.html' not in text:text=text.replace('[Compare the seven Start Smarter', '[Review Does AI Think? at 1:25](index.html?lesson=5&revision=space&at=85) · [Compare the new pizza and summary scenes](think-comparison-visuals.html#lesson-5). The published cut is unchanged.\n\n[Compare the seven Start Smarter')
save(md,text.replace('2,492 English cues','2,472 English cues'))
save(index,html)
