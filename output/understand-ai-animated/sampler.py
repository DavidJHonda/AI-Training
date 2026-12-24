from project import *
import textwrap
# Editorial sampler only, never a replacement for any lesson.
segments=[(33.97,41.24),(104.03,116.14),(70.02,82.83),(54.98,62.35),(98.52,110.47),(118.86,127.28),(5.14,14.23),(176.57,187.42),(181.56,190.09),(0,14.1)]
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
   if i==2:s=s.replace(' So,','')
   if i==6:s=s.replace('reads? ','')
   cue=textwrap.fill(s,42)
   vtt+=stamp(offset/30+max(0,u-a))+' --> '+stamp(offset/30+min(v-a,dur-.01))+'\n'+cue+'\n\n'
  pad=.3
  filters+= [f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=9[v{i}]',f'[{i}:a]atrim=end={dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.019,afade=t=out:st={dur-.023}:d=.023,apad,atrim=end={dur+pad}[a{i}]']
  tracks+=f'[v{i}][a{i}]'
  offset+=n+9
 filters+=[tracks+'concat=n=10:v=1:a=1[outv][outa]']
 sub='Understand-AI-Preview.en.vtt';Path(sub).write_text(vtt.rstrip()+'\n')
 temp='work/preview.mp4'
 sp.run([F,'-loglevel','error','-y','-threads','2',*inputs,'-filter_complex',';'.join(filters).replace('d=.023','d=0.023'),'-map','[outv]','-map','[outa]','-c:v','libx264','-preset','veryfast','-crf','16','-threads','4','-c:a','alac',temp],check=True)
 sp.run([F,'-loglevel','error','-y','-i',temp,'-i',temp,*course_outro.ffmpeg_args(offset,1280,720,captions=sub),'-c:v','libx264','-preset','veryfast','-crf','20','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','Understand-AI-Preview.mp4'],check=True)
 print('Sampler',offset+99,'frames')
if __name__=='__main__':build()
