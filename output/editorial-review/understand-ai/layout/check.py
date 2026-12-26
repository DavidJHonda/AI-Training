"""Decode the reviews and compare timing, narration, captions and outro to the installed cuts."""
from review import *
def packets(p,kind):
 with av.open(str(p)) as f:
  return [(pkt.pts*pkt.time_base,pkt.duration*pkt.time_base,hashlib.sha256(bytes(pkt)).digest()) for pkt in f.demux(getattr(f.streams,kind)[0]) if pkt.size]
def verify_footer(file,n,footer):
 # All teaching frames must match the shared footer, including wipes and close.
 with av.open(str(file)) as f:
  v=f.streams.video[0];v.thread_count=3
  width=v.width; height=width*56//1280
  # Compare the luma plane at delivery size, without downscaling the entire film.
  ref=np.asarray(Image.open(footer).convert('L').resize((width,height)),dtype=np.float32)
  ref=(16+ref*219/255).round().astype('int16')[::3,::3]
  for j,fr in enumerate(f.decode(v)):
   assert abs(fr.time-j/30)<.0001
   if j>=n-99:continue
   plane=fr.planes[0]
   y=np.ndarray((fr.height,fr.width),np.uint8,buffer=plane,strides=(plane.line_size,1))
   delta=np.abs(y[-height::3,::3]-ref)
   assert delta.mean()<10 and delta[:,:width//10].mean()<17 and delta[:,-width//20:].mean()<17,(j,delta.mean())
   assert np.abs(y[:height:3,::3]-ref).mean()>10,(j,'possible header')
  assert j+1==n
  count=n-99
  print(width,height,count,'footer frames verified',flush=True)

def check(i):
 data=json.loads((E/'index.html').read_text().split('cuts}=',1)[1].splitlines()[0][:-1])
 film=data['films'][i-1]
 old=original(i)
 movie=U/old.name;master=U/(old.stem+'-master-1080p.mp4')
 cap=movie.with_suffix('.en.vtt')
 assert sha(cap)==sha(old.with_suffix('.en.vtt'))
 with av.open(str(old)) as f:n=f.streams.video[0].frames
 for file,sz in [(movie,1280),(master,1920)]:
  with av.open(str(file)) as f:
   v=f.streams.video[0];v.thread_count=3
   assert v.average_rate==30 and v.width==sz and v.height==sz*9//16 and v.frames==n
   assert f.streams.subtitles[0].metadata['language']=='eng'
  verify_footer(file,n,U/(old.stem+'-footer.png'))
  for kind in ['audio','subtitles']:
   assert packets(file,kind)==packets(old,kind),(i,kind)
  for t in [n/30-.5,n/30-2.9]:
   diff=np.abs(np.array(grab(file,t).resize((320,180)),float)-np.array(grab(old,t).resize((320,180)),float)).mean()
   assert diff<3,(file,t,diff)
 print(i,n,'frames, audio and subtitle packets match',flush=True)
 return dict(id=i,frames=n,seconds=n/30,cues=len(list(rows(cap.read_text()))),prior=sha(old),sha256=sha(movie),master=sha(master),captions=sha(cap),audioAndCaptionsMatchPrior=True,captionLines=guide[i][3],scenes=guide[i][2])
if __name__=='__main__':
 ids=list(map(int,sys.argv[1:])) or list(guide)
 data=[check(i) for i in ids]
 if set(ids)==set(guide):(U/'manifest.json').write_text(json.dumps(data,indent=2)+'\n')
