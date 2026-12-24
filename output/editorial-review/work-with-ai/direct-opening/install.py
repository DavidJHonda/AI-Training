from film import *
import difflib
def head(name):return sp.check_output(['git','show','HEAD:'+name])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((root/'manifest.json').read_text())[0]
assert digest(movie)==m['sha256'] and live.read_bytes()==(prior/'published.mp4').read_bytes()
assert all((R/p).read_bytes()==head(p) for p in [str(live.relative_to(R)),str(live.with_suffix('.en.vtt').relative_to(R)),'local-captions.js'])
changes={}
def change(name,a,b):
 changeList=changes.setdefault(name,[])
 changeList.append((a,b))
change('index.html','where-ai-works-best.mp4?v=20261222work1", duration: "2:54"','where-ai-works-best.mp4?v=20261223-83c66d79", duration: "2:18"')
change('index.html','A working button passes a code test. A rough lesson draft needs an editor to judge whether it flows. Messy notes become a study guide, and a magnifying glass picks out key points.', 'Course code earns an A+ when the button works. A lesson draft earns a C− and the editor moves the conclusion to the end. Notes become a study guide, three essay openings appear, and a magnifying glass finds a scholarship deadline. With $30 to spend, the student chooses the $25 bus over the $42 train.')
mfile='course-assets/manifest.json'
text=head(mfile).decode()
i=text.index('      "sha256"',text.index('"new": "course-assets/where-ai-works-best/where-ai-works-best.mp4"'))
before=text[i:text.index('\n    }',i)]
assert digest(live) in before
after=before.replace(digest(live),digest(movie)).replace(str(live.stat().st_size),str(movie.stat().st_size)).replace('version": 1','version": 2').replace('2026-12-22','2026-12-23').replace('output/work-with-ai-animated/where-ai-works-best/Where-AI-Works-Best-v1-720p.mp4',str(movie.relative_to(R)))
change(mfile,before,after)
change('local-captions.js',json.dumps(live.with_suffix('.en.vtt').read_text(),ensure_ascii=False),json.dumps(side.read_text(),ensure_ascii=False))
patch=''
outputs={}
for name,lst in changes.items():
 def update(s):
  for x,y in lst:
   assert s.count(x)==1,(name,x[:54])
   s=s.replace(x,y)
  return s
 src=head(name).decode()
 outputs[R/name]=update((R/name).read_text())
 patch+=''.join(difflib.unified_diff(src.splitlines(True),update(src).splitlines(True),'a/'+name,'b/'+name,n=2))
(root/'release.patch').write_text(patch)
for file,body in outputs.items():file.write_text(body)
for file in [movie,side]:shutil.copyfile(file,live.parent/file.name)
