"""Update only the opener in the shared review tracker."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
from build import *
from tracker import clock, pic, sheet
m=json.loads((D/'manifest.json').read_text())
movie=D/out(27).name
web=movie.with_suffix('.en.vtt')
assert sha(movie)==m['sha256'] and sha(web)==m['captions'] and sha(out(27))==m['source']
key=m['sha256'][:12]
page=E/'index.html'
s=page.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
o=json.loads(raw)
d=o['films'][26]
assert d['i']==27 and d['layoutVersion'] in (key,'40b629bef97a',m['source'][:12])
if d['layoutVersion']==m['source'][:12]:
 d['beforeTwoQuestions']={k:d.pop(k) for k in ['localRelease','queued','installedSha256','installedQueued','installedReview','reviewKey','layoutVersion','revised','jumps','timeline','editLog','src','length'] if k in d}
previous=str(out(27).relative_to(E))
msg='Listen at 0:54 for the smoother transition from “two” to “specific.” The two questions, closing and animation are unchanged.'
duration=clock(round(m['seconds']))
d.update(src=str(movie.relative_to(E)),length=duration,oldLength='1:18',vtt=web.read_text(),layoutVersion=key,reviewKey='twoQuestionsClean27Done',previousReviewKey='twoQuestions27Done',spaceReview=True,spaceInstalled=False,queued=False,installedQueued=False,previous=previous,installedReview=previous,revised=msg,captionLines=[[0,m['seconds'],1]],proofTimes=[51,54.8,58,61.5,67.4],jumps=[[0,'Opening'],[11.37,'Read the water'],[44.67,'AI’s hidden rip currents'],[49.8,'Your goal'],[52.7,'Two questions'],[56,'Sounding sure'],[59.56,'Trusting AI'],[62.34,'Closing']],timeline=[[m['cuts'][0][0],m['cuts'][0][1],0]],editLog=[[54.04,54.04,'Clean narration',1.495,previous],[62.13,62.13,'Cut',5.4,previous]])
d.pop('publication',None)
d.update(snapshotTime=61.5,pic=pic(movie,61.5,384),poster=pic(movie,2,784))
track=f'index.html?lesson=27&revision={key}&at='
active=[x for x in o['films'] if not x.get('retired')]
total=sum(int(x['length'].split(':')[0])*60+int(x['length'].split(':')[1]) for x in active)
cnt=sum(x['vtt'].count('-->') for x in active)
info=E/'Review-cuts.md';md=info.read_text()
md=re.sub(r'^\| 27 \| .*$',f"| 27 | [Avoid Traps]({d['src']}) | {duration} | [Transcript](transcripts/27.txt) · [VTT]({web.relative_to(E)}) |",md,flags=re.M)
md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
md=re.sub(r'\[Opener\]\(index.html\?lesson=27&at=0\) shipped locally in .*?batch deployment\.',f'[Review the two-question opener]({track}52.7).',md)
md=md.replace('lesson=27&revision=40b629bef97a',f'lesson=27&revision={key}')
notes=B/'REVIEW.md'
n=re.sub('The opener shipped locally.*?hidden rip currents\\.','The two-question opener is ready for review.',notes.read_text())
n=re.sub(r'\*\*\[Avoid Traps\].*?\n[^\n]*',f'**[Avoid Traps](../../{track}0)** · {duration}\n\n{msg}',n)
h=E/sheet;old=h.read_text()
root=track.replace('&','&amp;')
new=[f'<section id="lesson-27"><nav><a href="#">↑ All seven</a><a href="{root}0">Review from the start ↗</a></nav>',f'<h2>27 · Avoid Traps</h2><strong>1:18 → {duration}</strong><p>{msg}</p>']
for a,b in [(54.8,54.8),(61.5,61.5),(65,64),(72.5,67.1)]:
 new.append(f'<div class="pair"><a href="{previous}#t={a}">Previous · {clock(a)}<img alt="Earlier opener" src="{pic(out(27),a)}"></a><a href="{root}{b}">Review · {clock(b)}<img alt="Two-question opener" src="{pic(movie,b)}"></a></div>')
a=old.index('<section id="lesson-27">')
html=(old[:a]+'\n'.join(new)+old[old.index('</section>',a):]).replace('↑ All eight','↑ All seven')
trans='Be Smarter Than the Tool   /   Avoid Traps   /   Avoid Traps\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(web))+'\n'
line=json.dumps(o,ensure_ascii=False).replace('</','<\\/')
assert page.read_text()==s and json.loads(line)==o
for path,val in [(info,md),(h,html),(notes,n),(E/'transcripts/27.txt',trans),(page,s.replace(raw,line,1))]:
 path.write_text(val)
print(key,duration,cnt)
