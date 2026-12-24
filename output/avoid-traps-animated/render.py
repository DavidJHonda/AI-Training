from project import *
import cv2
def compile_movie(d):
 sp.run(['sh','compile',str(d)],check=True)
def preview(i,times,cols=3,width=352):
 slug,d,src,stem=project(i)
 compile_movie(d)
 data=json.loads((d/'timeline.json').read_text())
 edits=data['source_in_out_and_position']
 def stamp(t):
  for a,b,o in edits:
   if a<=t<b:return o+t-a
  raise ValueError(t)
 frames=[]
 for t in times:
  f=np.frombuffer(sp.check_output(['./draw','800',str(stamp(t)),'1','30'],cwd=d),np.uint8).reshape(450,800,4)
  cv2.imwrite(str(d/f'check-{t}.jpg'),f,[1,95])
  frames.append(cv2.resize(f[:,:,:3],(width,width*9//16),interpolation=cv2.INTER_AREA))
 while len(frames)%cols:frames.append(frames[-1])
 cv2.imwrite('work/sheet.jpg',np.vstack([np.hstack(frames[j:j+cols]) for j in range(0,len(frames),cols)]),[1,94])
def export(i):
 slug,d,src,stem=project(i)
 compile_movie(d)
 data=json.loads((d/'timeline.json').read_text());start=data['frames']
 assert digest(src)==json.loads((d/'source.json').read_text())['sha256']
 # Two-channel narration with headroom and a consistent level across the set.
 level=sp.run([F,'-hide_banner','-i',d/'voice.wav','-af','ebur128=peak=true','-f','null','-'],text=True,capture_output=True).stderr.split('Summary:')[-1]
 import re
 loud,peak=[float(re.search(k+r':\s+(-?[\d.]+)',level)[1]) for k in ('I','Peak')]
 gain=min(-17.7-loud,-1.65-peak)+3.01
 print(slug,'master',start,'frames',gain,'gain',flush=True)
 with sp.Popen(['./draw','1920','0',str(start),'30'],cwd=d,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',d/'voice.wav',
    *[a.replace('[1:a]asetpts',f'[1:a]volume={gain:.2f}dB,asetpts') for a in course_outro.ffmpeg_args(start,1920,1080,captions=str(stem)+'.en.vtt')],
    '-c:v','libx264','-crf','18','-preset','veryfast','-threads','6','-c:a','aac','-ac','2','-b:a','224k','-disposition:s:0','0',
    '-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-metadata','title='+names[i]+' | Be Smarter Than the Tool',
    '-movflags','+faststart',str(stem)+'.mp4'],stdin=draw.stdout,check=True)
  if draw.wait():raise RuntimeError('draw failed')
 print(slug,'web',flush=True)
 sp.run([F,'-v','error','-y','-i',str(stem)+'.mp4','-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(stem)+'-720p.mp4'],check=True)
 print(slug,'complete',flush=True)
if __name__=='__main__':
 i=int(sys.argv[1])
 if len(sys.argv)>2:preview(i,list(map(float,sys.argv[2:])))
 else:export(i)
