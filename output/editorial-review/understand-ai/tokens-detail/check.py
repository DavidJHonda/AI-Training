from build import *
def mix(p):
 return np.frombuffer(sp.check_output([F,'-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),dtype='f')
a=mix(old);b=mix(movie)
def db(x):return round(float(20*np.log10(np.sqrt((x*x).mean())+1e-10)),2)
cues=list(rows(vtt.read_text()))
assert len(cues)==44 and not re.search(r'basketball|address|website|compound',vtt.read_text(),re.I)
assert ' '.join((cues[-2][2]+' '+cues[-1][2]).split())=='Words become numbers. That lets AI work with your language using math.'
assert all(0<=s<e<=c for (s,e,_),(c,_,_) in zip(cues,cues[1:]))
info=dict(id=20,frames=5210,seconds=5210/30,sha256=sha(movie),master=sha(master),prior=sha(old),source=data['source'],captions=sha(vtt),cues=len(cues),cuts=edits,pauses=[],crossfadeMs=20,outro=course_outro.plan(5111))
for p,width in [(master,1920),(movie,1280)]:
 with av.open(str(p)) as c:
  v=c.streams.video[0];v.thread_count=4
  assert v.frames==5210 and v.average_rate==30 and v.width==width and v.height==width*9//16
  assert abs(c.duration/1e6-5210/30)<.05
  assert c.streams.subtitles[0].metadata['language']=='eng'
  for n,fr in enumerate(c.decode(v)):assert abs(fr.time-n/30)<.0001
  assert n+1==5210
 text=sp.check_output([F,'-v','error','-i',str(p),'-map','0:s','-f','webvtt','-']).decode()
 actual=list(rows(re.sub(r'(?<![:\d])(\d\d:\d\d\.\d\d\d)',r'00:\1',text)))
 assert len(actual)==len(cues)
 for (s,e,line),(u,v,t) in zip(actual,cues):assert abs(s-u)<.002 and abs(e-v)<.002 and line.split()==t.split()
corr=[];levels=[]
for lo,hi in zip([0]+[j for i,j in cuts],[i for i,j in cuts]+[5760]):
 start=round(now(lo/30)*48000)+1600
 x=a[lo*1600+1600:hi*1600-1600]
 corr.append(float(np.corrcoef(x,b[start:start+len(x)])[0,1]))
for t,_,_ in edits:
 join=round(now(t)*48000)
 levels.append(db(b[join-1200:join+1200]))
info.update(audioCorrelation=corr,joinRMSdB=levels,silencePeak=float(abs(b[-144000:]).max()))
print(info,flush=True)
assert min(corr)>.99 and max(levels)<-54 and info['silencePeak']<.0001
ts=[77.9,78.1,78.5,81,87.3,87.5,88,90,111.6,111.7,112,123.6,163.45,166.6,170,173.5]
sheet=Image.new('RGB',(4*355,4*200))
for j,t in enumerate(ts):
 img=grab(movie,t)
 sheet.paste(img.resize((355,200)),((j%4)*355,(j//4)*200))
sheet.save(here/'review.jpg',quality=92)
(here/'manifest.json').write_text(json.dumps(info,indent=2)+'\n')
