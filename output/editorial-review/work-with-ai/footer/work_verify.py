"""Validate the new copies against the unmodified source cuts."""
from work_render import *
sys.path.insert(0,str(E/'start-smarter/footer'))
from verify import verify_footer,packets,rows,grab,np
U=X
def check(i, output=U, baseline=None):
 old=baseline or original(i)
 movie=output/old.name;master=output/(old.stem+'-master-1080p.mp4')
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
 return dict(id=i,frames=n,seconds=n/30,cues=len(list(rows(cap.read_text()))),prior=sha(old),sha256=sha(movie),master=sha(master),captions=sha(cap),audioAndCaptionsMatchPrior=True)
def verify(i):
 entry=check(i)
 (K/f'verified-{i}.json').write_text(json.dumps(entry,indent=2))
 return entry
if __name__=='__main__':
 for i in list(map(int,sys.argv[1:])) or projects:verify(i)
