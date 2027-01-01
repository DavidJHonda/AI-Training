"""Render the approved revised scenes on the third Google AI Studio recording."""
from pathlib import Path
import sys
O=Path(__file__).resolve().parent
previous=O.parent/'revision'
sys.path.insert(0,str(previous))
from plan import base, program, create, np
w=create.w.parent/O.name
w.mkdir(exist_ok=True)
create.w=w
create.O=O
import plan
plan.w=w
plan.here=previous
from create import build,check,R,sha,rows,stamp,json,B,sys
src=previous/'people-skills.mp4'
movie=O/src.name
master=O/'people-skills-master-1080p.mp4'
voice=R/'Prompts/people-skills-narration-3.wav'
vtt=movie.with_suffix('.en.vtt')
assert sha(voice)=='9a807a864a17a99d04ebd21d25260d54a85af961ef3330ded782d6af56722fa4'
assert sha(src)=='a2c77f01e5bc9289c37df3bc7bfcd437620c45deaa9869098ac4aa6bf55f9351'
for mod in build,check:
 mod.work=lambda i:w
 mod.src=lambda i:src
 mod.out=lambda i:movie
 mod.master=lambda i:master
 mod.vtt=lambda i:vtt
# Narration onset and corresponding point in the silent animatic. Move pictures only.
beats=[
 (0,0),(3,2.86),(5.93,5.48),(8.33,8.01),(10.50,10.34),(12.12,11.98),
 (14.66,14.65),(15.88,15.46),(17.31,17.87),(19.12,19.55),(20.82,21.28),
 (23.14,24.15),(25.17,25.85),(27.81,28.5),(29.29,29.98),
 (32.23,32.90),(34.91,35.38),(37.9,38.05),(39.46,39.42),(40.16,40.04),
 (42.08,42.55),(43.32,43.74),(45.08,46.80),
 (47.10,48.65),(52.65,53.50),(53.41,54.07),(55.05,55.69),(56.55,57.41),(59.34,59.92),
 (61.48,63.25),(66.49,67.85),(66.98,68.33),(69.79,71.52),(74.19,76.03),
 (77.78,79.53),(79.08,80.78),(80.9,83.25),(82.9,85.07),
 (86.09,87.57),(91.01,92.09),(93.46,94.59),
 (96.75,97.77),(99.7,100.79),(102.51,103.01),(104.92,106.10),
 (109.58,110.32),(113.84,113.32),(115.42,115.32),(118.85,118.1),
 (122.15,121.07),(124.36,124.01),
 (127.51,127),(130.77,129.89),(133.88,132.75),(138.09,136.76),
 (143.31,142.10),(144.22,143.08),(145.80,145.53),
 (145.83,151.5),(148,153.76),(151.45,157.28)]
n=round(beats[-1][0]*30)
create.boundaries=[x for x,y in beats[1:-1]]
# Tiny isolated impulses during room tone, with 7 ms fades. Speech stays in place.
clicks=[(31.626,31.669),(70.392,70.45),(90.982,91.032),(96.233,96.27),(96.918,96.969),
        ]
def prep():
 script=R/'lessons/people-skills.md'
 caps=[]
 for line in (O/'lines.txt').read_text().strip().splitlines():
  a,b,t=line.split(' ',2);a=float(a);b=float(b)
  assert a<b and (not caps or a>=caps[-1][1]) and b-a>1.1
  assert max(map(len,t.split('|')))<=44 and t.count('|')<=1,t
  caps.append((a,b,t.replace('|','\n')))
 assert ' '.join(' '.join(t.split()) for a,b,t in caps)==' '.join(script.read_text().split())
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(a)+' --> '+stamp(b)+'\n'+t for a,b,t in caps)+'\n')
 a=build.audio(voice).copy()
 assert len(a)==155870*48
 for left,right in clicks:
  i,j=round(left*48000),round(right*48000)
  env=np.full(j-i,.025)
  env[:336]=np.linspace(1,.025,336);env[-336:]=env[:336][::-1]
  a[i:j]*=env[:,None]
 # "too" ends at 144.91s. "Listen" starts at 151.36s in take 3.
 # Retain the natural decay and onset. Fade only the quiet room tone.
 left,right=round(145.14*48000),round(151.30*48000)
 a[left-960:left]*=np.linspace(1,0,960)[:,None]
 a[right:right+960]*=np.linspace(0,1,960)[:,None]
 a=np.concatenate((a[:left],np.zeros((round(.71*48000),2),a.dtype),a[right:]))
 a*=10**(-.6/20)
 np.pad(a,((0,n*1600-len(a)),(0,0))).tofile(w/'audio.raw')
 x,y=np.array(beats).T
 clock=np.rint(np.interp(np.arange(n)/30,x,y)*30).astype(np.int32)
 assert min(np.diff(clock))>=0 and np.array_equal(np.where(np.diff(clock)>2)[0],[4374])
 clock.tofile(w/'clock.bin')
 m=dict(id=48,source=sha(src),sourcePath=str(src.relative_to(R)),voice=sha(voice),voicePath=str(voice.relative_to(R)),script=sha(script),animatic=sha(previous/'people-skills-silent-draft.mp4'),frames=n+99,seconds=(n+99)/30,joins=[[4375,0]],trim=[145.14,151.3],insertedSilence=.71,speechPause=[144.91,145.91],cues=len(caps),timing=beats,attenuated=clicks,gainDb=-.6)
 (w/'edit.json').write_text(json.dumps(m,indent=2));print(n,len(caps),m['seconds'],flush=True)
if __name__=='__main__':
 prep()
 if 'render' in sys.argv:
  (w/"changes.h").write_bytes((previous/"changes.h").read_bytes())
  program()
  build.render(48)
 if 'verify' in sys.argv:create.verify()
