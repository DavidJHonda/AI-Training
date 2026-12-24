from film import *
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def change(p,a,b):
 f=R/p;s=f.read_text();assert s.count(a)==1,a;f.write_text(s.replace(a,b))
rec=json.loads((root/'manifest.json').read_text())[0]
assert rec['sha256']==sha(movie) and rec['captions']==side.read_text().count('-->')==59
assert sha(R/rec['donor']['file'])==rec['donor']['sha256']
assert sha(live)==sha(W/'beyond-closing/published.mp4')
assert not sp.check_output(['git','diff','--cached','--name-only'])
vtt=live.with_suffix('.en.vtt')
for f in [live,vtt,R/'local-captions.js']:
 assert f.read_bytes()==sp.check_output(['git','show','HEAD:'+str(f.relative_to(R))])
p=R/'course-assets/manifest.json'
d=json.loads(p.read_text())
row=next(x for x in d['video_assets'] if x['new']==str(live.relative_to(R)))
assert row['sha256']==sha(live) and rec['seconds']==201.0
row.update(sha256=sha(movie),bytes=movie.stat().st_size,approved='2026-12-24',source_candidate=str(movie.relative_to(R)),duration_seconds=rec['seconds'],approved_candidate_version=2)
for x in d['assets']+d['generated_assets']:
 if x['new'].endswith(('/beyond-the-first-answer-close.jpg','/beyond-the-first-answer-profit.jpg')):
  f=R/x['new']
  assert sha(f)==x['sha256'] and x['bytes']==f.stat().st_size
  if 'height' in x:assert Image.open(f).size==(x['width'],x['height'])
change('index.html','beyond-the-first-answer.mp4?v=20261222work1", duration: "3:50"','beyond-the-first-answer.mp4?v=20261224-'+rec['sha256'][:8]+'", duration: "3:21"')
change('local-captions.js',json.dumps(vtt.read_text(),ensure_ascii=False),json.dumps(side.read_text(),ensure_ascii=False))
change('gemini-notebook/upload-sets.json','New video generation/review pending; installed video unchanged.', 'Approved 2026-12-24. The 3:21 animation uses the original NotebookLM narration and the ending from Prompts/narration-beyond.mp4.') if (R/'gemini-notebook/upload-sets.json').read_text().count('New video generation/review pending; installed video unchanged.')==1 else change('gemini-notebook/upload-sets.json','no drafts. No face variants needed. New video generation/review pending; installed video unchanged.', 'no drafts. No face variants needed. Approved 2026-12-24. The 3:21 animation uses the original NotebookLM narration and the ending from Prompts/narration-beyond.mp4.')
change('gemini-notebook/beyond-the-first-answer/PREP-NOTES.txt','Generation and review of a new video are still pending.', 'The approved 3:21 animation uses the two closing sentences from Prompts/narration-beyond.mp4 after the question about rain.')
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
for f,target in [(movie,live),(side,vtt)]:
 shutil.copy2(f,target);assert sha(f)==sha(target)
print('Installed',sha(live))
