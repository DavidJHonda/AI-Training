from pathlib import Path
import sys,shutil
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent/'studio'))
import create as old
from create import R,make,build,check,rows,stamp,sha,json,voice,script,np
src=old.movie;w=old.w.parent/'carts';w.mkdir(exist_ok=True)
movie=O/src.name;master=O/old.master.name;vtt=O/old.vtt.name
prev=json.loads((old.O/'manifest.json').read_text())
assert prev['sha256']==sha(src)=='b28ada8215045ec2e7326593dd3ca4b7e480bd099e54ffd6decc8d4f8a2c45a1'
assert prev['captions']==sha(old.vtt) and prev['voice']==sha(voice) and prev['script']==sha(script)
assert prev['scene']==sha(old.O/'story.h')
for mod in [build,check]:
 mod.work=lambda i:w;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt;mod.src=lambda i:src
def at(t):return round(t+.5*(t>60),4)
times=sorted([at(t) for t in old.times]+[58.91,60.45,61.72])
def setup():
 shutil.copyfile(old.O/'story.h',O/'story.h')
 for name in ('bar.png','story.h'):shutil.copyfile(old.w/name,w/name)
 make.w=w;make.compile_scene()
 # Rebuild using the complete Studio take and the previous gym mix.
 old.w=w
 edits=old.mix()
 a=np.fromfile(w/'audio.raw',np.float32).reshape(-1,2)
 i=60*48000;j=24000;f=960
 # Extend the 0.50 second natural gap by 15 frames using quiet room tone,
 # with 20 ms equal-power fades between the original and reflected room tone.
 bed=a[round(59.91*48000):round(60.28*48000)].copy()
 assert abs(bed).max()<.003
 u=np.linspace(0,np.pi/2,f,endpoint=False)[:,None]
 def blend(l,r):return l*np.cos(u)+r*np.sin(u)
 b=np.concatenate([bed[:-f],blend(bed[-f:],bed[::-1][:f]),bed[::-1][f:]]).astype('float32')
 a1=np.concatenate([a[:i-f],blend(a[i-f:i],b[:f]),b[f:f+j],blend(b[f+j:f+j+f],a[i:i+f]),a[i+f:]]).astype('float32')
 assert len(a1)==len(a)+j
 a1.tofile(w/'audio.raw')
 clk=np.arange(old.n,dtype=np.int32)
 np.insert(clk,1800,[1800]*15).tofile(w/'clock.bin')
 cues=list(rows(old.vtt));raw=old.vtt.read_text().strip().split('\n\n')[1:]
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(at(l))+' --> '+stamp(at(h))+'\n'+'\n'.join(c.splitlines()[1:]) for (l,h,_),c in zip(cues,raw))+'\n')
 assert [(round(a,4),round(b,4),s) for a,b,s in rows(vtt)]==[(at(l),at(h),s) for l,h,s in cues]
 m={k:prev[k] for k in ('id','script','voice','voicePath','scene','cues')}
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),frames=prev['frames']+15,seconds=prev['seconds']+.5,joins=[[1800,15]]+[[a+15,b] for a,b in prev['joins']],edits=[[0,0,60,'Studio'],[60,59.91,60.28,'Extended room tone, 0.50s'],[60.5,60,86.99,'Studio']]+[[at(t),*r] for t,*r in edits[1:]],bounces=list(map(at,old.bounce)))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 setup()
 build.render(50)
 old.O=O;old.cuts=list(map(at,old.cuts));old.bounce=list(map(at,old.bounce))
 old.verify()
