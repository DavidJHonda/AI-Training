"""Register only the voyage cut. Keep notes, prior movies and all other entries intact."""
from voyage import *
from tracker import sheet
import html
def put(path,s):
 new=w/('new-'+path.name);new.write_text(s);new.replace(path)
def register():
 m=json.loads((D/'manifest.json').read_text())
 assert m['sha256']==sha(movie) and m['captions']==sha(webvtt) and m['source']==sha(source)
 a=E/'index.html';s=a.read_text()
 raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
 payload=json.loads(raw)
 entry=payload['films'][34]
 assert entry['i']==35 and entry['layoutVersion'] in ('6cd95ee8beea',meta['sha256'][:12],m['sha256'][:12])
 previous=str(source.relative_to(E))
 now=str(movie.relative_to(E))
 if entry['src']==previous:
  (w/'previous-entry.json').write_text(json.dumps(entry))
  entry['beforeVoyage']={k:entry[k] for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','timeline','revised')}
 assert entry['beforeVoyage']['src']==previous
 msg='Compare two futures on the same street. Follow the dotted route on a single nautical chart through the worrier’s forecast, clear sailing and an unexpected coast. The original explanation of “modern monsters” is back at 0:53.'
 jumps=[[0,'Compass'],[6.7,'Two forecasts'],[27.8,'Uncharted water'],[38.5,'Sea monster'],[48.4,'The worrier'],[52.8,'Modern monsters'],[58.2,'The optimist'],[66.5,'The voyage'],[73.7,'New coastline'],[92,'Three questions'],[109.55,'Closing']]
 length=clock(int(m['seconds']+.5))
 key=m['sha256'][:12]
 entry.update(src=now,installedReview=previous,oldLength='2:10',length=length,layoutVersion=key,
  previousReviewKey='voyage35Done',reviewKey='chart35Done',revised=msg,jumps=jumps,proofTimes=[2.4,4.9,13,19,40,54,62,77.8,106,113],poster=pic(movie,1.2,784),pic=pic(movie,78.1,384),snapshotTime=78.1,
  vtt=webvtt.read_text(),captionLines=[[0,m['seconds'],1]],timeline=[[x,y,0] for x,y in cuts],
  editLog=[[at(x),x,'Cut',y-x,previous] for x,y in cuts])
 line=json.dumps(payload,ensure_ascii=False)
 assert '</script>' not in line.lower()
 updated=s.replace(raw,line,1)
 assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==payload
 text='Be Smarter Than the Tool   /   Navigate the Future   /   Navigate the Future\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(webvtt))+'\n'
 root=f'index.html?lesson=35&amp;revision={key}&amp;at='
 path=E/sheet
 doc=path.read_text()
 start=doc.index('<section id="lesson-35">')
 stop=doc.index('</section>',start)
 section=[f'<section id="lesson-35"><nav><a href="#">↑ All nine</a><a href="{root}0">Review from the start ↗</a></nav>',f'<h2>35 · Navigate the Future</h2><strong>2:10 → {length}</strong>',f'<p>{html.escape(msg)}</p>']
 for before,after in [(9.095,2.4),(18.695,12),(24.695,18),(48.695,42),(63.9,51.3),(69,62.3),(83.8,77.9),(92.1,85.5),(124.8,113.1)]:
  section.append(f'<div class="pair"><a href="{previous}#t={before}">Earlier · {clock(before)}<img alt="Previous opener" src="{pic(source,before)}"></a>\n<a href="{root}{after}">Review · {clock(after)}<img alt="New opener" src="{pic(movie,after)}"></a></div>')
 comp=doc[:start]+'\n'.join(section)+doc[stop:]
 info=E/'Review-cuts.md';md=info.read_text()
 md,n=re.subn(r'^\| 35 \| .*$',f"| 35 | [Navigate the Future]({now}) | {length} | [Transcript](transcripts/35.txt) · [VTT]({webvtt.relative_to(E)}) |",md,flags=re.M);assert n==1
 active=[x for x in payload['films'] if not x.get('retired')]
 total=sum(int(d['length'].split(':')[0])*60+int(d['length'].split(':')[1]) for d in active)
 cnt=sum(d['vtt'].count('-->') for d in active)
 md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
 notes=B/'REVIEW.md';intro=notes.read_text()
 duration=clock(round(m['seconds']+json.loads((B/'headlines/manifest.json').read_text())['seconds']+sum(x['seconds'] for x in json.loads((B/'manifest.json').read_text())[2:])))
 intro=intro[:intro.index('\n\n',intro.index('[Start with the opener]'))]+f"""

The nine review cuts now run {duration}. Earlier drafts and course copies remain available.

**[Navigate the Future](../../index.html?lesson=35&revision={key}&at=0)** · {length}

{msg}

[Previous opener · 2:10](navigate-the-future-opener.mp4) · [Edit and review notes](voyage/REVIEW.md)

"""+intro[intro.index('**[Loudest Voices]'):]
 assert a.read_text()==s
 for p,v in [(path,comp),(info,md),(notes,intro),(E/'transcripts/35.txt',text),(a,updated)]:put(p,v)
 print(key,length,duration,cnt)
if __name__=='__main__':register()
