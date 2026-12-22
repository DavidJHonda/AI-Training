from pathlib import Path
import json,hashlib,subprocess as sp,sys
import numpy as np, soundfile as sf,imageio_ffmpeg as ff
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'scripts/video'))
import course_outro
F=ff.get_ffmpeg_exe()
S=48000
names=['Why Learn AI?', 'AI is Different','Does AI Think?','Does School Matter?', 'Learn with AI']
versions=[11,17,15,14,15]
slugs=["why-learn-ai","ai-is-different","does-ai-think","does-school-matter","learn-with-ai"]
editions=[1,3,2,2,1]
def audit_dir(i):
 extra='' if editions[i]==1 else f'-v{editions[i]}'
 return root/'video-audit'/f'{slugs[i]}-animated{extra}-2026-12-21'
def project(i):
 slug=slugs[i]; d=Path(slug)
 if editions[i]>1:d=d/f"v{editions[i]}"
 return slug,d,root/f'Prompts/{slug}-v{versions[i]}.mp4',d/('-'.join(names[i].replace('?','').split())+f'-v{editions[i]}')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def grab(file,*args):return sp.check_output([F,'-loglevel','error','-i',str(file),*args,'-'])
def audio(file):
 return np.frombuffer(grab(file,'-vn','-ac','1','-ar','48000','-f','f32le'),np.float32)
if __name__=='__main__':
 for i in range(5):
  slug,d,src,stem=project(i);d.mkdir(exist_ok=True)
  orig=root/f'course-assets/{slug}/{slug}.mp4'
  assert digest(src)==digest(orig)
  if not (d/'bar.png').exists():sp.run(['node',str(root/'scripts/video/render_title_bar.cjs'),names[i],d/'bar.png'],check=True)
  x=audio(src)
  sf.write(d/'source.wav',x,S,subtype='PCM_24')
  (d/'source.vtt').write_bytes(orig.with_suffix('.en.vtt').read_bytes())
  (d/'source.json').write_text(json.dumps(dict(file=str(src.relative_to(root)),sha256=digest(src),seconds=len(x)/S),indent=2))
  y=10*np.log10(1e-12+np.mean(x[:len(x)//480*480].reshape(-1,480)**2,1))
  a=np.where(np.diff((y<-47).astype(int)))[0]+1
  if y[0]<-47:a=np.r_[0,a]
  gaps=[(i/100,j/100) for i,j in zip(a[::2],a[1::2]) if j-i>=13]
  (d/'silences.json').write_text(json.dumps(gaps))
  print(slug,round(len(x)/S,2),round(np.abs(x).max(),3),round(np.percentile(y,90),2),a[-1]/100)
