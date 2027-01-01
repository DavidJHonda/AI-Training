from revise import *
record=R/'Prompts/wheres-the-line-narration-2.wav'
assert sha(record)=='f9d2fdd6a4474cf0a3b701153f9585006d5307e760884bd0d716aa737583feda'
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
filters='aformat=channel_layouts=stereo,highpass=f=65,volume=5.0dB,alimiter=limit=0.83:attack=5:release=70:level=0:latency=1'
def prepare():
 raw=sp.check_output([ff,'-v','error','-i',record,'-af',filters,'-ar','48000','-ac','2','-f','f32le','-'])
 a=np.frombuffer(raw,np.float32).reshape(-1,2)
 assert len(a)==round(15.03*48000)
 parts=[];log=[]
 def part(l,r,pre,frames,anchors):
  x=np.zeros((frames*1600,2),np.float32)
  p=round(pre*48000)
  y=a[round(l*48000):round(r*48000)].copy()
  y[:50]*=np.linspace(0,1,50)[:,None];y[-240:]*=np.linspace(1,0,240)[:,None]
  x[p:p+len(y)]=y
  parts.append((x,[t-l+pre for t in anchors]));log.append([l,r,pre,frames])
 part(0,2.18,.25,74,[0])
 part(2.43,4.69,0,68,[2.625])
 part(5.405,15.03,0,297,[5.61,7.81,10.65,13.48])
 n,sub=assemble(parts)
 m=json.loads((w/'edit.json').read_text())
 m.update(pickup=dict(path=str(record.relative_to(R)),sha256=sha(record),parts=log,filters=filters))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def verify():
 check.check(47)
 m=json.loads((w/'report.json').read_text());t=m['edits'][5]['frame']/30
 a=build.audio(movie)[round((t-2.9)*48000):round((t+1.1)*48000)]
 i=np.nonzero(abs(a.reshape(400,-1)).max(1)>.01)[0];gap=int(np.diff(i).max()-1)/100
 assert 1.96<=gap<=2.04,gap
 m['questionPause']=gap
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(47)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'render' in sys.argv:build.render(47)
 if 'verify' in sys.argv:verify()
