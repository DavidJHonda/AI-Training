from build import *
def mix(p):
 return np.frombuffer(sp.check_output([F,'-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),dtype='f')
a=mix(old);b=mix(movie)
def db(x):return round(float(20*np.log10(np.sqrt((x*x).mean())+1e-10)),2)
cues=list(rows(vtt.read_text()))
assert len(cues)==45 and 'likely' not in vtt.read_text()
assert ' '.join((cues[-2][2]+' '+cues[-1][2]).split())=='AI uses numbers to work with meaning. Those numbers help AI recognize similarities and differences.'
assert all(0<=s<e<=c for (s,e,_),(c,_,_) in zip(cues,cues[1:]))
assert abs(cues[21][0]-cues[20][1]-.46)<.001
assert cues[0][2].startswith('AI converts') and 'comparison table' not in vtt.read_text()
info=dict(id=21,frames=5482,seconds=5482/30,sha256=sha(movie),master=sha(master),prior=sha(prior),audioSource=sha(old),source=data['source'],captions=sha(vtt),cues=len(cues),cuts=edits,pauses=[],crossfadeMs=[16,20],outro=course_outro.plan(5383))
for p,width in [(master,1920),(movie,1280)]:
 with av.open(str(p)) as c:
  v=c.streams.video[0];v.thread_count=4
  assert v.frames==5482 and v.average_rate==30 and v.width==width and v.height==width*9//16
  assert abs(c.duration/1e6-5482/30)<.05
  assert c.streams.subtitles[0].metadata['language']=='eng'
  for n,fr in enumerate(c.decode(v)):assert abs(fr.time-n/30)<.0001
  assert n+1==5482
 text=sp.check_output([F,'-v','error','-i',str(p),'-map','0:s','-f','webvtt','-']).decode()
 actual=list(rows(re.sub(r'(?<![:\d])(\d\d:\d\d\.\d\d\d)',r'00:\1',text)))
 assert len(actual)==len(cues)
 for (s,e,line),(u,v,t) in zip(actual,cues):assert abs(s-u)<.002 and abs(e-v)<.002 and line.split()==t.split()
corr=[]
for i,j,skip in [(97500,hold-900,first),(hold+120000+900,cut-900,first+120000),(resume+900,188*48000,first+120000+resume-cut)]:
 corr.append(float(np.corrcoef(a[i:j],b[i-skip:j-skip])[0,1]))
levels=[db(b[j-1200:j+1200]) for j in (hold-first,cut-first-120000)]
info.update(audioCorrelation=corr,joinRMSdB=levels,silencePeak=float(abs(b[-144000:]).max()))
print(info,flush=True)
assert min(corr)>.99 and max(levels)<-54 and info['silencePeak']<.0001
ts=[0,3,87,97,110,115.1,116,117.45,117.5,119,120.7,122,126,141,176,181]
sheet=Image.new('RGB',(4*355,4*200))
for j,t in enumerate(ts):
 img=grab(movie,t)
 sheet.paste(img.resize((355,200)),((j%4)*355,(j//4)*200))
sheet.save(here/'review.jpg',quality=92)
(here/'manifest.json').write_text(json.dumps(info,indent=2)+'\n')
