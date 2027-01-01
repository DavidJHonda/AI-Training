"""Rebuild the review candidate with David's Google AI Studio recording."""
from cut import *
import check
recording=R/'Prompts/honesty-narration.wav'
assert sha(recording)=='00dce96c589442249d740b1c22d90face87f3678dac10d6336acfad89091fa57'
movie=O/(slug+'.mp4');vtt=movie.with_suffix('.en.vtt');master=O/(slug+'-master-1080p.mp4')
build.titles[46]='Honesty & Privacy';build.names[46]=slug
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
build.edit=build.prepare=lambda i:None
lead=.4
filters='aformat=channel_layouts=stereo,highpass=f=65,volume=5.7dB,alimiter=limit=0.83:attack=5:release=70:level=0:latency=1'
times=[0,1.8,4.04,5.49,8.88,11.62,16.05,19.63,22.49,25.39,28.14,30.57,32.95,34.83,37.52,39.78,42.75,45.92,47.99,51.26,54.95,58.13,60.55,63.97,66.68,69.22,72.81,76.19,77.86,80.56,82.31,83.88]
def prepare():
 assert len(times)==len(phrases) and ' '.join(x for t,x in phrases)==' '.join((O/'PICKUP.txt').read_text().split())
 original=build.audio(src)[:join*1600].copy()
 original[-480:]*=np.linspace(1,0,480)[:,None]
 raw=sp.check_output([ff,'-v','error','-i',recording,'-af',filters,'-ar','48000','-ac','2','-f','f32le','-'])
 voice=np.frombuffer(raw,np.float32).reshape(-1,2).copy()
 voice[:72]*=np.linspace(0,1,72)[:,None];voice[-480:]*=np.linspace(1,0,480)[:,None]
 n=join+round((lead+len(voice)/48000+1.75)*30)
 delta=start+lead
 a=np.zeros((n*1600,2),np.float32);a[:join*1600]=original
 idx=round(delta*48000);a[idx:idx+len(voice)]=voice
 a.tofile(w/'audio.raw')
 design=[t for t,x in phrases]
 anchors=[[0,0],[lead,.12]]
 anchors.extend([t+lead,d] for t,d in zip(times[1:],design[1:]))
 anchors+=[[lead+85.74,95.45],[(n-join)/30,97]]
 clock=np.rint(np.interp(np.arange(n-join)/30,*zip(*anchors))*30).astype(np.int32)
 c=np.concatenate([np.arange(join,dtype=np.int32),join+clock])
 assert np.diff(c).min()>=0
 c.tofile(w/'clock.bin')
 cues=sub.read_text().strip().split('\n\n')[:27]
 for i,((d,x),t,u) in enumerate(zip(phrases,times,times[1:]+[85.96])):
  end=u-.08
  if i in [5,6,8,9,12,13,17,18,20,22,24,25,28,30]:end-=.16
  cues.append(stamp(delta+t)+' --> '+stamp(delta+end)+'\n'+'\n'.join(textwrap.wrap(x,width=39,break_on_hyphens=False)))
 vtt.write_text('\n\n'.join(cues)+'\n')
 assert len(list(rows(vtt)))==58
 m=dict(id=46,title=build.titles[46],slug=slug,source=sha(src),sourcePath=str(src.relative_to(R)),seconds=(n+99)/30,frames=n+99,cues=58,joins=[[join,0]],pickup=dict(path=str(recording.relative_to(R)),sha256=sha(recording),filters=filters,start=delta,seconds=len(voice)/48000,anchors=anchors),edits=[[0,start,'Original voice'],[start,delta,'Transition'],[delta,delta+85.74,'Google AI Studio']])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(n,delta,m['seconds'],flush=True)
def validate():
 check.check(46)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/'clock.bin',np.int32)
 ts=[9.05,13.5,22.3,27.08,50.84,58.4,68.83,73.15,78.4,84,87.9,92.7,100.95,start]+[start+t for t in (13,17,29,37.3,52.1,64.7,75.6,79.3,87.9)]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[int(np.searchsorted(c,np.ceil(t*30-1e-6))) for t in ts]))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(46)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(46)
 if 'verify' in sys.argv:validate()
