from build_detail import *
import hashlib, re
def audiohash(f):
 with av.open(str(f)) as c:
  dig=hashlib.sha256()
  for p in c.demux(c.streams.audio[0]):dig.update(bytes(p))
  return dig.hexdigest()
def check(i):
 f=target(i)
 vtt=f.with_suffix('.en.vtt').read_text()
 with av.open(str(f)) as c:
  v=c.streams.video[0];a=c.streams.audio[0];sub=c.streams.subtitles[0]
  assert v.frames==len(timeline(i))+99 and v.average_rate==30 and (v.width,v.height)==(1280,720)
  assert abs(v.frames/30-a.duration*a.time_base)<.04
  assert sub.codec_context.name=='mov_text' and sub.metadata.get('language')=='eng'
  inside=sp.check_output([F,'-v','error','-i',str(f),'-map','0:s','-f','webvtt','-']).decode()
  def words(txt):return ' '.join(line.strip() for line in txt.splitlines() if line.strip() and '-->' not in line and not line.startswith('WEBVTT'))
  assert words(vtt)==words(inside)
  assert vtt.count('-->')==inside.count('-->')
  for line in vtt.splitlines():assert len(line)<=42,line
  prev=0
  for x in vtt.strip().split('\n\n')[1:]:
   start,stop=map(clock,x.splitlines()[0].split(' --> '))
   assert prev-.001<=start<stop<=(v.frames-99)/30
   prev=stop
  v.thread_count=3
  for j,fr in enumerate(c.decode(v)):
   assert abs(fr.time-j/30)<.0001
   if j==v.frames-90:hold=fr.to_ndarray(format='rgb24')
  assert j+1==v.frames
  assert abs(hold.astype(float)-fr.to_ndarray(format='rgb24')).mean()<2
  x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(f),'-vn','-f','f32le','-ar','48000','-ac','1','-']),np.float32)
  assert np.max(abs(x[-144000:]))<.002
  y=sf.read(X/f'voice{i}.wav',dtype='float32')[0].mean(axis=1)
  assert np.corrcoef(x[:len(y)],y)[0,1]>.99
  row=dict(id=i,name=f.name,frames=v.frames,seconds=round(v.frames/30,3),captions=vtt.count('-->'),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),audio='original narrator',edits=log(i))
  print(i,row['seconds'],row['captions'],flush=True)
  return row
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:rows=list(pool.map(check,range(9,16)))
 (X/'manifest.json').write_text(json.dumps(rows,indent=1))
