"""Register only the headlines cut. Keep notes, prior movies and all other entries intact."""
from headlines import *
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
 entry=payload['films'][35]
 assert entry['i']==36 and entry['layoutVersion'] in ('758fdb1664cf',meta['sha256'][:12],m['sha256'][:12])
 previous=str(source.relative_to(E))
 now=str(movie.relative_to(E))
 if entry['src']==previous:
  (w/'previous-entry.json').write_text(json.dumps(entry))
  entry['beforeHeadlines']={k:entry[k] for k in ('src','length','layoutVersion','reviewKey','editLog','jumps','timeline','revised')}
 assert entry['beforeHeadlines']['src']==previous
 msg='Follow opposing headlines into two expert predictions. See what both people have in common, then watch the open mic poster take shape from sketch to bulletin board. The narration is unchanged.'
 jumps=[[0,'Conflicting headlines'],[20.63,'What could go right?'],[29.41,'Medical progress'],[40.89,'What could go wrong?'],[57.3,'Unexpected goals'],[65.57,'Amodei’s concern'],[81.11,'Hinton’s hope'],[86.15,'Common ground'],[98.26,'In your hands'],[105.29,'Open mic'],[112.5,'Sketch'],[122,'Color options'],[132.78,'Peer feedback'],[146.4,'Finished poster'],[150.31,'Closing']]
 length=clock(round(m['seconds']))
 key=m['sha256'][:12]
 entry.update(expertSources=json.loads((D/'sources.json').read_text()),src=now,installedReview=previous,oldLength='2:51',length=length,layoutVersion=key,
  previousReviewKey='headlines36Done',reviewKey='print36Done',revised=msg,jumps=jumps,proofTimes=[9,27,39.8,50,64,76,85,94,116,124,135,140,149,156],poster=pic(movie,3,784),pic=pic(movie,148,384),snapshotTime=148,
  vtt=webvtt.read_text(),captionLines=[[0,m['seconds'],1]],timeline=[],
  editLog=[[t,o,desc,d,previous] for t,o,desc,d in [
    (20.63,20.63,"New opening question",1.9),(29.41,33.21,"Removed label",1.23),
    (40.89,60.89,"Hinton’s warning first",24.68),(65.57,46.1,"Back to Amodei",4.99),
    (81.11,85.21,"Hinton on medicine",5.04),(86.15,94.13,"Compare both views",12.11),
    (105.29,113.28,"Poster project",3.77),(150.31,154.53,"Removed recap",4.09)]])
 line=json.dumps(payload,ensure_ascii=False)
 assert '</script>' not in line.lower()
 updated=s.replace(raw,line,1)
 assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==payload
 text='Be Smarter Than the Tool   /   Navigate the Future   /   Loudest Voices\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(webvtt))+'\n'
 root=f'index.html?lesson=36&amp;revision={key}&amp;at='
 path=E/sheet
 doc=path.read_text()
 start=doc.index('<section id="lesson-36">')
 stop=doc.index('</section>',start)
 section=[f'<section id="lesson-36"><nav><a href="#">↑ All nine</a><a href="{root}0">Review from the start ↗</a></nav>',f'<h2>36 · Loudest Voices</h2><strong>2:51 → {length}</strong>',f'<p>{html.escape(msg)}</p>']
 links=json.loads((D/'sources.json').read_text())
 section.append('<p>'+' · '.join(f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(label)}</a>' for label,url in links)+'</p>')
 section.append('<p>Photographs shown cropped · <a href="https://commons.wikimedia.org/wiki/File:Dario_Amodei_at_TechCrunch_Disrupt_2023_01_(cropped).jpg">Dario Amodei by TechCrunch</a> (<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>) · <a href="https://commons.wikimedia.org/wiki/File:Geoffrey_E._Hinton,_2024_Nobel_Prize_Laureate_in_Physics.jpg">Geoffrey Hinton by Arthur Petron</a> (<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a> for this crop).</p>')
 for before,after in [(9,9),(29,27),(44.8,39.95),(81,64),(58.1,76),(92,85),(101,94),(144,140),(154,149)]:
  section.append(f'<div class="pair"><a href="{previous}#t={before}">Earlier · {clock(before)}<img alt="Earlier cut" src="{pic(source,before)}"></a>\n<a href="{root}{after}">Review · {clock(after)}<img alt="New cut" src="{pic(movie,after)}"></a></div>')
 comp=doc[:start]+'\n'.join(section)+doc[stop:]
 info=E/'Review-cuts.md';md=info.read_text()
 md,n=re.subn(r'^\| 36 \| .*$',f"| 36 | [Loudest Voices]({now}) | {length} | [Transcript](transcripts/36.txt) · [VTT]({webvtt.relative_to(E)}) |",md,flags=re.M);assert n==1
 active=[x for x in payload['films'] if not x.get('retired')]
 total=sum(int(d['length'].split(':')[0])*60+int(d['length'].split(':')[1]) for d in active)
 cnt=sum(d['vtt'].count('-->') for d in active)
 md=re.sub(r'All [0-9]+ videos · .*',f'All {len(active)} videos · {total//3600} hours {round(total%3600/60)} minutes · {cnt:,} English cues',md)
 notes=B/'REVIEW.md';intro=notes.read_text()
 duration=clock(round(m['seconds']+json.loads((B/'voyage/manifest.json').read_text())['seconds']+sum(x['seconds'] for x in json.loads((B/'manifest.json').read_text())[2:])))
 intro=re.sub('The nine review cuts now run [0-9:]+',f'The nine review cuts now run {duration}',intro)
 intro=intro[:intro.index('**[Loudest Voices]')]+f"""**[Loudest Voices](../../index.html?lesson=36&revision={key}&at=0)** · {length}

{msg}

[Previous version · 2:51](loudest-voices.mp4) · [Sources and editing notes](headlines/REVIEW.md)

"""+intro[intro.index('**[Pace of Change]'):]
 assert a.read_text()==s
 for p,v in [(path,comp),(info,md),(notes,intro),(E/'transcripts/36.txt',text),(a,updated)]:put(p,v)
 print(key,length,duration,cnt)
if __name__=='__main__':register()
