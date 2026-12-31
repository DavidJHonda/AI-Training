from revise import *
p=w/'demo'
code=(O/'demo.h').read_text()+(O/'scene37.h').read_text()
compile_scene(code,p)
clk=np.fromfile(orig/'clock.bin',np.int32)
clk[989:1261]=np.minimum(np.arange(989,1261),1105)
x=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
a,b=3132,3285
cut(x,a,b).tofile(p/'audio.raw')
np.r_[clk[:a],clk[b:]].tofile(p/'clock.bin')
if 'draw' not in sys.argv:sys.exit(0)
for n,start,end in [('enter',282,1262),('race',2369,3284)]:
 voice=x[start*1600:end*1600].copy() if n=='enter' else cut(x,a,b)[start*1600:end*1600].copy()
 voice[:720]*=np.linspace(0,1,720)[:,None];voice[-720:]*=np.linspace(1,0,720)[:,None];voice.tofile(p/'voice.raw')
 subs=['WEBVTT']
 for s,t,words in rows(src.with_suffix('.en.vtt')):
  if s>=104.4 and s<109.5:continue
  if s>=109.5:s-=5.1;t-=5.1
  if words.startswith('Three main concepts'):words=words.split(' First')[0]
  if t<=start/30+.02 or s>=end/30:continue
  subs.append(stamp(max(0,s-start/30))+' --> '+stamp(min(t,end/30)-start/30)+'\n'+words)
 (p/'test.vtt').write_text('\n\n'.join(subs)+'\n')
 with sp.Popen(['./draw','1280',str(start/30),str(end-start),'30'],stdout=sp.PIPE,cwd=p) as draw:
  sp.run([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',p/'voice.raw','-i',p/'test.vtt','-map','0','-map','1','-map','2','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-c:a','aac','-b:a','224k','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart',O/(n+'.mp4')],stdin=draw.stdout,check=True)
  assert draw.wait()==0
