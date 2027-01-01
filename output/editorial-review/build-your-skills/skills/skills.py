"""Rebuild the human-skills sequence. The silent middle uses provisional phrase times."""
from pathlib import Path
import sys,subprocess as sp,json
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent/'balance'))
import balance as b
from balance import np,ff,sha
w=b.w.parent/'skills';w.mkdir(exist_ok=True)
original=b.movie
assert sha(original)==json.loads((b.O/'manifest.json').read_text())['sha256']
b.O=O;b.w=w
def timeline(anchors):
 # Anchor times are relative to the beginning of the AI Studio recording.
 design=[0,3.4,6.34,7.97,9.85,11.46,13.38,15.54,18.44,21.65]
 assert len(anchors)==len(design) and min(np.diff(anchors))>0
 mid=(np.interp(np.arange(round(anchors[-1]*30))/30,anchors,design)*30).round().astype(np.int32)+492
 # Keep the exact opening through “build it” and the original three-question sequence.
 old=np.fromfile(w.parent/'balance/clock.bin',np.int32)
 assert len(old)==2078 and old[1491]==round(59.55*30)
 return old[:498],mid,old[1491:]
if __name__=='__main__':
 b.compile_scene()
 start,mid,end=timeline([0,3.4,6.34,7.97,9.85,11.46,13.38,15.54,18.44,21.65])
 np.concatenate([start,mid,end]).tofile(w/'full-clock.bin')
 mid.tofile(w/'clock.bin')
 b.preview([15.65,18.4,21.1,23.3,25.2,27,28.7,31.1,36.4])
 with sp.Popen(['./draw','1280','0',str(len(mid)),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','veryfast','-movflags','+faststart',O/'skills-visual-preview.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
