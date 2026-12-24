from pathlib import Path
import subprocess as sp, difflib, hashlib, shutil, json, re
A=Path(__file__).resolve().parent
R=A.parents[1]
X=R/'output/editorial-review/work-with-ai/opener-connection'
slug='work-with-ai-opener'
movie=X/f'{slug}.mp4'
dst=R/'course-assets'/slug/movie.name
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(movie)==json.loads((X/'manifest.json').read_text())[0]['sha256']
assert sha(dst)=='64009af39dc225d405dda9fedc46b305b148c59d9b48ac1f4306772b72f18b03'
assert sp.check_output(['git','diff','--cached','--name-only'])==b''
def update(p,t):
 if p=='index.html':
  m=next(l for l in t.splitlines() if 'openerworkwith: { src:' in l)
  line=m.replace('20261222skills1','20261223work1').replace('duration: "1:45"','duration: "1:27"')
  assert '20261223work1' in line and '1:27' in line
  visual='Two students use the same AI. “Help me study” gets general advice. “Quiz me on mitosis. Ask one question at a time” gets a quiz question. Two identical phones photograph the same sandwich. The rushed photo is blurry. Checking the light, framing the shot and holding steady produce a sharper photo. The two chats return, and “Ask one question at a time” is underlined.'
  line=re.sub('visuals: "[^"]+"','visuals: "'+visual+'"',line)
  return t.replace(m,line)
 if p=='local-captions.js':
  m=next(l for l in t.splitlines() if 'work-with-ai-opener.en.vtt"' in l)
  line=m.split(': ',1)[0]+': '+json.dumps(movie.with_suffix('.en.vtt').read_text(),ensure_ascii=False)+(',' if m.endswith(',') else '')
  return t.replace(m,line)
 k=t.index('"new": "'+str(dst.relative_to(R))+'"')
 a,b=t.rindex('    {',0,k),t.index('\n    }',k)+6
 obj=json.loads(t[a:b]);assert obj['sha256']==sha(dst)
 obj.update(sha256=sha(movie),bytes=movie.stat().st_size,approved_candidate_version=2,approved='2026-12-23',source_candidate=str(movie.relative_to(R)))
 return t[:a]+'\n'.join('    '+l for l in json.dumps(obj,indent=2,ensure_ascii=False).splitlines())+t[b:]
patch='';out={}
for p in ['index.html','course-assets/manifest.json','local-captions.js']:
 base=sp.check_output(['git','show','HEAD:'+p]).decode()
 work=Path(p).read_text()
 new=update(p,base)
 out[p]=update(p,work)
 assert base!=new and work!=out[p]
 patch+=''.join(difflib.unified_diff(base.splitlines(True),new.splitlines(True),'a/'+p,'b/'+p,n=2))
assert json.loads(out['course-assets/manifest.json'])
(A/'release.patch').write_text(patch)
for p,t in out.items():Path(p).write_text(t)
for ext in ['.mp4','.en.vtt']:shutil.copy2(movie.with_suffix(ext),dst.with_suffix(ext))
print(sha(dst),dst.stat().st_size)
