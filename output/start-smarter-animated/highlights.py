from project import *
from prepare import stamp
# In/out points for the review reel only, rounded to 30 fps in speech gaps.
clips=[(2,34.54,76.5,'The Chinese Room'),(2,118.76,125.94,'You and AI'),(1,95.78,142.93,'Two ways to cook'),(3,14.68,45.13,'Two coworkers'),(3,135.09,145.88,'A question from a classmate')]
def sec(t):
 h,m,s=t.split(':');return 3600*int(h)+60*int(m)+float(s)
args=[];filters=[];streams=[];offset=0
vtt='WEBVTT\n\n'
for k,(i,start,stop,title) in enumerate(clips):
 stem=project(i)[3]
 f=Path(str(stem)+'.mp4')
 a,b=round(start*30)/30,round(stop*30)/30
 print(title,stamp(offset),round(b-a,2))
 args+=['-ss',str(a),'-t',str(b-a),'-i',f]
 for block in f.with_suffix('.en.vtt').read_text().strip().split('\n\n')[1:]:
  times,words=block.split('\n',1)
  l,r=map(sec,times.split(' --> '))
  if r<a or l>=b:continue
  if l<a:
   if k==0:words='There is a famous way\nto picture this problem.'
   elif k==2:words='This graphic uses a cooking'
   elif k==3:words='Fast forward a few years.'
   else:continue
  if min(r,b)-max(l,a)<.25:continue
  vtt+=stamp(max(a,l)-a+offset)+' --> '+stamp(min(b-.04,r)-a+offset)+'\n'+words+'\n\n'
 filters+= [f'[{k}:v]scale=1280:720:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[v{k}]',f'[{k}:a]atrim=end_sample={round((b-a)*48000)},asetpts=PTS-STARTPTS[a{k}]']
 streams+=[f'[v{k}][a{k}]'];offset+=b-a
filters+=[''.join(streams)+f'concat=n={len(clips)}:v=1:a=1[video][audio]']
dest=Path('Start-Smarter-Revised-Scenes.mp4')
cap=dest.with_suffix('.en.vtt')
cap.write_text(vtt.strip()+'\n')
sp.run([F,'-v','error','-y',*args,'-i',cap,'-filter_complex',';'.join(filters),'-map','[video]','-map','[audio]','-map','5:s','-c:v','libx264','-preset','veryfast','-threads','6','-crf','20','-c:a','aac','-b:a','192k','-c:s','mov_text','-disposition:s:0','0','-metadata:s:s:0','language=eng','-metadata','title=Start Smarter | Revised scenes','-movflags','+faststart',dest],check=True)
import cv2
c=cv2.VideoCapture(str(dest))
n=0
while c.grab():n+=1
print(n,round(offset*30))
assert n==round(offset*30) and grab(dest,'-map','0:s','-f','webvtt').count(b'-->')==vtt.count('-->')
