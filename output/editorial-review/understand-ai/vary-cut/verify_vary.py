from vary_cut import *
from check import verify_footer,packets
movie=D/source.name
master=D/'why-answers-vary-master-1080p.mp4'
caption=movie.with_suffix('.en.vtt')
originalLayout=json.loads((U/'manifest.json').read_text())[-1]
assert originalLayout['id']==26 and sha(source)==originalLayout['sha256']
bands=[[round(editedClock(a),3),round(editedClock(b),3),h] for a,b,h in originalLayout['captionLines']]
snaps=[12,47,63,69,71.5,74,81.5,98.5,155.5,178.5]
def verify():
 cues=list(rows(caption.read_text()))
 assert len(cues)==42 and all(a<b<=z for (a,b,_),(z,_,_) in zip(cues,cues[1:]))
 for path,w in [(movie,1280),(master,1920)]:
  with av.open(str(path)) as f:
   v=f.streams.video[0]
   assert v.average_rate==30 and v.width==w and v.height==w*9//16 and v.frames==frames
   assert f.streams.subtitles[0].metadata['language']=='eng'
   print(path.name,frames,f.duration/1e6,flush=True)
  side=sp.check_output([F,'-v','error','-i',str(path),'-map','0:s:0','-f','webvtt','-']).decode()
  def norm(s):return ' '.join(s.split())
  assert [norm(a) for a in side.splitlines() if a and '-->' not in a and a!='WEBVTT']==[norm(a) for a in caption.read_text().splitlines() if a and '-->' not in a and a!='WEBVTT']
  actual=[float(a*1e3) for a,d,h in packets(path,'subtitles') if d]
  texts=[(float(p.pts*p.time_base),float(p.duration*p.time_base),bytes(p)[2:].decode()) for c in [av.open(str(path))] for p in c.demux(c.streams.subtitles[0]) if p.size>2]
  assert len(texts)==len(cues)
  for (a,b,wrd),(t,d,line) in zip(cues,texts):
   assert abs(a-t)<.002 and abs(b-t-d)<.002 and norm(wrd)==norm(line)
  verify_footer(path,frames,U/'why-answers-vary-footer.png')
  for t in [frames/30-2.91,frames/30-.1]:
   d=np.abs(np.array(grab(path,t).resize((320,180)),float)-np.array(grab(source,t+delta/30).resize((320,180)),float)).mean()
   assert d<3,d
 for t in snaps+[70.4,70.7,72.2,77.4,90,113,169]:
  priorT=t+(delta/30 if t>=2120/30 else 0)
  diff=np.abs(np.asarray(grab(movie,t),float)-np.asarray(grab(source,priorT),float)).mean()
  assert diff<4,(t,diff)
 assert packets(master,'audio')==packets(movie,'audio')
 def mono(p):return np.frombuffer(sp.check_output([F,'-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),dtype='float32')
 prior=mono(source);y=mono(movie)
 assert abs(len(y)/48000-frames/30)<.04
 x=shorten(prior,1600)
 n=min(len(x),len(y))
 corr=float(np.corrcoef(x[:n],y[:n])[0,1])
 print('Audio correlation',corr,flush=True);assert corr>.99
 assert np.max(abs(y[-140000:]))<.001
 record=dict(id=26,frames=frames,seconds=frames/30,cues=len(cues),sha256=sha(movie),prior=sha(source),master=sha(master),captions=sha(caption),audioCorrelation=corr,reviewCuts=[[a/30,b/30] for a,b in cuts],captionLines=bands,scenes=snaps)
 (D/'manifest.json').write_text(json.dumps(record,indent=2)+'\n')
if __name__=='__main__':verify()
