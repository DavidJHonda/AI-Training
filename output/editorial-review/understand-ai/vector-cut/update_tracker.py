"""Apply this review only. Preserve all older review notes and player choices."""
from verify_cut import *
from tracker import clock,pic,escape
def write(path,data):
 stage=path.with_suffix('.stage')
 stage.write_text(data)
 stage.replace(path)
data=json.loads((D/'manifest.json').read_text())
assert data['sha256']==sha(movie) and data['prior']==sha(source)
path=E/'index.html'
html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
f=obj['films'][23]
assert f['i']==24 and f.get('spaceReview')
previous=str(source.relative_to(E))
newsrc=str(movie.relative_to(E))
assert f['src'] in (previous,newsrc)
desc='Plot three cities on the U.S. map, then watch the lines connect each mystery point to the closest city. At 1:13 the narration goes straight from two coordinates to AI. At 1:33 the sentence uses the same white box as Layers and Transformer. “It” moves closer to “cat” while remaining a separate token.'
if not f.get('vectorCut'):
 f['beforeVectorCut']={k:f[k] for k in ('src','length','reviewKey','previousReviewKey','installedReview','timeline','editLog','jumps','oldLength','previous','layoutVersion','revised','captionLines')}
f.update(vectorCut=True,reviewKey='vectorMapDone',previousReviewKey='slimFooterDone',previous=previous,installedReview=previous,src=newsrc,oldLength='3:24',length=clock(round(frames/30)),vtt=caption.read_text(),captionRoom=True,captionLines=data['captionLines'],snapshotTime=54,pic=pic(grab(movie,54)),poster=pic(grab(movie,46)),revised=desc,jumps=guide,layoutVersion=data['sha256'][:12],timeline=[[cut_in/30,cut_out/30-2.7,0]],editLog=[[cut_in/30,cut_in/30,'Removed the taste test',delta/30]])
html=html.replace("const resolved=(d.embeddingsRows&&o.id==='21-narration-122')","const resolved=(d.vectorCut&&o.id==='24-Try a trim')||(d.embeddingsRows&&o.id==='21-narration-122')")
html=html.replace('2,492 English cues',f"{sum(f['vtt'].count('-->') for f in obj['films']):,} English cues")
html=html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
text=(E/'transcripts/24.txt')
transcript=text.read_text().splitlines()[0]+'\n\n'+'\n\n'.join(clock(t)+'   '+' '.join(words.split()) for t,b,words in rows(caption.read_text()))+'\n'
md=E/'Review-cuts.md'
summary=md.read_text().replace('understand-ai/layout/vector-space.', 'understand-ai/vector-cut/vector-space.').replace('vector-cut/vector-space.mp4) | 3:24','vector-cut/vector-space.mp4) | 2:09')
summary=summary.replace('The other three are review copies, with unchanged timing and separate review checkmarks.','The other three are review copies. Vector Space cuts the taste test and goes straight from the map to AI. The on-page exercise remains available.')
sheet=E/'understand-layout-visuals.html'
s=sheet.read_text()
section=['<section id="lesson-24"><h2>Vector Space</h2><p>'+escape(desc)+'</p>']
for t in snaps:
 old=t if t<cut_in/30 else round(t+delta/30,2)
 section.append(f'<div class="row"><a href="{previous}#t={old}">Before · {clock(old)}<img src="{pic(grab(source,old),640)}" alt="Previous scene"></a><a href="index.html?lesson=24&amp;revision=space&amp;at={t}">Review · {clock(t)}<img src="{pic(grab(movie,t),640)}" alt="Revised scene"></a></div>')
section.append('<a href="#top">Back to lessons ↑</a></section>')
s=s[:s.index('<section id="lesson-24"')]+'\n'.join(section)+'\n'+s[s.index('<section id="lesson-25"'):]
s=s.replace('Compare each revision with its previous cut at the same moment.', 'Compare matching scenes from the earlier and revised cuts.')
write(text,transcript);write(md,summary);write(sheet,s);write(path,html)
print(f['length'],f['layoutVersion'],data['cues'])
