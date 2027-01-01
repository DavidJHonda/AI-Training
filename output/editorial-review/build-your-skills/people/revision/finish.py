"""Render the approved revised scenes on the third Google AI Studio recording."""
from plan import here as O, base, w, program, create, np
from create import build,check,R,sha,rows,stamp,json,B,sys
src=base/'people-skills.mp4'
movie=O/src.name
master=O/'people-skills-master-1080p.mp4'
voice=R/'Prompts/people-skills-narration-3.wav'
vtt=movie.with_suffix('.en.vtt')
assert sha(voice)=='9a807a864a17a99d04ebd21d25260d54a85af961ef3330ded782d6af56722fa4'
assert sha(src)=='fc0ee62bc6f5ea8a58bdec1d2bb84ec0da5110bee1885ab703062cde4d7af5c9'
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
 (143.31,142.10),(144.22,143.08),(145.93,145.6),(147.52,146.93),
 (148.89,148.41),(151.20,151.45),(153.45,153.76),(156.9,157.28)]
n=round(beats[-1][0]*30)
create.boundaries=[x for x,y in beats[1:-1]]
# Tiny isolated impulses during room tone, with 7 ms fades. Speech stays in place.
clicks=[(31.626,31.669),(70.392,70.45),(90.982,91.032),(96.233,96.27),(96.918,96.969),
        (147.346,147.407),(148.685,148.72),(151.154,151.242)]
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
 a*=10**(-.6/20)
 np.pad(a,((0,n*1600-len(a)),(0,0))).tofile(w/'audio.raw')
 x,y=np.array(beats).T
 clock=np.rint(np.interp(np.arange(n)/30,x,y)*30).astype(np.int32)
 assert min(np.diff(clock))>=0 and max(np.diff(clock))<=2
 clock.tofile(w/'clock.bin')
 m=dict(id=48,source=sha(src),sourcePath=str(src.relative_to(R)),voice=sha(voice),voicePath=str(voice.relative_to(R)),script=sha(script),animatic=sha(O/'people-skills-silent-draft.mp4'),frames=n+99,seconds=(n+99)/30,joins=[],cues=len(caps),timing=beats,attenuated=clicks,gainDb=-.6)
 (w/'edit.json').write_text(json.dumps(m,indent=2));print(n,len(caps),m['seconds'],flush=True)
if __name__=='__main__':
 prep()
 if 'render' in sys.argv:
  program()
  build.render(48)
 if 'verify' in sys.argv:create.verify()
