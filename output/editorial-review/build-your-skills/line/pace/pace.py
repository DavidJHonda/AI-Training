from pathlib import Path
import sys,shutil
O=Path(__file__).resolve().parent;D=O.parent/'opening'
sys.path.insert(0,str(D))
import finish_opening as prev,build,check
from finish_opening import R,ff,sha,np,sp,json,rows,stamp,slug,record
w=prev.w.parent/'pace';w.mkdir(parents=True,exist_ok=True)
src=prev.movie;movie=O/src.name;master=O/prev.master.name;vtt=O/prev.vtt.name
base=json.loads((D/'manifest.json').read_text())
assert sha(src)==base['sha256']=='8f4a2acd9ec2152e7e327af522f10dff3ae5add014bc33d58658607468d5770d'
assert sha(prev.vtt)==base['captions'] and sha(record)==base['pickup']['sha256']
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
# Source frame, number of silent frames removed and preceding phrase.
cuts=[(76,7,'remarkable things'),(238,6,'how we use it'),(334,4,'AI to do'),(402,12,'affected'),(449,4,'word for this'),(483,5,'Ethics'),(629,15,'other people'),(709,21,'real world'),(1062,16,'same way'),(1180,5,'their gambling'),(1316,7,'health condition')]
delta=sum(n for i,n,s in cuts);join=prev.join-delta
def move(t):return round(t-sum(min(n,max(0,t*30-i)) for i,n,s in cuts)/30,3)
def prepare():
 assert sha(prev.w/'clock.bin')=='cabc97283bf9251e4484c8c4e6b5721feb0386fdf7e8e5a7f27e1635110b39fe'
 assert sha(prev.w/'audio.raw')=='8b7c6c60a066536e68ead59792d0f126490d3299baad62f383a0b7ce03246f31'
 for f in ['draw','bar.png']:shutil.copy2(prev.w/f,w/f)
 a=np.fromfile(prev.w/'audio.raw',np.float32).reshape(-1,2)
 edits=[];blocks=[];p=0;gone=0
 for i,n,s in cuts:
  l=i*1600;r=(i+n)*1600
  q=a[l:r];mx=float(np.max(abs(q)));db=float(20*np.log10(np.mean(q*q)**.5))
  print(s,round(mx,4),round(db,1),flush=True)
  assert mx<.027 and db<-48
  left=a[p:l].copy();L=480
  # Equal-power blend at the low-level room tone, keeping the cut frame-exact.
  blend=np.linspace(0,np.pi/2,L)[:,None]
  left[-L:]=left[-L:]*np.cos(blend)+a[r-L:r]*np.sin(blend)
  blocks.append(left);p=r
  edits.append(dict(at=i-gone,source=i,removed=n,after=s,rmsDB=db,peak=mx));gone+=n
 blocks.append(a[p:]);np.vstack(blocks).tofile(w/'audio.raw')
 clock=np.fromfile(prev.w/'clock.bin',np.int32)
 c=np.zeros(join,np.int32)
 # Resample continuous motion to the new line starts. Never interpolate across a scene cut.
 anchors=[]
 for seq in base['pickup']['anchors']:
  dest=[(move(t),val) for t,val in seq]
  if seq[0][1]==400:
   dest[0]=(move(21.24),400);dest[-1]=(move(24.25),403.56)
  anchors.append(dest)
  start=round(dest[0][0]*30);end=min(join,round(dest[-1][0]*30)+1)
  c[start:end]=np.rint(30*np.interp(np.arange(start,end)/30,*zip(*dest))).astype('int32')
 assert np.all(c[2:]>0) and c[-1]<clock[prev.join]
 np.concatenate((c,clock[prev.join:])).tofile(w/'clock.bin')
 cues=list(rows(prev.vtt));lines=prev.vtt.read_text().strip().split('\n\n')[1:]
 revised=[(move(l),move(h),lines[k].split('\n',1)[1]) for k,(l,h,t) in enumerate(cues)]
 assert all(h>l and (not k or l>=revised[k-1][1]) for k,(l,h,t) in enumerate(revised))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+t for l,h,t in revised)+'\n')
 n=base['frames']-delta
 m=dict(id=47,source=sha(src),sourcePath=str(src.relative_to(R)),frames=n,seconds=n/30,joins=[[e['at'],0] for e in edits]+[[f-delta,h]for f,h in base['joins']],cues=len(cues),pickup=base['pickup'],anchors=anchors,edits=edits,removedFrames=delta,handoff=join)
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(n,m['seconds'],delta,join/30,flush=True)
def verify():
 check.check(47)
 m=json.loads((w/'report.json').read_text())
 assert np.array_equal(np.fromfile(w/'clock.bin',np.int32)[join:],np.fromfile(prev.w/'clock.bin',np.int32)[prev.join:])
 assert np.array_equal(np.fromfile(w/'audio.raw',np.float32)[join*3200:],np.fromfile(prev.w/'audio.raw',np.float32)[prev.join*3200:])
 assert [t for a,b,t in rows(vtt)]==[t for a,b,t in rows(prev.vtt)]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 m['questionPause']=base['questionPause']
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(47)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'render' in sys.argv:build.render(47)
 if 'verify' in sys.argv:verify()
