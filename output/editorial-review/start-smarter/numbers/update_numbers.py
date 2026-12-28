"""Refresh the five review copies, keeping the published versions and old review state."""
from build import HERE,guide,base,p
from review_start import clock,pic,escape
import json

def save(path,content):
 stage=path.with_suffix('.stage')
 stage.write_text(content)
 stage.replace(path)

def update():
 index=p.E/'index.html'
 html=index.read_text()
 raw=html.split('cuts}=',1)[1].splitlines()[0][:-1]
 obj=json.loads(raw)
 docs=p.E/'Review-cuts.md'
 md=docs.read_text()
 sheet='start-numbers-visuals.html'
 head=(p.E/'start-footer-visuals.html').read_text().split('<h1')[0]
 lines=[head.replace('Slim footer','Numbered teaching points'),
  '<h1 id="top">Start Smarter · Numbered teaching points</h1>',
  '<p>Choose a frame on the right to play the installed or review cut in the tracker. The left column shows the earlier version at the same time.</p><nav>']
 names={i:escape(obj['films'][i-1]['title']) for i in guide}
 lines.extend(f'<a href="#lesson-{i}">{title}</a>' for i,title in names.items())
 lines.append('</nav>')
 checks={r['id']:r for r in json.loads((HERE/'manifest.json').read_text())}
 assert checks.keys()==guide.keys()
 for i,(desc,points,snaps) in guide.items():
  f=obj['films'][i-1]
  old=base(i);movie=HERE/old.name
  prior=str(old.relative_to(p.E));src=str(movie.relative_to(p.E))
  meta=checks[i]
  installed=f.get('numberReview') and f.get('spaceInstalled')
  assert f['src'] in (prior,src) and f['installedSha256']==meta['sha256' if installed else 'prior']
  assert p.sha(movie)==meta['sha256'] and p.sha(movie.with_suffix('.en.vtt'))==meta['captions']
  if not f.get('numberReview'):
   f['beforeNumbers']={k:f[k] for k in ('src','installedReview','previousReviewKey','layoutComparison','layoutVersion','jumps','reviewKey','revised','oldLength','snapshotTime')}
  snap={1:94,2:67,3:148,6:82,7:158}[i]
  priorKey,reviewKey={
   3:('playlistReviewDone','dataRevealDone'),
   6:('launchHeadingDone','marketResearchDone'),
   7:('numberReviewDone','notebookMovesDone'),
  }.get(i,(f['beforeNumbers']['reviewKey'],'posterReviewDone' if f.get('posterRevision') else 'numberReviewDone'))
  if not installed:f.update(numberReview=True,spaceReview=True,spaceInstalled=False,src=src,installedReview=prior,
           previousReviewKey=priorKey,reviewKey=reviewKey,
           layoutComparison=sheet,layoutVersion=meta['sha256'][:12],snapshotTime=snap,
           pic=pic(p.grab(movie,snap)),revised=desc,jumps=points,oldLength=f['beforeNumbers']['oldLength'])
  lines.append(f'<section id="lesson-{i}"><h2>{names[i]}</h2><p>{escape(desc)}</p>')
  for t in snaps:
   lines.append('<div class="row">')
   for path,tag,href in [(old,'Published',prior+f'#t={t}'),(movie,'Installed' if installed else 'Review',f'index.html?lesson={i}&revision=space&at={t}')]:
    lines.append(f'<a href="{escape(href)}">{tag} · {clock(t)}<img loading="lazy" src="{pic(p.grab(path,t),640)}" alt="{tag} frame at {clock(t)}"></a>')
   lines.append('</div>')
  lines.append('<a href="#top">All five lessons ↑</a></section>')
  md=md.replace(prior.removesuffix('.mp4')+'.',src.removesuffix('.mp4')+'.')
 lines.append('</html>\n')
 rule=next(r for r in obj['summary'] if r[0]=='Number connected teaching points')
 rule[1]='Use one primary numbering sequence at a time. Number related steps, moves, checks, reasons and comparison points in teaching order, starting at 1. Pair a dark numeral in a yellow circle with the heading, as in “2 Word choice” in Does AI Think? Keep the number and wording together through the overview, examples and recap. Use checkmarks or bullets for supporting actions, arrows for processes and loops, and plain numbers for data and positions. Standalone lists of questions, actions or sections can keep their own cards, colors and staggered reveals.'
 html=html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
 if 'function reviewLabel(d)' not in html:
  html=html.replace('function changesFor(d){',"""function reviewLabel(d){
 return d.numberReview?'Numbering review':d.thinkComparison?'Comparison review':d.layoutVersion?'Slim footer review':'Layout review';
}
function changesFor(d){""")
  for suffix in [' · English captions',' · ']:
   old=f"(d.thinkComparison?'Comparison review{suffix}':d.layoutVersion?'Slim footer review{suffix}':'Layout review{suffix}')"
   assert old in html
   html=html.replace(old,f"reviewLabel(d)+'{suffix}'")
  html=html.replace("(d.layoutVersion?' · Slim footer review':' · Layout review')","' · '+reviewLabel(d)")
  html=html.replace(" showEdits(d,pane);", """ if(d.numberReview){
  const old=el('details'),cues=el('div');cues.className='jumps';
  old.append(el('summary','Earlier scene shortcuts'));
  for(const [at,name] of d.beforeNumbers.jumps)cues.append(button(clock(at)+'  '+name,'jump',()=>seek(at)));
  old.append(cues);pane.append(old);
 }
 showEdits(d,pane);""")
  html=html.replace("d.spaceReview?'Layout changes'", "d.spaceReview?(d.numberReview?'Numbered teaching points':'Layout changes')")
  html=html.replace("['Start Smarter','start-footer-visuals.html']","['Start Smarter','start-numbers-visuals.html']")
  html=html.replace('23 published · 3 shipped locally · 27 review cuts','18 published · 3 shipped locally · 32 review cuts')
  html=html.replace('Start Smarter · Six published, one shipped locally','Start Smarter · Five numbering reviews')
  html=html.replace('Does AI Think? is queued for batch deployment with the revised pizza example and numbered comparison. The other six videos are published.', 'Review the new numbered headings in lessons 1–3, 6 and 7. The published videos are unchanged. What’s an LLM? and Does AI Think? keep their existing cuts.')
  html=html.replace("d.spaceReview?'The installed video is unchanged. '","d.spaceReview?(d.numberReview?'Your earlier notes are saved. This review has its own checkmark. The published video is unchanged. ':'The installed video is unchanged. ')")
 if sheet not in md:
  md=md.replace('[View frames](start-footer-visuals.html)',f'[Compare the five numbering reviews]({sheet}) · [Earlier footer comparisons](start-footer-visuals.html)')
  md=md.replace('[Resume review with Avoid Traps]', '[Review the five Start Smarter updates](index.html?lesson=1&revision=space&at=48) · [Avoid Traps]')
 save(p.E/sheet,'\n'.join(lines))
 save(docs,md)
 save(index,html)
if __name__=='__main__':update()
