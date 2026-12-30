"""Render edited shots from source. Copy all H.264 packets outside the affected
keyframe intervals and remux the installed narration and subtitles unchanged."""
from scenes import *
import av, imageio_ffmpeg, json, hashlib, time
F=imageio_ffmpeg.get_ffmpeg_exe()
def live(i):return ROOT/'course-assets'/names[i]/(names[i]+'.mp4')
def section(i):return E/('start-smarter' if i<8 else 'work-with-ai' if i<17 else 'understand-ai')
def prior(i):
 d=section(i)/('footer' if i in (4,21) else 'numbers')
 installed=live(i)
 assert (d/installed.name).read_bytes()==installed.read_bytes()
 return d/(names[i]+'-master-1080p.mp4')
def bounds(i,path):
 with av.open(str(path)) as c:
  v=c.streams.video[0];assert v.average_rate==30
  keys=[j for j,p in enumerate(c.demux(v)) if p.is_keyframe]
  return max(k for k in keys if k<=spans[i][0]*30),min(k for k in keys if k>=spans[i][1]*30)
def ff(*args):sp.run([F,'-nostdin','-loglevel','error','-y',*map(str,args)],check=True)
def splice(i,ref,patch,a,b):
 w=W/str(i);raw=w/('v-'+ref.name);out=OUT/ref.name
 with av.open(str(ref)) as c,av.open(str(patch)) as pc,av.open(str(raw),'w') as sink:
  vs=c.streams.video[0];ps=pc.streams.video[0]
  assert ps.frames==b-a and ps.time_base==vs.time_base
  assert vs.codec_context.extradata==ps.codec_context.extradata,(vs.codec_context.extradata.hex(),ps.codec_context.extradata.hex())
  dst=sink.add_stream_from_template(vs)
  it=iter(pc.demux(ps));period=int(1/vs.time_base/30)
  for j,p in enumerate(c.demux(vs)):
   if not p.size:continue
   if a<=j<b:
    r=next(it);r.pts+=a*period;r.dts+=a*period
    assert r.dts==p.dts and r.duration==p.duration
    p=r
   p.stream=dst;sink.mux(p)
 ff('-i',raw,'-i',live(i),'-map','0:v:0','-map','1:a:0','-map','1:s:0','-map_metadata','1','-c','copy','-disposition:s:0','0','-movflags','+faststart',w/out.name)
 (w/out.name).replace(out)
def render(i):
 print('Preparing',i,flush=True)
 w=W/str(i);v=live(i);m=prior(i)
 a,b=bounds(i,v);c,d=bounds(i,m);x=min(a,c);y=max(b,d)
 print(i,'web',a,b,'master',c,d,flush=True)
 p=prepare(i);args,kw=command(i,p,x,y-x,1920)
 codec=['-r','30','-c:v','libx264','-preset','veryfast','-threads','4','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']
 allframes=w/'patch.mp4';web=w/'web.mp4'
 with sp.Popen(args,**kw,stdout=sp.PIPE) as draw:
  sp.run([F,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-filter_threads','2','-vf','format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',*codec,'-crf','17',str(allframes)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 def trim(a,b):return f'trim=start_frame={a-x}:end_frame={b-x},setpts=PTS-STARTPTS'
 if (c,d)==(x,y):master=allframes
 else:
  master=w/'master.mp4'
  ff('-i',allframes,'-vf',trim(c,d),*codec,'-crf','17',master)
 splice(i,m,master,c,d)
 ff('-i',allframes,'-vf',trim(a,b)+',scale=1280:720:flags=lanczos',*codec,'-crf','18',web)
 splice(i,v,web,a,b)
 shutil.copyfile(v.with_suffix('.en.vtt'),OUT/v.with_suffix('.en.vtt').name)
 print(i,'ready',flush=True)
if __name__=='__main__':render(int(sys.argv[1]))
