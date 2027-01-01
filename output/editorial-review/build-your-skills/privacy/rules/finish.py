"""Three Google AI Studio pickups. Render only from the original clock and uncompressed mixes."""
from edit import *
record=R/'Prompts/honesty-narration-2.wav'
assert sha(record)=='0b435a672c9e14f20aae8158a06120b51e7cb147fedfa507f5abd059ff74c066'
movie=O/src.name;master=O/parent.master.name;vtt=O/parent.vtt.name
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
build.edit=build.prepare=lambda i:None
filters='aformat=channel_layouts=stereo,highpass=f=65,volume=3.9dB,alimiter=limit=0.83:attack=5:release=70:level=0:latency=1'
def prepare():
 raw=sp.check_output([ff,'-v','error','-i',record,'-af',filters,'-ar','48000','-ac','2','-f','f32le','-'])
 a=np.frombuffer(raw,np.float32).reshape(-1,2)
 assert len(a)==round(36.22*48000)
 takes=[];specs=[]
 def part(start,stop,pre,frames,design):
  x=np.zeros((frames*1600,2),np.float32)
  sample=round(pre*48000)
  y=a[round(start*48000):round(stop*48000)].copy()
  y[:60]*=np.linspace(0,1,60)[:,None];y[-320:]*=np.linspace(1,0,320)[:,None]
  x[sample:sample+len(y)]=y
  anchors=[(0,0)]+[(t-start+pre,design_t) for t,design_t in design]
  takes.append((x,anchors))
  specs.append(dict(start=start,stop=stop,pre=pre,frames=frames,anchors=anchors))
 part(0,2.65,.22,90,[(0,.14),(2.33,3),(2.75,3.4)])
 part(2.83,23.76,0,641,[(3.07,.12),(5.0,2.05),(7.17,4.95),(8.92,7.55),(11.94,10.92),(14.38,13.67),(15.57,14.48),(16.37,15.3),(17.32,17.31),(17.83,17.8),(19.0,19.4),(20.57,22.58),(23.53,26.2),(24.2,26.8)])
 part(24.04,36.22,0,374,[(24.33,.15),(26.7,3.04),(30.12,6.25),(32.09,8.56),(33.28,10.3),(34.23,11.68),(36.22,15.6),(36.52,15.9)])
 school=R/'Prompts/honesty-narration-3.wav'
 assert sha(school)=='7d3aa54c255e53bf2e1d4bfdbd9503511bb8519bb10f6bbf5d2268f2f20e3e32'
 eq=filters.replace('3.9dB','3.3dB')
 take=sp.check_output([ff,'-v','error','-i',school,'-af',eq,'-ar','48000','-ac','2','-f','f32le','-'])
 y=np.frombuffer(take,np.float32).reshape(-1,2).copy()
 assert len(y)==round(24.64*48000)
 y[:48]*=np.linspace(0,1,48)[:,None];y[-192:]*=np.linspace(1,0,192)[:,None]
 x=np.zeros((750*1600,2),np.float32);x[4800:4800+len(y)]=y
 takes.append((x,[(0,0),(25,25)]))
 n,_=assemble(takes)
 m=json.loads((w/'edit.json').read_text())
 m['pickup']=dict(path=str(record.relative_to(R)),sha256=sha(record),parts=specs,filters=filters)
 m['school']=dict(path=str(school.relative_to(R)),sha256=sha(school),filters=eq,pre=.1,frames=750)
 m['base']=json.loads((B/'manifest.json').read_text())['sha256']
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def validate():
 check.check(46)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/'clock.bin',np.int32)
 boundaries=[9.05,13.5,364.85,370.85,382.55,87.9,92.7,100.95,105.1,118.1,142.4,157.2,169.8,180.7,184.4,193]
 frames=[int(np.where(c>=np.ceil(t*30-1e-6))[0][0]) for t in boundaries[:2]]
 for part in m['edits']:
  i=part['frame']
  for t in boundaries[2:]:
   z=np.ceil(t*30-1e-6)
   hits=np.where((c[i:i+part['frames']-1]<z)&(c[i+1:i+part['frames']]>=z))[0]
   if len(hits):frames.append(int(hits[0])+1+i)
 assert c[686]==664 and c[687]==9000 and not np.any((c>=665)&(c<813))
 assert list(rows(vtt))[5][2]=='So, how should you use AI in school?'
 # A valid cut can still show the wrong prompt. Verify the complete numbered sequence.
 questions=[a for a,b,line in rows(vtt) if line.startswith(('First, what does AI','Second, who am I','Third, what could'))]
 assert len(questions)==3
 for t,lower,upper in zip(questions,[450,142.4,157.2],[466,157.2,169.8]):
  assert lower*30<=c[round(t*30)]<upper*30, (t,lower)
 q2=next(p['frame']+p['frames'] for p in m['edits'] if p['name']=='pickup 3')
 q3=int(np.where((np.arange(len(c))>q2)&(c>=4716))[0][0])
 assert c[q2]==4272 and c[q3]==4716 and q3-q2>12*30
 assert (np.diff(c[q2:q3])>=0).all() and len(np.unique(c[q2:q3]))>300
 assert c[777]==18000 and c[1526]==18749 and (c[1527:1539]==18749).all() and c[1539]==10800
 assert not ((c>=813)&(c<2637)).any()
 frames.extend([777+round(x*30) for x in [9.2,17.7]])
 m['privacyQuestions']={'audio':questions,'aidFrame':q2,'messageFrame':q3}
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+frames))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(46)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(46)
 if 'verify' in sys.argv:validate()
