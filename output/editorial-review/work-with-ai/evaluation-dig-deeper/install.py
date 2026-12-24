from film import *
import difflib,re
def head(p):return sp.check_output(['git','show','HEAD:'+str(p)])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(movie)==json.loads((root/'manifest.json').read_text())[0]['sha256']
assert live.read_bytes()==(root/'published.mp4').read_bytes()
assert not sp.check_output(['git','diff','--cached','--name-only'])
assert all((R/p).read_bytes()==head(p) for p in [live.relative_to(R),live.with_suffix('.en.vtt').relative_to(R),'local-captions.js'])
out={}; staged={}
for name in ['index.html','course-assets/manifest.json','local-captions.js']:
 base=head(name).decode()
 work=(R/name).read_text()
 selected=base
 if name=='index.html':
  pairs=[('evaluation-matters.mp4?v=20261222cut2", duration: "3:35"', 'evaluation-matters.mp4?v=20261223-9b4aa3d0", duration: "3:28"')]
  pairs.append(('A balance illustrates why higher stakes call for closer checks.', 'A balance illustrates why higher stakes call for closer checks. A student spots a missing outing and missing prices, then checks that all three outings fit a $50 budget.'))
 elif name=='course-assets/manifest.json':
  i=base.index('      "sha256"',base.index('"new": "course-assets/evaluation-matters/evaluation-matters.mp4"'))
  a=base[i:base.index('\n    }',i)]
  b=a.replace(digest(live),digest(movie)).replace(str(live.stat().st_size),str(movie.stat().st_size)).replace('version": 2','version": 3').replace('2026-12-22','2026-12-23').replace('output/work-with-ai-animated/evaluation-matters/Evaluation-Matters-v2-720p.mp4',str(movie.relative_to(R)))
  pairs=[(a,b)]
 else:pairs=[(json.dumps(live.with_suffix('.en.vtt').read_text(),ensure_ascii=False),json.dumps(side.read_text(),ensure_ascii=False))]
 for a,b in pairs:
  assert work.count(a)==selected.count(a)==1
  work=work.replace(a,b);selected=selected.replace(a,b)
 out[name]=work;staged[name]=''.join(difflib.unified_diff(base.splitlines(True),selected.splitlines(True),'a/'+name,'b/'+name,n=2))
assert 'Thinking & Research' not in staged['index.html']
(root/'release.patch').write_text(''.join(staged.values()))
for name,body in out.items():(R/name).write_text(body)
for f in [movie,side]:shutil.copy2(f,live.parent/f.name)
