"""Compare packet data, timeline, footer, original shot boundaries and outro."""
from render import *
sys.path.insert(0,str(E/'start-smarter/footer'))
import verify
def pkt(path):
 with av.open(str(path)) as c:
  return [(p.pts,p.dts,hashlib.sha256(bytes(p)).digest()) for p in c.demux(video=0) if p.size]
def check(i):
 v=live(i)
 verify.U=section(i)/'footer'
 info=verify.check(i,OUT,v)
 for f in (v,prior(i)):
  a,b=bounds(i,f)
  old,new=pkt(f),pkt(OUT/f.name)
  assert old[:a]==new[:a] and old[b:]==new[b:] and len(old)==len(new)
  assert sorted(p[0] for p in old)==sorted(p[0] for p in new)
  assert [p[1] for p in old]==[p[1] for p in new]
  info['masterPatch' if f!=v else 'webPatch']=[a,b]
 # Check the same motion and color on both sides of the changed scene.
 a,b=info['webPatch']
 def region(file):
  with av.open(str(file)) as c:
   s=c.streams.video[0];s.thread_count=3
   c.seek(int(a/30/s.time_base),stream=s)
   for frame in c.decode(s):
    j=round(frame.time*30)
    if j>=b:break
    if j>=a:
     p=frame.planes[0]
     yield j,np.ndarray((frame.height,frame.width),np.uint8,buffer=p,strides=(p.line_size,1))[::5,::5].astype(np.int16)
 diffs={}
 for (n,f1),(j,f2) in zip(region(v),region(OUT/v.name)):
  assert j==n
  diffs[n]=np.abs(f1-f2).mean()
 lo,hi=spans[i]
 outside=[(round(float(d),2),f) for f,d in diffs.items() if not lo<=f/30<=hi]
 assert len(diffs)==b-a
 print('difference outside edited scene',i,sorted(outside,reverse=True)[:4], 'inside',round(float(max(diffs.values())),2),flush=True)
 assert max(outside)[0]<7
 info['maxOutsideSceneMeanLumaDelta']=max(outside)[0]
 (W/f'check{i}.json').write_text(json.dumps(info,indent=2))
if __name__=='__main__':
 for x in sys.argv[1:]:check(int(x))
