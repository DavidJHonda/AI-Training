from build import *
def mix(p):
 return np.frombuffer(sp.check_output([F,'-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),dtype='f')
a=mix(old);b=mix(movie)
join=cut*1600
def db(x):return round(float(20*np.log10(np.sqrt((x*x).mean())+1e-10)),2)
cues=list(rows(vtt.read_text()))
assert len(cues)==34 and not re.search(r'Pascal|Fermat|1654|letters about',vtt.read_text())
assert cues[5][2].endswith('next.') and cues[6][2].startswith('To see how')
assert cues[-1][1]==136
info=dict(id=18,frames=4221,seconds=140.7,sha256=sha(movie),master=sha(master),prior=sha(old),source=data['source'],captions=sha(vtt),cues=len(cues),cuts=[[22.3,44.1,'History of probability']],pauses=[],crossfadeMs=20,outro=course_outro.plan(4122))
for p,width in [(master,1920),(movie,1280)]:
 with av.open(str(p)) as c:
  v=c.streams.video[0];v.thread_count=4
  assert v.frames==4221 and v.average_rate==30 and v.width==width and v.height==width*9//16
  assert abs(c.duration/1e6-140.7)<.05
  assert c.streams.subtitles[0].metadata['language']=='eng'
  if width==1280:
   for n,fr in enumerate(c.decode(v)):assert abs(fr.time-n/30)<.0001
   assert n+1==4221
 text=sp.check_output([F,'-v','error','-i',str(p),'-map','0:s','-f','webvtt','-']).decode()
 actual=list(rows(re.sub(r'(?<![:\d])(\d\d:\d\d\.\d\d\d)',r'00:\1',text)))
 assert len(actual)==len(cues)
 for (s,e,line),(u,v,t) in zip(actual,cues):assert abs(s-u)<.002 and abs(e-v)<.002 and line.split()==t.split()
c1=np.corrcoef(a[:join-1000],b[:join-1000])[0,1]
c2=np.corrcoef(a[back*1600+1000:158*48000],b[join+1000:158*48000-skip*1600])[0,1]
info.update(audioCorrelation=[float(c1),float(c2)],joinRMSdB=db(b[join-1200:join+1200]),silencePeak=float(abs(b[-144000:]).max()))
print(info,flush=True)
assert min(c1,c2)>.99 and info['joinRMSdB']<-54 and info['silencePeak']<.0001
ts=[19.8,22.1,22.3,22.5,25,33,41,55,77,95,122.4,128,131.3,134,137.2,140.5]
sheet=Image.new('RGB',(4*355,4*200))
for j,t in enumerate(ts):
 img=grab(movie,t)
 sheet.paste(img.resize((355,200)),((j%4)*355,(j//4)*200))
sheet.save(here/'review.jpg',quality=92)
(here/'manifest.json').write_text(json.dumps(info,indent=2)+'\n')
