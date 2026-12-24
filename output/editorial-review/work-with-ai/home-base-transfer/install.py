from film import *
import difflib,re
def head(p):return sp.check_output(['git','show','HEAD:'+str(p)])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(movie)==json.loads((root/'manifest.json').read_text())[0]['sha256']
assert live.read_bytes()==(W/'home-base/published.mp4').read_bytes()
assert not sp.check_output(['git','diff','--cached','--name-only'])
assert all((R/p).read_bytes()==head(p) for p in [live.relative_to(R),live.with_suffix('.en.vtt').relative_to(R),'local-captions.js'])
out={}; staged={}
for name in ['index.html','course-assets/manifest.json','local-captions.js']:
 base=head(name).decode()
 work=(R/name).read_text()
 selected=base
 if name=='index.html':
  before=(root/'page-before.html').read_text().splitlines(True)
  now=work.splitlines(True)
  for op,i,j,k,l in difflib.SequenceMatcher(a=before,b=now,autojunk=False).get_opcodes():
   if op=='equal':continue
   assert 2033<=i<10140,i
   start=i if j>i else i-1
   find=''.join(before[start:j]);replace=''.join(now[k-(i-start):l])
   assert selected.count(find)==1,(op,i)
   selected=selected.replace(find,replace)
  pairs=[('your-home-base.mp4?v=20261222work1", duration: "3:10"', 'your-home-base.mp4?v=20261223-d5d9562c", duration: "2:45"'),('Two apps then answer the same travel question. The train fares disagree at first. Even when they agree, the fare still needs checking.', 'ChatGPT is the course home base. Two apps quote $42 for a Saturday train. The railway lists $42 for Friday and $52 for Saturday. The skills transfer from one app to another.')]
 elif name=='course-assets/manifest.json':
  for jpg in (root/'graphics/course-assets/your-home-base').glob('*.jpg'):
   file=jpg.relative_to(root/'graphics')
   old=head(file);assert jpg.read_bytes()==file.read_bytes()
   a=f'"new": "{file}",\n      "sha256": "{hashlib.sha256(old).hexdigest()}",\n      "bytes": {len(old)}'
   b=f'"new": "{file}",\n      "sha256": "{digest(jpg)}",\n      "bytes": {jpg.stat().st_size}'
   assert selected.count(a)==work.count(b)==2
   selected=selected.replace(a,b)
  i=base.index('      "sha256"',base.index('"new": "course-assets/your-home-base/your-home-base.mp4"'))
  a=base[i:base.index('\n    }',i)]
  b=a.replace(digest(live),digest(movie)).replace(str(live.stat().st_size),str(movie.stat().st_size)).replace('version": 1','version": 2').replace('2026-12-22','2026-12-23').replace('output/work-with-ai-animated/your-home-base/Your-Home-Base-v1-720p.mp4',str(movie.relative_to(R)))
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
