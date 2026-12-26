from build import *
def mix(p):
 return np.frombuffer(sp.check_output([F,'-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),dtype='f')
a=mix(old);b=mix(movie)
def db(x):return round(float(20*np.log10(np.sqrt((x*x).mean())+1e-10)),2)
cues=list(rows(vtt.read_text()))
assert len(cues)==46 and 'likely' not in vtt.read_text()
assert ' '.join((cues[-2][2]+' '+cues[-1][2]).split())=='AI uses numbers to work with meaning. Those numbers help AI recognize similarities and differences.'
assert all(0<=s<e<=c for (s,e,_),(c,_,_) in zip(cues,cues[1:]))
assert abs(cues[21][0]-cues[20][1]-.46)<.001
info=dict(id=21,frames=5660,seconds=5660/30,sha256=sha(movie),master=sha(master),prior=sha(old),source=data['source'],captions=sha(vtt),cues=len(cues),cuts=edits,pauses=[],crossfadeMs=[18,16],outro=course_outro.plan(5561))
for p,width in [(master,1920),(movie,1280)]:
 with av.open(str(p)) as c:
  v=c.streams.video[0];v.thread_count=4
  assert v.frames==5660 and v.average_rate==30 and v.width==width and v.height==width*9//16
  assert abs(c.duration/1e6-5660/30)<.05
  assert c.streams.subtitles[0].metadata['language']=='eng'
  for n,fr in enumerate(c.decode(v)):assert abs(fr.time-n/30)<.0001
  assert n+1==5660
 text=sp.check_output([F,'-v','error','-i',str(p),'-map','0:s','-f','webvtt','-']).decode()
 actual=list(rows(re.sub(r'(?<![:\d])(\d\d:\d\d\.\d\d\d)',r'00:\1',text)))
 assert len(actual)==len(cues)
 for (s,e,line),(u,v,t) in zip(actual,cues):assert abs(s-u)<.002 and abs(e-v)<.002 and line.split()==t.split()
delta=back-first
corr=[]
for i,j,skip in [(0,first-blend-500,0),(back+500,hold-500,delta),(hold+120000+500,188*48000,delta+120000)]:
 corr.append(float(np.corrcoef(a[i:j],b[i-skip:j-skip])[0,1]))
join=hold-delta
p=np.linspace(0,1,blend)
ref=a[first-blend:first]*(1-p)+a[back-blend:back]*p
info.update(audioCorrelation=corr,pauseJoinRMSdB=db(b[join-1200:join+1200]),openingBlendCorrelation=float(np.corrcoef(ref,b[first-blend:first])[0,1]),silencePeak=float(abs(b[-144000:]).max()))
print(info,flush=True)
assert min(corr)>.99 and info['openingBlendCorrelation']>.99 and info['pauseJoinRMSdB']< -54 and info['silencePeak']<.0001
ts=[1.2,87,89.5,95.8,99,103,113,119,133,136,145,149.5,159,175.5,182.4,188]
sheet=Image.new('RGB',(4*355,4*200))
for j,t in enumerate(ts):
 img=grab(movie,t)
 sheet.paste(img.resize((355,200)),((j%4)*355,(j//4)*200))
sheet.save(here/'review.jpg',quality=92)
(here/'manifest.json').write_text(json.dumps(info,indent=2)+'\n')
