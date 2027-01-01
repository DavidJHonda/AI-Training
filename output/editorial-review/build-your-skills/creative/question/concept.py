from revise import *
d=w.parent/'flight';d.mkdir(exist_ok=True)
s=(w/'story.h').read_text()
s=s[:s.index('void wall(){')]+(O/'plane.h').read_text()+s[s.index('void artTools()'):]
(d/'story.h').write_text(s)
for f in ['bar.png','clock.bin']:shutil.copyfile(w/f,d/f)
make.w=d
make.compile_scene()
make.preview([5,7.8,8.65,9.43,9.70,10.13,10.55,11.14,11.7,12.12,12.56,13.1,14.8,16,18.95])
if 'render' in sys.argv:
 with sp.Popen(['./draw','1280','0','595','30'],cwd=d,stdout=sp.PIPE) as draw:
  sp.run([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-i',src,'-t','19.833333','-map','0:v','-map','1:a','-map','1:s','-c:a','copy','-c:s','copy','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','veryfast','-threads','4','-movflags','+faststart',O/'paper-plane.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
