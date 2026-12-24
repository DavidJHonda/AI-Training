from build import *
manifest=[]
for i in cuts:
 with av.open(str(dest(i))) as c,av.open(str(source(i))) as old:
  v=c.streams.video[0];a=c.streams.audio[0];sub=c.streams.subtitles[0]
  original=old.streams.video[0]
  assert v.frames==original.frames+edit[i][1] and v.average_rate==30 and (v.width,v.height)==(1280,720)
  assert abs(v.frames/30-a.duration*a.time_base)<.04
  assert sub.codec_context.name=='mov_text' and sub.metadata.get('language')=='eng'
  vtt=dest(i).with_suffix('.en.vtt').read_text()
  assert vtt==captions(i)
  inside=sp.check_output([F,'-v','error','-i',str(dest(i)),'-map','0:s','-f','webvtt','-']).decode()
  def words(txt):return ' '.join(line.strip() for line in txt.splitlines() if line.strip() and '-->' not in line and not line.startswith('WEBVTT'))
  assert words(vtt)==words(inside)
  assert len(vtt.split('-->'))==len(inside.split('-->'))
  v.thread_count=4
  n=0
  for frame in c.decode(v):
   assert abs(frame.time-n/30)<.0001
   n+=1
  assert n==v.frames
  old.seek(int((original.frames/30-1)*1e6))
  end=next(frame0 for frame0 in old.decode(original) if frame0.time>=original.frames/30-.3)
  assert np.abs(frame.to_ndarray(format='rgb24').astype(float)-end.to_ndarray(format='rgb24')).mean()<3.0
  x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(dest(i)),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32).reshape(-1,2)
  y=sound(i)
  m=min(len(x),len(y))
  quality=float(np.dot(x[:m,0],y[:m,0])/(np.linalg.norm(x[:m,0])*np.linalg.norm(y[:m,0])))
  assert quality>.98 and max(abs(x[-110000:,0]))<.002
  obj=dict(id=i,name=dest(i).name,frames=n,seconds=round(n/30,3),captions=vtt.count('-->'),source_sha256=sha(source(i)),sha256=sha(dest(i)),audio_correlation=round(quality,5),cuts=cuts[i],pauses=pauses.get(i,[]),animation_frames=scenes[i])
  print(i,n,obj['seconds'],obj['captions'],round(quality,5),flush=True);manifest.append(obj)
(W/'checks/manifest.json').write_text(json.dumps(manifest,indent=2))
print('total',sum(f['frames'] for f in manifest)/30)

