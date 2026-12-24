from project import *
import textwrap
# Editorial sampler only, never a replacement for any lesson.
segments=[[47.43,59.46],[115.02,123.82],[25.48,40.42],[140.93,158.04],[128.8,139.45],[47,56.16],[35,42.15],[217.36,226.54],[141.31,151.97]]
def stamp(t):
 ms=round(t*1000)
 return f'00:{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}'
def build():
 vtt='WEBVTT\n\n';offset=0;inputs=[];filters=[];tracks=''
 for i,(a,b) in enumerate(segments):
  slug,d,src,stem=project(i)
  mov=Path(str(stem)+'-720p.mp4')
  start=round(a*30);a=start/30
  n=round(b*30)-start
  dur=n/30
  inputs+=['-ss',str(a),'-t',str(dur+.12),'-i',str(mov)]
  for u,v,s in cues(mov.with_suffix('.en.vtt')):
   if min(v,b)-max(u,a)<.45:continue
   if i in (0,1,5,8):s=s.split({0:" The future of",1:" You can't control",5:" The rat hunters",8:" The biggest"}[i])[0]
   cue=textwrap.fill(s,42)
   vtt+=stamp(offset/30+max(0,u-a))+' --> '+stamp(offset/30+min(v-a,dur-.01))+'\n'+cue+'\n\n'
  pad=.3
  cut=[0,18,3,6,20,6,18,0,12][i]
  freeze={1:15,3:16,8:22}.get(i,0)
  filters+= [f'[{i}:v]fps=30,trim=start_frame={cut}:end_frame={n-freeze},setpts=PTS-STARTPTS,tpad=start_mode=clone:start={cut}:stop_mode=clone:stop={9+freeze},setpts=N/(30*TB)[v{i}]',f'[{i}:a]atrim=end={dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.019,afade=t=out:st={dur-.023}:d=.023,apad,atrim=end={dur+pad}[a{i}]']
  tracks+=f'[v{i}][a{i}]'
  offset+=n+9
 filters+=[tracks+f'concat=n=9:v=1:a=1[vconcat][outa];[vconcat]fps=30,tpad=stop_mode=clone:stop=6,trim=end_frame={offset}[outv]']
 sub='Navigate-the-Future-Preview.en.vtt';Path(sub).write_text(vtt.rstrip()+'\n')
 temp='work/preview.mp4'
 sp.run([F,'-loglevel','error','-y','-threads','2',*inputs,'-filter_complex',';'.join(filters).replace('d=.023','d=0.023'),'-map','[outv]','-map','[outa]','-c:v','libx264','-preset','veryfast','-crf','16','-threads','4','-c:a','alac',temp],check=True)
 sp.run([F,'-loglevel','error','-y','-i',temp,'-i',temp,*course_outro.ffmpeg_args(offset,1280,720,captions=sub),'-c:v','libx264','-preset','veryfast','-crf','20','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','Navigate-the-Future-Preview.mp4'],check=True)
 print('Sampler',offset+99,'frames')
if __name__=='__main__':build()
