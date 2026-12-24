from gaps import *
import json,subprocess as sp,imageio_ffmpeg
from pathlib import Path
r=48000
# narration-only audition. Original MP4 audio decoded once to 48 kHz PCM.
cuts=[
 (3,0,5.91,0,'Everyday chat'),
 (2,8.68,11.73,0,'When chat needs help'),
 (1,14.52,30.50,0,'Two tasks and app availability'),
 (1,43.72,50.19,0,'Thinking and human thought'),
 (0,81.61,106.95,0,'Less and more Thinking, checklist, coding and planning'),
 (3,44.94,47.75,0,'Video project'),
 (1,71.28,87.13,0,'Project request and constraints'),
 (3,62.33,64.54,.48,'This is a task for Thinking'),
 (1,115.53,120.76,.20,'Research'),
 (3,86.34,89.27,.16,'Quick lookup'),
 (1,121.08,127.97,0,'Drive time from Dallas'),
 (3,96.66,129.36,.57,'Physics report and source question'),
 (3,131.80,142.11,.58,'Open the sources'),
 (3,150.63,155.74,0,'Closing')]
def build():
 a={i:sf.read(f'raw{i}.wav')[0] for i in (1,2,3)}
 a[0]=sf.read('../../work-with-ai-animated/when-you-need-more/voice.wav')[0]
 x=[];spans=[];p=0
 for i,l,h,extra,t in cuts:
  y=a[i][round(l*r):round(h*r)].copy()
  x10=y[:len(y)//480*480].reshape(-1,480)
  energy=np.mean(x10*x10,axis=1)
  gain=min(2.2,max(-1.0,-18.8-10*np.log10(np.mean(energy[energy>1e-4]))))
  y*=10**((gain-1.4)/20)
  fade=np.linspace(0,1,800);y[:800]*=fade;y[-800:]*=fade[::-1]
  assert np.max(abs(y))<.91
  x.extend([y,np.zeros(round(extra*r))])
  print(f'{p:.2f} {t} {i} {l}–{h}')
  spans.append(dict(take=i,start=l,end=h,output=round(p,3),until=round(p+h-l,3),pause=extra,gain_db=round(gain-1.4,3),topic=t));p+=h-l+extra
 y=np.concatenate(x)
 print(len(y)/r,np.max(abs(y)))
 sf.write('Thinking-and-Research.wav',y,r,subtype='PCM_24')
 sp.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-i','Thinking-and-Research.wav','-c:a','libmp3lame','-q:a','2','Thinking-and-Research.mp3'],check=True)
 Path('edit.json').write_text(json.dumps(spans,indent=1))
if __name__=='__main__':build()
