import hashlib, pathlib, re, subprocess, time, sys, concurrent.futures, json
from datetime import datetime, timezone
here=pathlib.Path(__file__).parent
base='https://besmarterthanthetool.com/'
commit='24ca50193a95ed07de5f5cb159373ae5d72983c8'
def local(path):
 return subprocess.check_output(['git','show',commit+':'+path])
def get(path):
 return subprocess.check_output(['curl','--fail','--silent','--show-error','--location','--proto','=https','--retry','2','--connect-timeout','10','--max-time','100',base+path])
def digest(b):
 return hashlib.sha256(b).hexdigest()
want=local('index.html')
assets=re.findall(rb'(course-assets/[a-z0-9-]+/[a-z0-9-]+\.mp4\?v=20261222skills1)',want)
assert len(assets)==len(set(assets))==9
for i in range(64):
 got=get('course')
 if got==want:
  print('Public course matches',commit,flush=True);break
 if i%5==0:
  try:
   data=json.loads(subprocess.check_output(['curl','-fsSL','--max-time','10','https://api.github.com/repos/DavidJHonda/AI-Training/commits/'+commit+'/status']))
   print('GitHub:',[(st['context'],st['description']) for st in data['statuses']],flush=True)
   if data.get('state') in ['failure','error']:sys.exit('Deployment failure')
  except (subprocess.CalledProcessError,ValueError,KeyError):pass
 fresh=get('course?release=24ca5019&check='+str(i))
 print('Attempt',i+1,'public/fresh references',sum(p in got for p in assets),sum(p in fresh for p in assets),flush=True)
 if all(p in got for p in assets) and all(line in got for line in want.splitlines() if b'20261222skills1' in line):break
 time.sleep(10)
else:sys.exit('Deployment not verified')
def check(a):
 path=a.decode()
 result={}
 for url in [path.replace('.mp4?', '.en.vtt?'),path]:
  name=url.split('?')[0]
  expected=digest(local(name))
  b=get(url)
  assert digest(b)==expected,(url,len(b),digest(b),expected)
  result[name]=dict(url=base+url,sha256=expected,bytes=len(b))
 print('PASS',path,'and captions',flush=True)
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex: rows=list(ex.map(check,assets))
result=dict(verified=datetime.now(timezone.utc).isoformat(),commit=commit,course=base+'course',page_sha256=digest(got),files={k:v for d in rows for k,v in d.items()})
(here/'published.json').write_text(json.dumps(result,indent=2)+'\n')
print('Public verification complete',len(result['files']))
