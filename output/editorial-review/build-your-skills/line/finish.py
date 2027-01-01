from cut import *
import cut,check
record=R/'Prompts/wheres-the-line-narration.wav'
assert sha(record)=='aca97a5e54faa66a75e2847fedc40dc41c20cd29a2b70ec98678c6c02ab01ab9'
movie=O/src.name;master=O/(slug+'-master-1080p.mp4');vtt=O/(slug+'.en.vtt')
build.titles[47]='Where’s the Line?'
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
build.edit=build.prepare=lambda i:None
filters='aformat=channel_layouts=stereo,highpass=f=65,volume=5.4dB,alimiter=limit=0.83:attack=5:release=70:level=0:latency=1'
def assemble():
 n,sub=cut.prepare()
 m=json.loads((w/'edit.json').read_text())
 a=np.fromfile(w/'audio.raw',np.float32).reshape(-1,2)
 c=np.fromfile(w/'clock.bin',np.int32)
 take=np.frombuffer(sp.check_output([ff,'-v','error','-i',record,'-af',filters,'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 assert len(take)==round(63.57*48000)
 t1=[0,3.04];t2=[6.18,10.17,14.46,16.54,19.04,22.03,24.55,28.55,31.48,33.34,37.18,40,42.54,45.06,47.46,48.88,51.58,55.27,57.88,59.81]
 parts={1:(0,5.62,.24,176,t1,intro),6:(5.8,63.57,0,1756,t2,game)}
 out=[];cl=[];caps=[];at=0;joins=[]
 for z,d in enumerate(m['edits']):
  i=d['frame'];j=i+d['frames']
  if z in parts:
   l,r,pre,frames,times,script=parts[z]
   x=np.zeros((frames*1600,2),np.float32);y=take[round(l*48000):round(r*48000)].copy()
   y[:60]*=np.linspace(0,1,60)[:,None];y[-260:]*=np.linspace(1,0,260)[:,None]
   p=round(pre*48000);x[p:p+len(y)]=y
   anchors=[(0,d['source'])]+[(t-l+pre,s) for t,(s,_) in zip(times,script)]+[(frames/30,d['end']-.04)]
   c1=np.rint(np.interp(np.arange(frames)/30,*zip(*anchors))*30).astype('int32')
   assert len(times)==len(script)
   for t,tb,(_,txt) in zip(times,times[1:]+[r],script):
    caps.append((at/30+t-l+pre,at/30+tb-l+pre-.09,txt))
   d.update(takeRange=[l,r],pre=pre,anchors=anchors)
  else:
   frames=j-i;x=a[i*1600:j*1600];c1=c[i:j]
   for l,r,txt in rows(sub):
    if i<=round((l+r)*15)<j:caps.append((max(at/30,l+(at-i)/30),min((at+frames)/30,r+(at-i)/30),txt))
  if at:joins.append([at,0])
  d.update(frame=at,start=at/30,frames=frames)
  out.append(x);cl.append(c1);at+=frames
 def wrap(s):
  a=s.split()
  if len(s)<=42:return s
  opts=[(' '.join(a[:i]),' '.join(a[i:])) for i in range(1,len(a))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=42),key=lambda p:abs(len(p[0])-len(p[1]))+(12 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an') else 0)))
 assert len(caps)==57 and all(0<=l<r and (not k or caps[k-1][1]<=l+.0001) for k,(l,r,s) in enumerate(caps))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(r)+'\n'+wrap(s) for l,r,s in caps)+'\n')
 np.vstack(out).tofile(w/'audio.raw');np.concatenate(cl).tofile(w/'clock.bin')
 m.update(joins=joins,frames=at+99,seconds=(at+99)/30,pending=[],sourcePath=str(src.relative_to(R)),pickup=dict(path=str(record.relative_to(R)),sha256=sha(record),filters=filters),slug=slug)
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(m['seconds'],[(d['scene'],round(d['start'],3)) for d in m['edits']],flush=True)
def verify():
 check.check(47)
 m=json.loads((w/'report.json').read_text())
 a=build.audio(movie)[85*48000:89*48000]
 i=np.nonzero(abs(a.reshape(400,-1)).max(1)>.01)[0];g=int(np.diff(i).max()-1)/100
 assert 1.96<=g<=2.04
 m['questionPause']=g
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(47)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:assemble()
 if 'render' in sys.argv:build.render(47)
 if 'verify' in sys.argv:verify()
