from film import *
import difflib,re
def head(p):return sp.check_output(['git','show','HEAD:'+str(p)])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sub(s,a,b):
 assert s.count(a)==1,a[:88]
 return s.replace(a,b)
rec=json.loads((root/'manifest.json').read_text())[0]
assert digest(movie)==rec['sha256'] and rec['captions']==side.read_text().count('-->')==46
assert not sp.check_output(['git','diff','--cached','--name-only'])
assert all((R/p).read_bytes()==head(p) for p in [live.relative_to(R),live.with_suffix('.en.vtt').relative_to(R),'local-captions.js','vercel.json'])
new='thinking-and-research'; old='when-you-need-more'
dest=R/'course-assets'/new/movie.name
oldv=str(live.relative_to(R));newv=str(dest.relative_to(R))
paths={oldv:newv,oldv[:-4]+'.en.vtt':newv[:-4]+'.en.vtt','lessons/'+old+'.md':'lessons/'+new+'.md'}
assert not dest.exists() and not (root/'published.mp4').exists()
index=(R/'index.html').read_text()
index=sub(index,oldv+'?v=20261222work1", duration: "2:51"',newv+'?v=20261224-'+rec['sha256'][:8]+'", duration: "2:22"')
index=sub(index,'Three controls represent the model, thinking time and research. A weekly video editing schedule shows how constraints fit together. A research example draws on several sources to compare colleges.', 'Meeting notes turn into a checklist. A weekly calendar shows when both video editors are available. Two routes from Dallas lead to a comparison of physics programs at Texas A&M and UT Austin. A student opens a source to check undergraduate research opportunities.')
base=head('index.html').decode()
selected=base
for line in index.splitlines(True):
 if line.startswith('  choosemodel: {'):
  marker=line.split(': ',2)[0]+': { '+line.split(': ',2)[1].split('{ ')[1]+': '
  prior=next(x for x in base.splitlines(True) if x.startswith(marker) and (".mp4" in line)==(".mp4" in x))
  selected=sub(selected,prior,line)
 if 'Next: Thinking & Research' in line:selected=sub(selected,line.replace('Thinking & Research','When You Need More'),line)
selected=''.join(x for x in selected.splitlines(True) if not x.startswith('  "when-you-need-more-choose-tool":'))
a='function ChoosingModelSection(';b='function AITipsSection('
selected=selected[:selected.index(a)]+index[index.index(a):index.index(b)]+selected[selected.index(b):]
assert 'Beyond the First Answer' in selected and 'What’s your next question?' not in ''.join(x for x in selected.splitlines() if x.startswith('  aitips:'))
mfile='course-assets/manifest.json'
def manifest(s):
 d=json.loads(s)
 row=next(x for x in d['video_assets'] if x['new']==oldv)
 assert row['sha256']==digest(live)
 row['previous_paths'].append(oldv)
 row.update(new=newv,sha256=digest(movie),bytes=movie.stat().st_size,approved_candidate_version=2,approved='2026-12-24',source_candidate=str(movie.relative_to(R)),duration_seconds=rec['seconds'])
 for x in d['assets']+d['generated_assets']:
  if x['new'].endswith('/when-you-need-more-close.jpg'):
   f=R/x['new'];x.update(sha256=digest(f),bytes=f.stat().st_size)
 for k in ['your-choices','know-the-app',old]:d['slug_aliases'][k]=new
 return json.dumps(d,indent=2,ensure_ascii=False)+'\n'
def patch(name,content):
 return ''.join(difflib.unified_diff(head(name).decode().splitlines(True),content.splitlines(True),'a/'+name,'b/'+name,n=2))
diff=patch('index.html',selected)+patch(mfile,manifest(head(mfile)))
assert len(diff)<26000,len(diff)
(root/'release.patch').write_text(diff)
v=(R/'vercel.json').read_text()
for src,target in paths.items():
 v=v.replace('"destination": "/'+src+'"','"destination": "/'+target+'"')
 entry='    {\n      "source": "/'+src+'",\n      "destination": "/'+target+'",\n      "permanent": true\n    },\n'
 mark='    {\n      "source": "/course-assets/your-choices/your-choices.mp4"'
 v=sub(v,mark,entry+mark)
assert len(json.loads(v)['redirects'])==len(json.loads(head('vercel.json'))['redirects'])+3
ledger=R/'scripts/video/lesson-filename-migration-2026-12-24.json'
assert not ledger.exists()
for f in ('PREP-NOTES.md','PROMPT.txt'):paths[f'gemini-notebook/{old}/{f}']=f'gemini-notebook/{new}/{f}'
ledger.write_text(json.dumps(dict(date='2026-12-24',lessons=[dict(id='choosemodel',title='Thinking & Research',slug=new)],files=paths,policy='Thinking & Research replaces When You Need More. Keep the lesson ID and the original illustration paths. The replacement has new recordings and animation. The earlier production and its donor audio retain their provenance.'),indent=2)+'\n')
(R/'index.html').write_text(index)
(R/mfile).write_text(manifest((R/mfile).read_text()))
(R/'vercel.json').write_text(v)
dest.parent.mkdir(exist_ok=True)
for src,out,prev in [(movie,dest,live),(side,dest.with_suffix('.en.vtt'),live.with_suffix('.en.vtt'))]:
 shutil.copy2(src,out);assert digest(src)==digest(out)
 prev.rename(root/prev.name.replace(old,'published'))
print('Installed',newv,digest(dest))
