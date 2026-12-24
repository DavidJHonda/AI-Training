from locate import *
E=W.parent
page=E/'index.html'
s=page.read_text()
raw=s.split('cuts}=',1)[1].splitlines()[0][:-1]
j=json.loads(raw)
r=j['films'][14]
assert r['i']==15 and r['src']=='work-with-ai/beyond-closing/'+movie.name
previous=r['src']
current='work-with-ai/beyond-notebook/'+movie.name
note=r['revised']
newnote='The last two sentences now use the NotebookLM recording from narration-beyond. Select “Hear the closing in context” to start with the rain question. The four moves, examples and animation are unchanged.'
r.update(src=current,revised=newnote,vtt=side.read_text(),reviewKey='beyondNotebookDone',priorReview=previous)
r['jumps'][-1]=[188.15,'NotebookLM ending']
assert (E/current).read_bytes()==movie.read_bytes() and (E/previous).exists()
s=s.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1).replace('d.reviewKey?m.beyondOriginalDone','d.reviewKey?m.beyondClosingDone||m.beyondOriginalDone')
assert json.loads(s.split('cuts}=',1)[1].splitlines()[0][:-1])==j
trans=E/'transcripts/15.txt'
lines=[trans.read_text().splitlines()[0]]
for unit in r['vtt'].strip().split('\n\n')[1:]:
 times,body=unit.split('\n',1)
 t=int(clock(times.split(' --> ')[0]))
 lines.append(f'{t//60}:{t%60:02d}   '+body.replace('\n',' '))
assert len(lines)==60
board=E/'work-with-ai-visuals.html'
assert board.read_text().count(previous)==3
outputs={page:s,trans:'\n\n'.join(lines)+'\n',board:board.read_text().replace(previous,current)}
for f in (W/'REVIEW.md',E/'Review-cuts.md'):
 outputs[f]=f.read_text().replace('beyond-closing/beyond-the-first-answer','beyond-notebook/beyond-the-first-answer').replace(note,newnote).replace('lesson=15&revision=closing','lesson=15&revision=notebook')
for f,data in outputs.items():
 shutil.copy2(f,root/('before-'+f.name))
 tmp=root/('temp-'+f.name);tmp.write_text(data);tmp.replace(f)
