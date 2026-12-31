"""Audio-only revision of the illustrated Loudest Voices review. Run from project root."""
from pathlib import Path
import sys
O=Path(__file__).resolve().parent
D=O.parent
sys.path.insert(0,str(D.parent))
from build import R,ff,sha,rows,stamp,audio,np,sp,json
import check
w=R/'tmp/nav-voyage/36/studio/full'
w.mkdir(exist_ok=True,parents=True)
base=D/'loudest-voices.mp4'
source=R/'Prompts/Loudest Voices Narration-2.wav'
movie=O/base.name
masterfile=O/'loudest-voices-master-1080p.mp4'
webvtt=movie.with_suffix('.en.vtt')
m=json.loads((D/'manifest.json').read_text())
assert sha(source)=='7100ba8256ec2b0668150912fde2d691cd84c95a008b3d522890e2c0c72d34b3'
assert sha(base)==m['sha256']=='19e0a4c751c9bc14c3ed2a9521b4cbdb22479a88cbd36d4f1ca9aa2b4c0dd573'
assert sha(D/masterfile.name)==m['master'] and sha(D/webvtt.name)==m['captions']
raw=w.parents[1]/'audio.raw'
assert sha(raw)=='6063e8d0c04f7a877551b1aa488ccc219d410ffa553cb8d679a05632476d96ae'
def ix(t):return round(t*48000)
def cmd(*args):return sp.check_output([ff,'-v','error','-y',*args])
def build():
 a=np.fromfile(raw,np.float32).reshape(-1,2)
 d=cmd('-i',source,'-ac','1','-ar','48000','-f','f32le','-')
 z=np.frombuffer(d,np.float32)
 y=a.copy()
 assert len(y)==(m['frames']-99)*1600
 blocks=[(20.63,22.53),(40.89,44.015),(65.57,70.56),(81.11,88.17),(90.53,109.06)]
 for l,h in blocks:y[ix(l):ix(h)]=0
 # Preserve every syllable of the original transition, using space in the shorter poster read.
 shift=.44
 y[ix(98.26+shift):ix(105.29+shift)]=a[ix(98.26):ix(105.29)]
 cues=(D/webvtt.name).read_text().strip().split('\n\n')
 def timing(i,st,en):
  text=cues[i].split('\n',1)[1]
  cues[i]=stamp(st)+' --> '+stamp(en)+'\n'+text
  return ' '.join(text.split())
 edits=[]
 def add(key,i,l,h,t,level,s,e,fade=.015):
  v=z[ix(l):ix(h)].copy()
  p=np.mean(v[:len(v)//480*480].reshape(-1,480)**2,axis=1)
  gain=float(level/np.sqrt(np.mean(p[p>.0001])))
  v*=gain
  assert np.max(abs(v))<.98
  v[:ix(fade)]*=np.linspace(0,1,ix(fade));v[-960:]*=np.linspace(1,0,960)
  st=ix(t);en=st+len(v)
  assert abs(y[st:en]).max()==0,(key,abs(y[st:en]).max())
  y[st:en]=v[:,None]
  text=timing(i,s,e)
  edits.append(dict(name=key,donor=str(source.relative_to(R)),start=l,end=h,output=t,duration=round(h-l,5),gain=gain,cue=i,text=text))
  print(key,t,round(gain,3),text,flush=True)
 add('right',7,0,1.74,20.785,.119,20.765,22.465,.002)
 add('wrong',13,2.16,5.26,40.91,.114,40.99,44.01)
 add('second',20,5.35,9.74,65.94,.10736949,66.04,70.09,.020)
 add('hope',24,10.43,14.95,81.27,.108,81.32,85.85)
 add('ask',25,15.27,17.17,86.115,.105,86.21,87.87)
 # Keep the original breath between "risks" and "And neither" continuous.
 add('both',26,17.5,22.015,90.54,.105,90.63,94.88)
 add('decade',27,22.015,25.64,95.055,.101,95.10,98.64)
 timing(28,98.397+shift,103.477+shift);timing(29,103.737+shift,105.29+shift)
 add('poster',30,26.37,29.087,105.98,.107,105.96,108.73)
 webvtt.write_text('\n\n'.join(cues)+'\n')
 times=list(rows(webvtt))
 assert [c[2] for c in times]==[c[2] for c in rows(D/webvtt.name)]
 assert all(0<=l<h<=t for (l,h,_),(t,_,_) in zip(times,times[1:]))
 y.tofile(w/'audio.raw')
 m.update(source=sha(base),sourcePath=str(base.relative_to(R)),donorSha256=sha(source),pcmSource=sha(raw),edits=edits,retainedShift=dict(start=98.26,end=105.29,offset=shift))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 cmd('-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-af','apad=pad_len=158400','-c:a','aac','-b:a','224k',w/'audio.m4a')
 for target in [movie,masterfile]:
  cmd('-i',D/target.name,'-i',w/'audio.m4a','-i',webvtt,'-map','0:v','-map','1:a','-map','2:s','-c','copy','-c:s','mov_text','-disposition:s:0','0','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-movflags','+faststart',target)
def audit():
 check.work=lambda i:w
 check.src=lambda i:base
 check.out=lambda i:movie
 check.master=lambda i:masterfile
 check.vtt=lambda i:webvtt
 check.check(36)
 data=json.loads((w/'report.json').read_text())
 def packets(p,stream):return cmd('-i',p,'-map','0:'+stream,'-c','copy','-f','hash','-').decode().strip()
 assert packets(movie,'a')==packets(masterfile,'a')
 for p in [movie,masterfile]:assert packets(p,'v')==packets(D/p.name,'v')
 a=audio(movie)
 assert abs(a[(data['frames']-99)*1600:]).max()<.0001 and abs(a).max()<1
 print('peak',abs(a).max(),data['audioCorrelation'],data['sha256'],flush=True)
 data.update(audioPackets=packets(movie,'a'),guardFrames=m['guardFrames'],flags=m['flags'],priorSeconds=m['seconds'])
 (O/'manifest.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':
 build()
 audit()
