from cut import *
import av, check
def guard():
 frames=join+97*30+99
 boundaries=[9.05,13.5,22.3,27.08,50.84,58.4,68.83,73.15,78.4,84,87.9,92.7,100.95,start]+[start+t for t in (13,17,29,37.3,52.1,64.7,75.6,79.3,87.9,97)]
 cuts=[int(np.ceil(t*30-1e-6)) for t in boundaries]
 with av.open(str(movie)) as f:
  v=f.streams.video[0];v.thread_count=4
  assert (v.frames,v.width,v.average_rate)==(frames,1280,30) and len(f.streams.subtitles)==1
  d=[]
  for j,frame in enumerate(f.decode(v)):
   assert abs(frame.time-j/30)<.001
   y=np.frombuffer(frame.planes[0],dtype=np.uint8).reshape(-1,frame.planes[0].line_size)[:720:8,:1280:8].astype('float32')
   if j==0:bar=y[-7:]
   else:d.append(float(np.mean(abs(y-prev))))
   if j<frames-99:assert np.abs(y[-7:]-bar).mean()<6
   if j>frames-89:assert d[-1]<2
   prev=y
  assert j+1==frames
 a=build.audio(movie);b=build.audio(src)[:join*1600]
 c=np.corrcoef(a[:len(b):5,0],b[::5,0])[0,1]
 assert c>.99 and np.max(abs(a[len(b)+2400:]))<.0001
 m=dict(frames=frames,sha=sha(movie),source=sha(src),correlation=c,guardFrames=cuts,extraCuts=[i+1 for i,x in enumerate(d) if x>18 and i+1 not in cuts])
 (w/'report.json').write_text(json.dumps(m,indent=2))
 print(m,flush=True)
 check.work=lambda i:w;check.out=lambda i:movie
 check.guard(46)
guard()
