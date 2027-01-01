from pathlib import Path
import sys,shutil,subprocess as sp,json,hashlib
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent/'narrated'))
import finish as prev
from finish import build,make,check,sha,src,voice,ff,R,at,times,rows,np
import av
w=prev.w.parent/'question';w.mkdir(exist_ok=True)
src=prev.movie
old=json.loads((prev.O/'manifest.json').read_text())
assert old['sha256']==sha(src)=='55cd79b63f94e34f7315c3ec2d998bcdc05a93de74f5e20ae1baa815255ab779'
assert old['master']==sha(prev.master) and old['captions']==sha(prev.vtt)
movie=O/src.name;master=O/prev.master.name;vtt=O/prev.vtt.name
def setup():
 assert old['scene']==sha(make.O/'story.h')
 s=(make.O/'story.h').read_text()
 assert s.count('What did you notice?')==1
 (w/'story.h').write_text(s.replace('What did you notice?','Why did they say it?'))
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
 data={**old,'sourcePath':str(src.relative_to(R)),'source':sha(src),'scene':sha(w/'story.h'),'change':'0:04 – Why did they say it?','audioCopy':packets(movie,'audio')}
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 check.work=lambda i:w;check.out=lambda i:movie;check.master=lambda i:master;check.vtt=lambda i:vtt;check.src=lambda i:src
 check.check(49)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(old['guardFrames']+m['sceneCuts']+[115,128,225]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(49)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 setup();render();verify()
