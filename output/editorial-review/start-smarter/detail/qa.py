from cut import *
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

expected=vtt
manifest=[]
for i in range(1,8):
 with av.open(str(dst(i))) as c,av.open(str(src(i))) as old:
  v=c.streams.video[0];a=c.streams.audio[0];sub=c.streams.subtitles[0]
  original=old.streams.video[0]
  assert v.frames==original.frames+(-sum(d for a,d in ops(i))) and v.average_rate==30 and (v.width,v.height)==(1280,720)
  assert abs(v.frames/30-a.duration*a.time_base)<.04
  assert sub.codec_context.name=='mov_text' and sub.metadata.get('language')=='eng'
  vtt=dst(i).with_suffix('.en.vtt').read_text()
  assert vtt==expected(i)
  inside=sp.check_output([F,'-v','error','-i',str(dst(i)),'-map','0:s','-f','webvtt','-']).decode()
  def words(txt):return ' '.join(line.strip() for line in txt.splitlines() if line.strip() and '-->' not in line and not line.startswith('WEBVTT'))
  assert words(vtt)==words(inside)
  assert len(vtt.split('-->'))==len(inside.split('-->'))
  def times(t):return np.array([[sec(k if k.count(':')==2 else '00:'+k) for k in l.split(' --> ')] for l in t.splitlines() if '-->' in l])
  assert np.abs(times(vtt)-times(inside)).max()<.002
  assert dst(i).stat().st_size>12000000
  v.thread_count=4
  n=0
  for frame in c.decode(v):
   assert abs(frame.time-n/30)<.0001
   n+=1
  assert n==v.frames
  old.seek(int((original.frames/30-1)*1e6))
  end=next(frame0 for frame0 in old.decode(original) if frame0.time>=original.frames/30-.3)
  assert np.abs(frame.to_ndarray(format='rgb24').astype(float)-end.to_ndarray(format='rgb24')).mean()<3.0
  x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(dst(i)),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32).reshape(-1,2)
  y=mix(i)
  m=min(len(x),len(y))
  quality=float(np.dot(x[:m,0],y[:m,0])/(np.linalg.norm(x[:m,0])*np.linalg.norm(y[:m,0])))
  assert quality>.98 and max(abs(x[-110000:,0]))<.002
  obj=dict(id=i,name=dst(i).name,frames=n,seconds=round(n/30,3),captions=vtt.count('-->'),source_sha256=sha(src(i)),sha256=sha(dst(i)),audio_correlation=round(quality,5),edits=ed[i])
  print(i,n,obj['seconds'],obj['captions'],round(quality,5),flush=True);manifest.append(obj)
(S/'checks/manifest.json').write_text(json.dumps(manifest,indent=2))
print('total',sum(f['frames'] for f in manifest)/30)

