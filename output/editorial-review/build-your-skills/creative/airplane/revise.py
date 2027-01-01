from pathlib import Path
import sys,shutil,subprocess as sp,json,hashlib
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent/'question'))
import revise as prev
from revise import build,make,check,sha,src,voice,ff,R,at,times,rows,np
import av
w=prev.w.parent/'airplane';w.mkdir(exist_ok=True)
src=prev.movie
old=json.loads((prev.O/'manifest.json').read_text())
assert old['sha256']==sha(src)=='b23ec17636852713a76ea8e1bb9ba386286223eb91053165276797b34fbacbb0'
assert old['master']==sha(prev.master) and old['captions']==sha(prev.vtt)
movie=O/src.name;master=O/prev.master.name;vtt=O/prev.vtt.name
clip=prev.O/'paper-plane.mp4'
assert sha(clip)=='a21f4364c0b5ed488b12d32cc27be0f692c55a8dd6406571f871c2c0891043ac'
def setup():
 s=(make.O/'story.h').read_text().replace('What did you notice?','Why did they say it?')
 assert hashlib.sha256(s.encode()).hexdigest()==old['scene']
 s=s[:s.index('void wall(){')]+(prev.O/'plane.h').read_text()+s[s.index('void artTools()'):]
 (w/'story.h').write_text(s)
 assert sha(w/'story.h')=='3fdaef73739cfc8c5e3b12b2a87f48ae5d58699f15a27a086be17ab5cc744b37'
 for name in ['clock.bin','audio.raw','bar.png']:shutil.copyfile(prev.w/name,w/name)
 shutil.copyfile(prev.vtt,vtt)
 make.w=w;make.compile_scene()
def packets(path,kind):
 h=hashlib.sha256()
 with av.open(str(path)) as c:
  for pkt in c.demux(**{kind:0}):
   if pkt.size:h.update(bytes(pkt))
 return h.hexdigest()
def render():
 build.prepare=build.edit=lambda i:None
 build.work=lambda i:w;build.out=lambda i:w/'web-temp.mp4';build.master=lambda i:w/'master-temp.mp4';build.vtt=lambda i:vtt
 build.titles[49]='Creative Thinking'
 build.render(49)
 for path,oldpath,new in [(w/'web-temp.mp4',src,movie),(w/'master-temp.mp4',prev.master,master)]:
  sp.run([ff,'-v','error','-y','-i',path,'-i',oldpath,'-map','0:v','-map','1:a','-map','1:s','-map_metadata','1','-c','copy','-movflags','+faststart',new],check=True)
  for kind in ['audio','subtitles']:assert packets(new,kind)==packets(oldpath,kind)
def verify():
 data={**old,'sourcePath':str(src.relative_to(R)),'source':sha(src),'scene':sha(w/'story.h'),'change':'0:07.50–0:19.87 · Approved folding paper airplane replaces the route over the blocks','approvedOpening':sha(clip),'audioCopy':packets(movie,'audio')}
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 check.work=lambda i:w;check.out=lambda i:movie;check.master=lambda i:master;check.vtt=lambda i:vtt;check.src=lambda i:src
 check.check(49)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(old['guardFrames']+m['sceneCuts']+[225,259,276,290,303,322,351,373,381,407,596,1590]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(49)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 setup();render();verify()
