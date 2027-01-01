from pathlib import Path
import sys,shutil
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'voice'))
import mix
from mix import R,ff,build,check,sha,np,sp,json,rows,stamp,voice,B,record
O=mix.prev.O/'pause';w=mix.prev.w/'pause';w.mkdir(exist_ok=True,parents=True)
src=mix.movie;movie=O/src.name;master=O/mix.master.name;vtt=O/mix.vtt.name
base=json.loads((mix.O/'manifest.json').read_text())
assert sha(src)==base['sha256']=='4f1fb4d9eb61fb3fac4a00ae8ff3a0821af3a13927d2783e4ad143b337316a71'
assert sha(mix.vtt)==base['captions'] and sha(record)==base['pickup']['sha256']
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
def move(t):return round(t-min(2.026,max(0,t-24.16)),3)
def prepare():
 raw=mix.w/'audio.raw';clock=mix.prev.w/'clock.bin'
 assert sha(raw)=='747b130d45b25a0ab716aaa11ba56329e2e0172ca0a1ab904e7211024c9f4648'
 assert sha(clock)=='4f5206cb763ada5cc8348762b289260bbad16ae7f5f6b4751e1df98ce4640349'
 a=np.fromfile(raw,np.float32).reshape(-1,2);c=np.fromfile(clock,np.int32)
 i=round(24.16*48000);j=i+2026*48;frame=725
 # The cut sits inside the existing digitally silent hold.
 assert abs(a[i-240:j+240]).max()==0 and abs(a[-480:]).max()<.003
 c=np.r_[c[:frame],c[frame+61:]];c.tofile(w/'clock.bin')
 a=np.vstack((a[:i],a[j:]))[:len(c)*1600];a.tofile(w/'audio.raw')
 for f in ['bar.png','draw']:shutil.copy2(mix.prev.w/f,w/f)
 cues=[(move(l),move(r),c.split('\n',1)[1]) for (l,r,_),c in zip(rows(mix.vtt),mix.vtt.read_text().strip().split('\n\n')[1:])]
 assert all(l<r and (not k or cues[k-1][1]<=l) for k,(l,r,s) in enumerate(cues))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(r)+'\n'+s for l,r,s in cues)+'\n')
 n=len(c)+99
 m=dict(id=48,source=sha(src),sourcePath=str(src.relative_to(R)),voice=sha(voice),frames=n,seconds=n/30,joins=[[frame,0]],cues=len(cues),pickup={**base['pickup'],'range':[move(t) for t in base['pickup']['range']]},edit=[24.16,26.186])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def verify():
 check.check(48)
 m=json.loads((w/'report.json').read_text())
 assert [s for _,_,s in rows(vtt)]==[s for _,_,s in rows(mix.vtt)]
 a=build.audio(movie)
 v=np.amax(abs(a[23*48000:26*48000].reshape(-1,48,2)),axis=(1,2))
 left=np.where(v[:1000]>.008)[0][-1]+1;right=1000+np.where(v[1000:]>.008)[0][0]
 m['questionPause']=(int(right)-int(left))/1000
 print('pause',m['questionPause'],flush=True);assert abs(m['questionPause']-1)<.005
 m['guardFrames']=sorted(set(m['guardFrames']+[740,739,3724]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(48)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':prepare();build.render(48);verify()
