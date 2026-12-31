"""Narrow revision of the approved 5dde1878 Avoid Traps opener."""
import sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import build,check
from build import *
i=27
w=W/'two-questions'
w.mkdir(parents=True,exist_ok=True)
prev=work(i)
movie=out(i)
assert sha(movie)=='5dde1878b569eb2e3739078ad4168b4da54408d122c99ecfbb47c1b5c0fe5b62'
assert sha(prev/'clock.bin')=='89c8815b236381fbeac58de4f781f17bc29acf3a0f71c0e6e10ba6b52e7374e7'
assert sha(prev/'audio.raw')=='38cf94c53d1774f91b0405340057be89b75a50e3a41eddb1ddef91aedcfcb934'
dest=D/movie.name
web=dest.with_suffix('.en.vtt')
full=D/master(i).name
def recut():
 a=np.fromfile(prev/'audio.raw',np.float32).reshape(-1,2)
 clock=np.fromfile(prev/'clock.bin',np.int32)
 # Preserve the natural /u/ to /s/ transition from "two specific terms".
 # The /p/ of "specific" and everything following it stay with the opener.
 sample=D/'two-specific.f32'
 assert sha(sample)=='cd29c6aa055d51ffd63740cd097304ce87f298c740ec99ad1e455cc1b205eba9'
 s=np.fromfile(sample,np.float32).reshape(-1,2)*.82
 s[:480]*=np.linspace(0,1,480)[:,None]
 s[-560:]*=np.linspace(1,0,560)[:,None]
 x,y=round(54.040*48000),round(54.555*48000)
 a[x:x+1200]*=np.linspace(1,0,1200)[:,None]
 a[x+1200:y-len(s)]=0
 a[y-len(s):y]=s
 a[y:y+240]*=np.linspace(0,1,240)[:,None]
 # Move 78 ms of the old inter-word gap into the pause after questions.
 p,k,b=round(54.10*48000),round(.078*48000),round(55.535*48000)
 a[p:b-k]=a[p+k:b].copy()
 a[b-k:b]=0
 # Remove the retired question in the quiet gaps, keeping the closing intact.
 left,right=1864,2026
 x,y=left*1600,right*1600
 assert np.max(abs(a[x-240:x+240]))<.003 and np.max(abs(a[y-240:y+240]))<.003
 a[x-240:x]*=np.linspace(1,0,240)[:,None]
 a[y:y+240]*=np.linspace(0,1,240)[:,None]
 a=np.vstack([a[:x],a[y:]])
 clock=np.r_[clock[:left],clock[right:]]
 assert len(a)==len(clock)*1600
 a.astype(np.float32).tofile(w/'audio.raw')
 clock.tofile(w/'clock.bin')
 old=list(rows(movie.with_suffix('.en.vtt')))
 assert old[-4][2].startswith('If AI can') and old[-3][2].startswith('what should')
 cues=[(s,b,t.replace('three specific questions','two specific questions')) for s,b,t in old[:-4]]
 cues+=[(s-5.4,b-5.4,t) for s,b,t in old[-2:]]
 assert cues[-3][1]<cues[-2][0] and 'two specific' in cues[-5][2]
 web.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(s)+' --> '+stamp(b)+'\n'+caption_lines(t) for s,b,t in cues)+'\n')
 data=dict(id=i,title=titles[i],slug=names[i],source=sha(movie),sourcePath=str(movie.relative_to(R)),frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(cues),cuts=[[left/30,right/30]],word=dict(donor='course-assets/work-changes/work-changes.mp4',sha256='b83ab0b00050cd6c1c51642892f34e6a146f997c262569f15a8a301d135ef21b',source=[138.570,138.946],output=[54.101,54.477],gain=.82,shift=-.078),joins=[[round(t*30),0] for t in [4.53,11.3,22.67,44.57,51.77,53,54.101,54.477,55.73,59.41,left/30,62.31,65.42]])
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 # Keep the earlier three-question version reproducible in its own folder.
 (w/'v27.h').write_text((D/'v27.h').read_text())
build.work=check.work=lambda i:w
build.out=check.out=lambda i:dest
build.master=check.master=lambda i:full
build.vtt=check.vtt=lambda i:web
check.src=lambda i:movie
build.edit=lambda i:recut()
if __name__=='__main__':
 render(i)
 check.allchecks(i)
 report=json.loads((w/'report.json').read_text())
 guard=json.loads((w/'guard/transition-guard.json').read_text())
 assert guard['decoded_frames']==report['frames']
 report['boundaryWarnings']=[x['frame'] for x in guard['boundaries'] if not x['pass']]
 (D/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
