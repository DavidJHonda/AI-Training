from pathlib import Path
import json,hashlib,subprocess as sp,sys,re,os
import numpy as np, soundfile as sf,imageio_ffmpeg as ff
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'scripts/video'))
import course_outro
F=ff.get_ffmpeg_exe()
S=48000
names=['Understand AI','Probability & Prediction','How AI Learns','Tokens','Embeddings','Transformer','Layers','Vector Space','How AI Answers','Why Answers Vary']
slugs=["understand-ai-opener","probability-and-prediction","how-ai-learns","tokens","embeddings","transformer","layers","vector-space","how-ai-answers","why-answers-vary"]
def audit_dir(i):return root/'video-audit'/(slugs[i]+'-animated-2026-12-21')
def project(i):
 slug=slugs[i];d=Path(slug)
 return slug,d,d/'source.mp4',d/(names[i].replace('&','and').replace(' ','-')+'-v1')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def grab(file,*args):return sp.check_output([F,'-loglevel','error','-i',str(file),*args,'-'])
def audio(file):return np.frombuffer(grab(file,'-vn','-ac','1','-ar','48000','-f','f32le'),np.float32)
def secs(s):return sum(float(n)*60**i for i,n in enumerate(s.split(':')[::-1]))
def cues(p):
 for b in p.read_text().strip().split('\n\n')[1:]:
  timing,*lines=b.splitlines()
  a,z=map(secs,timing.split(' --> '))
  yield a,z,' '.join(lines)
if __name__=='__main__':
 import shutil
 for i in range(10):
  slug,d,src,stem=project(i);d.mkdir(exist_ok=True)
  orig=root/'course-assets'/slug/(slug+'.mp4')
  if not src.exists():shutil.copyfile(orig,src)
  if not (d/'source.vtt').exists():shutil.copyfile(orig.with_suffix('.en.vtt'),d/'source.vtt')
  if not (d/'bar.png').exists():sp.run(['node',root/'scripts/video/render_title_bar.cjs',names[i],d/'bar.png'],check=True)
  x=audio(src);sf.write(d/'source.wav',x,S,subtype='PCM_24')
  (d/'source.json').write_text(json.dumps(dict(file=str(orig.relative_to(root)),sha256=digest(src),vtt=digest(d/'source.vtt'),seconds=len(x)/S,revision='a5e127ef'),indent=2))
  y=x[:len(x)//960*960].reshape(-1,960)
  silent=np.max(abs(y),axis=1)<.004
  gaps=np.where(np.diff(np.r_[0,silent,0]))[0].reshape(-1,2)/50
  print(i,slug,round(len(x)/S,2),list(cues(d/'source.vtt'))[-1],[(round(float(a),2),round(float(b),2)) for a,b in gaps if b-a>1.25],flush=True)
