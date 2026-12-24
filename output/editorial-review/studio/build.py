from plan import *
import textwrap, fractions
def draw(i,t,n=1,w=1280,rate=30):
 return sp.Popen([str(S/('draw'+str(section(i)))),str(w),str(t),str(n),str(rate),str(i)],cwd=S,stdout=sp.PIPE)
def section(i):return max(x for x in [17,27,35,44,52] if i>=x)
def preview(i,t):
 p=draw(i,t);raw=p.communicate()[0];assert p.returncode==0
 return Image.frombytes('RGB',(1280,720),raw,'raw','BGRX')
def compile(n):
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-I',str(R/'output/work-with-ai-animated'),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','-DSECTION='+str(n),'draw.cpp','-o','draw'+str(n)],check=True,cwd=S)
def caption(i):
 if i in custom:return custom[i]()
 rr=list(rows(films[i]['vtt']))
 keep=[];text=' '.join(w.replace('\n',' ') for a,b,w in rr);r=list(text);pos=0
 intervals=[]
 for a,b,p in cuts.get(i,[]):
  j=text.index(p,pos);pos=j+len(p);intervals.append((j,pos,a,b))
  r[j:pos]=' '*len(p)
 pos=0
 for a,b,w in rr:
  old=w.replace('\n',' ');end=pos+len(old);s=''.join(r[pos:end]).strip();s=' '.join(s.split())
  before=pos;pos=end+1
  if not s:continue
  for j,k,u,v in intervals:
   if before<=j<end and k>=end:b=u
   if before<k<=end and j<=before:a=v
   if before<=j and end>=k and text[j-2:j]=='. ' and s.endswith('?')==False:pass
  for t,d in pauses.get(i,[]):
   if a<t<b and d>.25:
    if t-a<b-t:a=t+.002
    else:b=t-.002
  a,b=mapped(i,a),mapped(i,b)
  if s!=old:
   if (not keep or keep[-1][2][-1] in '.?!'):s=s[0].upper()+s[1:]
   w=textwrap.fill(s,42,break_long_words=False,break_on_hyphens=False)
  if i==33 and w.startswith("you tell your"):w="Y"+w[1:]
  w=overrides.get((i,w),w)
  if b-a<.08:raise ValueError((i,a,b,w))
  keep.append([a,b,w])
 if i==38:
  j=next(j for j,r in enumerate(keep) if r[2]=='First,')
  keep[j:j+2]=[[keep[j][0],keep[j+1][1],"First, the assignment, solve cybersecurity\nchallenges inside"]]
 if i==39:
  t=mapped(i,139.56)-2.6
  keep.append([t+.07,t+2.45,'[Phone] Tomato soup, six dollars.'])
  keep.sort()
 if i==47:
  k=next(k for k,row in enumerate(keep) if 'harm them?' in row[2])
  keep[k][2]='play if continued gambling could harm them?'
  keep[k+1][0]=mapped(i,96.23)
  keep[k+1][2]='The New York Times investigated how the\ncompany navigated these exact choices.'
  keep[k+1][1]=mapped(i,100.78)
  keep.insert(k+2,[mapped(i,100.78),mapped(i,102.2),'Targeted promotions.'])
 if i==49:
  t=mapped(i,175.95)-224/30
  keep.extend([[t+.08,t+1.03,'[Three knocks]'],[t+1.03,t+3.53,'[School radio] Who’s knocking in an\nempty theater?'],[t+3.53,t+7.2,'Midnight Mystery. Friday at seven.\nSchool auditorium.']])
  keep.sort()
 if i==52:
  keep[-1][2]='deploy a very specific troubleshooting\nprotocol.'
  keep[-1][1]=mapped(i,246.42)
  keep.extend([[mapped(i,247.045),mapped(i,248.2),'Simply add more sauce.'],[0,2.7,'[On screen] Seven completely false\nexplanations of AI.'],[mapped(i,259.43)-5.44,mapped(i,259.43)-1.95,'[On screen] Back to the Layers quiz.\nCan you correct all seven claims?']])
  keep.append([mapped(i,212.32)-1.06,mapped(i,212.32)+.16,'[On screen] Claude'])
  keep.sort()
 if i==53:
  m=mapped(i,223.8)
  keep.extend([[m-5.14,m-.1,'[On screen] Tails no longer told officials\nhow many rats were gone.'],[mapped(i,255.12),mapped(i,260.63),'[On screen] If students spend twice as much\ntime with an AI tutor,'],[mapped(i,260.63),mapped(i,264.27),'does that mean they’ve learned twice as\nmuch?'],[mapped(i,264.3)-5.44,mapped(i,264.3)-.07,'What can they solve on their own?']])
  keep.sort()
 from captions import adjust
 return adjust(i,keep)
def vtt(i):
 lines=['WEBVTT'];prev=0
 for a,b,w in caption(i):
  assert a>=prev-.001 and b>a,(i,a,b,w,prev)
  lines.append(stamp(a)+' --> '+stamp(b)+'\n'+w);prev=b
 return '\n\n'.join(lines)+'\n'
def mix(i):
 x=track(i);parts=[];k=0
 for a,b,d in changes(i):
  assert a>=k,(a,b,d,k)
  seg=x[k:a].copy();r=min(len(seg),300)
  if r:seg[-r:]*=np.linspace(1,0,r)[:,None]
  parts.append(seg)
  if d:parts.append(np.zeros((d,2),np.float32))
  k=b;x[k:k+300]*=np.linspace(0,1,300)[:,None]
 parts.append(x[k:])
 y=np.concatenate(parts)
 if i in (39,49,52,53) and (S/f'fx{i}.py').exists():
  __import__('fx'+str(i)).add(y)
 return y
def render(i):
 t0=time.time()
 vttfile=dst(i).with_suffix('.en.vtt');vt=vtt(i)
 assert src(i).with_suffix('.en.vtt').read_text().strip()==films[i]['vtt'].strip()
 ip=av.open(str(src(i)));v=ip.streams.video[0];v.thread_count=3
 nsrc=v.frames;count=outputclock(i,nsrc);video=S/f'silent{i}.mp4'
 out=av.open(str(video),'w');enc=out.add_stream('libx264',rate=30)
 enc.width=1280;enc.height=720;enc.pix_fmt='yuv420p';enc.options={'crf':'16','preset':'veryfast','threads':'4','g':'90','bf':'2'}
 spp=dict(spans(i));z=-1;proc=None;dropped={};dup={}
 for a,b,d in transitions(i):
  if b:dropped.update({a+j:True for j in range(b)})
  if d:dup[a]=d
 if i in (46,51,52,53):
  outro=av.VideoFrame.from_image(grab(dst(17),json.loads((S/'qa17.json').read_text())['seconds']-.55)).reformat(format='yuv420p')
  ready=outro.to_ndarray()
 idx=0
 for n,fr in enumerate(ip.decode(v)):
  if n in spp:
   assert n>=z;z=spp[n];st=n
   proc=draw(i,n/30,(z-n+1)//2,1280,15)
  if n<z:
   if (n-st)%2==0:
    raw=proc.stdout.read(1280*720*4)
    active=av.VideoFrame.from_ndarray(np.frombuffer(raw,'uint8').reshape(720,1280,4),format='bgra').reformat(format='yuv420p')
   fr=active
   if n==z-1:assert proc.wait()==0
  if n in dropped:
   if n in dup:dup[n+1]=dup.get(n+1,0)+dup.pop(n)
   continue
  for j in range(1+dup.get(n,0)):
   if i in (46,51,52,53) and idx>=count-100:
    if idx>=count-90:fr=outro
    else:
     if idx==count-100:last=fr.to_ndarray()
     ratio=(idx-count+101)/11
     fr=av.VideoFrame.from_ndarray((last*(1-ratio)+ready*ratio).astype('uint8'),format='yuv420p')
   fr.pts=idx;fr.time_base=fractions.Fraction(1,30);fr.pict_type=0
   for pack in enc.encode(fr):out.mux(pack)
   idx+=1
 assert idx==count,(idx,count)
 for pack in enc.encode():out.mux(pack)
 out.close();ip.close()
 vttfile.write_text(vt)
 args=[F,'-y','-v','error','-i',str(video)]
 if changes(i) or (S/f'fx{i}.py').exists():
  data=mix(i)[:count*1600].tobytes();args+=['-f','f32le','-ar','48000','-ac','2','-i','-'];aopts=['-c:a','aac','-b:a','192k']
 else:
  data=None;args+=['-i',str(src(i))];aopts=['-c:a','copy']
 sp.run(args+['-i',str(vttfile),*aopts,'-map','0:v:0','-map','1:a:0','-map','2:s:0','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-metadata:s:a:0','language=eng','-c:v','copy','-metadata','title='+films[i]['title']+' | Be Smarter Than the Tool','-movflags','+faststart',str(dst(i))],input=data,check=True)
 video.unlink()
 print(i,count,round(time.time()-t0,2),flush=True)
def qa(i):
 with av.open(str(dst(i))) as c,av.open(str(src(i))) as old:
  v=c.streams.video[0];v.thread_count=3
  assert v.average_rate==30 and v.frames==outputclock(i,old.streams.video[0].frames) and (v.width,v.height)==(1280,720)
  for n,fr in enumerate(c.decode(v)):assert abs(fr.time-n/30)<.0001
  assert n+1==v.frames
  duration=v.frames/30
  assert c.streams.subtitles[0].metadata['language']=='eng'
  text=sp.check_output([F,'-v','error','-i',str(dst(i)),'-map','0:s','-f','webvtt','-']).decode()
  assert dst(i).with_suffix('.en.vtt').read_text()==vtt(i)
  pairs=list(rows(re.sub(r'(?<![:\d])(\d\d:\d\d\.\d\d\d)',r'00:\1',text)))
  expected=list(rows(vtt(i)))
  assert len(pairs)==len(expected)
  for (a,b,w),(x,y,s) in zip(pairs,expected):
   assert max(abs(a-x),abs(b-y))<.003 and ' '.join(w.split())==' '.join(s.split()),(i,w,s)
  assert pairs[-1][1]<=duration-2.98,(i,pairs[-1],duration)
  y=mix(i)[:,0];x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(dst(i)),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32)[::2]
  m=min(len(x),len(y));corr=float(np.dot(x[:m],y[:m])/(np.linalg.norm(x[:m])*np.linalg.norm(y[:m])))
  assert corr>.98 and abs(len(x)/48000-duration)<.06 and max(abs(x[-110000:]))<.002,(i,corr,len(x)/48000,duration)
  info=dict(id=i,frames=v.frames,seconds=duration,cues=len(pairs),correlation=corr,sha256=sha(dst(i)),source=sha(src(i)),captions=sha(dst(i).with_suffix('.en.vtt')),cuts=cuts.get(i,[]),pauses=pauses.get(i,[]),scenes=scenes[i])
  (S/f'qa{i}.json').write_text(json.dumps(info,indent=2))
  print('verified',i,len(pairs),round(corr,4),flush=True)
if __name__=='__main__':
 for arg in sys.argv[1:]:
  if arg.startswith('c'):compile(int(arg[1:]))
  elif arg.startswith('q'):qa(int(arg[1:]))
  else:render(int(arg));qa(int(arg))
