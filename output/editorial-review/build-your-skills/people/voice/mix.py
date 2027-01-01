from pathlib import Path
import sys,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import group as prev
from group import R,ff,build,check,sha,np,sp,json,rows,stamp,voice,move,B
import av
O=prev.O/'voice'; w=prev.w/'voice';w.mkdir(exist_ok=True,parents=True)
src=prev.movie;movie=O/src.name;master=O/prev.master.name;vtt=O/prev.vtt.name
record=R/'Prompts/people-skills-narration.wav'
base=json.loads((prev.O/'manifest.json').read_text())
assert sha(src)==base['sha256']=='0b7022383376cb9ec346db59d112899ae45256f3209d7bf4f799c6fe3ad2cc46'
assert sha(prev.master)==base['master'] and sha(prev.vtt)==base['captions']
assert sha(record)=='25c535c8f5e09fb295643fed114f89cab76090f78b0b3b9b014f1a3abbfbd131'
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
def videoHash(p):
 h=hashlib.sha256()
 with av.open(str(p)) as f:
  for frame in f.demux(video=0):h.update(bytes(frame))
 return h.hexdigest()
def assemble():
 raw=prev.w/'audio.raw'
 if not raw.exists():prev.prepare()
 assert sha(raw)=='e2a1ff914045b9a0b3b5620f8f1ccb13f7b1e07c650910c4db593af8aceac693'
 a=np.fromfile(raw,np.float32).reshape(-1,2)
 take=build.audio(record)
 assert len(take)==round(3.87*48000)
 l,r=round(.805*48000),round(1.005*48000)
 assert np.max(abs(take[l-240:r+240]))<.002
 y=np.concatenate([take[:l],take[r:]])
 y[l-240:l]*=np.linspace(1,0,240)[:,None];y[l:l+240]*=np.linspace(0,1,240)[:,None]
 y[:60]*=np.linspace(0,1,60)[:,None];y[-480:]*=np.linspace(1,0,480)[:,None]
 y*=10**(-1.05/20)
 start=3785*1600;stop=start+len(y)
 assert np.max(abs(a[start:stop]))<.003
 a[start:stop]+=y
 a.tofile(w/'audio.raw')
 old=prev.vtt.read_text()
 assert old.count('[On screen]')==1
 vtt.write_text(old.replace('00:02:06.163 --> 00:02:09.763\n[On screen] Maya, you caught what we\nmissed. Thanks for speaking up.', '00:02:06.167 --> 00:02:09.837\nMaya, you caught what we missed.\nThanks for speaking up.'))
 assert list(rows(vtt))[-3][-1]==base['pickup']['text']
 m=dict(id=48,source=sha(src),sourcePath=str(src.relative_to(R)),voice=sha(voice),frames=base['frames'],seconds=base['seconds'],cues=base['cues'],joins=[[3785,0],[3809,0],[3895,0]],pickup=dict(path=str(record.relative_to(R)),sha256=sha(record),text=base['pickup']['text'],range=[start/48000,stop/48000],trim=[.805,1.005],gainDB=-1.05))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 for file,target in [(src,movie),(prev.master,master)]:
  sp.run([ff,'-v','error','-y','-i',file,'-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-i',vtt,'-map','0:v:0','-map','1:a:0','-map','2:s:0','-c:v','copy','-af','apad=whole_dur=142.60','-c:a','aac','-b:a','224k','-c:s','mov_text','-disposition:s:0','0','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-movflags','+faststart',w/target.name],check=True)
  assert videoHash(file)==videoHash(w/target.name)
  (w/target.name).replace(target)
  print(target.name,sha(target),flush=True)
def verify():
 check.check(48)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+[3901]))
 assert m['sceneCuts']==base['sceneCuts']
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(48)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 m['videoHashes']=[videoHash(f) for f in (movie,master)]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':assemble();verify()
