"""Refresh only lesson 36 after registering the illustrated cut with ../register.py."""
from assemble import O,D,movie,base,masterfile,sha,webvtt,json,rows,w
from tracker import clock,sheet,E
import re
m=json.loads((O/'manifest.json').read_text())
assert sha(movie)==m['sha256'] and sha(masterfile)==m['master'] and sha(webvtt)==m['captions']
key=m['sha256'][:12]
index=E/'index.html';s=index.read_text();raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
data=json.loads(raw);d=data['films'][35]
previous=str(base.relative_to(E));now=str(movie.relative_to(E))
assert d['i']==36 and d['src'] in [previous,now] and not d['spaceInstalled']
if d['src']==previous:
 assert d['layoutVersion']==m['source'][:12]
 d['beforeStudio']=dict((k,d[k]) for k in ('src','oldLength','length','layoutVersion','reviewKey','editLog','jumps','timeline','revised','installedReview'))
before=d['beforeStudio']
msg='All eight replacement lines use Narration-2. Listen for the handoffs between voices, especially at 0:21, 0:41, 1:06 and 1:46. The pictures, wording and runtime are unchanged.'
jumps=[[0,'Start'],[19.4,'What could go right?'],[39.5,'What could go wrong?'],[64,'Remember the prediction?'],[79.6,'Earlier detection'],[85.2,'Common ground'],[89.6,'Benefits and risks'],[94,'Ten years'],[104.2,'Open mic poster'],[150.31,'Closing']]
labels=['First question','Introduce Hinton','Back to Amodei','Earlier detection','Ask the audience','Benefits and risks','Ten years','Open mic poster']
edits=[[e['output'],e['output'],label,e['duration'],previous] for e,label in zip(m['edits'],labels)]
d.update(src=now,layoutVersion=key,previousReviewKey=before['reviewKey'],reviewKey='studio36Done',spaceReview=True,spaceInstalled=False,queued=False,installedReview=previous,oldLength=d['length'],vtt=webvtt.read_text(),revised=msg,jumps=jumps,editLog=edits)
line=json.dumps(data,ensure_ascii=False).replace('</','<'+chr(92)+'/')
updated=s.replace(raw,line,1)
assert json.loads(updated.split('cuts}=',1)[1].splitlines()[0][:-1])==data
transcript='Be Smarter Than the Tool   /   Navigate the Future   /   Loudest Voices\n\n'+'\n\n'.join(f'{clock(x)}   {t}' for x,y,t in rows(webvtt))+'\n'
path=E/sheet
doc=path.read_text()
a=doc.index('<section id="lesson-36">');b=doc.index('</section>',a)
block=re.sub(r'(lesson=36&amp;revision=)[a-f0-9]+',lambda x:x[1]+key,doc[a:b])
block=block.replace(before['revised'],msg)
assert msg in block
info=E/'Review-cuts.md'
md=re.sub(r'^\| 36 \| .*$',f"| 36 | [Loudest Voices]({now}) | 2:42 | [Transcript](transcripts/36.txt) · [VTT]({webvtt.relative_to(E)}) |",info.read_text(),flags=re.M)
notes=D.parent/'REVIEW.md';intro=notes.read_text()
intro=intro[:intro.index('**[Loudest Voices]')]+f"""**[Loudest Voices](../../index.html?lesson=36&revision={key}&at=0)** · 2:42

{msg}

[Previous narration · 2:42](headlines/loudest-voices.mp4) · [Narration notes](headlines/narration-2/REVIEW.md) · [Sources](headlines/REVIEW.md)

"""+intro[intro.index('**[Pace of Change]'):]
assert s==index.read_text()
for p,new in [(E/'transcripts/36.txt',transcript),(notes,intro),(info,md),(path,doc[:a]+block+doc[b:]),(index,updated)]:
 t=w/('update-'+p.name);t.write_text(new);t.replace(p)
print('Registered',key,len(edits),len(list(rows(webvtt))))
