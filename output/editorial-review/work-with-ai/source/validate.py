from build import *
from io import BytesIO
from PIL import Image
import base64
def records(h):
 return json.loads(h.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films']
f=records((S/'tracker-next.html').read_text())
assert len(f)==53 and f[:7]==films[:7] and f[16:]==films[16:]
stats=json.loads((W/'checks/manifest.json').read_text())
assert len(stats)==9 and sum(o['captions'] for o in stats)==422
for o in stats:
 i=o['id'];m=f[i-1]
 assert o['sha256']==sha(dest(i)) and o['source_sha256']==sha(source(i))
 assert m['vtt']==dest(i).with_suffix('.en.vtt').read_text()
 assert (W.parent/m['src']).resolve()==dest(i)
 assert max(t for t,l in m['jumps'])<o['seconds']
 assert o['cuts']==[list(l) for l in cuts[i]]
 inside=sp.check_output([F,'-v','error','-i',str(dest(i)),'-map','0:s','-f','webvtt','-']).decode()
 parse=lambda x:np.array([[clock(i if i.count(':')==2 else '00:'+i) for i in line.split(' --> ')] for line in x.splitlines() if '-->' in line])
 times=parse(inside)
 assert np.abs(times-parse(m['vtt'])).max()<.002
 assert times[-1,1]<o['seconds'] and np.min(times[:,1]-times[:,0])>.25
 print(i,m['title'],round(o['seconds'],2),o['captions'],len(m['jumps']))
print('Unchanged other lessons. Verified outputs, captions and scene timestamps.')
im=Image.open(W/'checks/seams.jpg')
m=Image.new('RGB',(896,63*((im.height//113+1)//2)))
for j in range(im.height//113):
 for k in range(4):
  x=200*(k+1);m.paste(im.crop((x,j*113,x+200,j*113+113)).resize((112,63)),(j%2*448+k*112,j//2*63))
m.save(W/'checks/transitions.jpg',quality=86)
