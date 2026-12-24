from project import *
import textwrap
# Editorial sampler only, never a replacement for any lesson.
segments=[(67.03,75.02),(21.5,28.39),(148.61,159.85),(54.78,63.83),(57.17,66.35),(137.4,147.07),(114.55,125.96),(62.01,71.52)]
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
   if i==1:s=s.replace('you pick? ','')
   if i==5:s=s.replace('A plan must be workable. ','')
   if i==7:s=s.split(' AI isn')[0]
   cue=textwrap.fill(s,42)
   vtt+=stamp(offset/30+max(0,u-a))+' --> '+stamp(offset/30+min(v-a,dur-.01))+'\n'+cue+'\n\n'
  pad=.3
  filters+= [f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=9[v{i}]',f'[{i}:a]atrim=end={dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.019,afade=t=out:st={dur-.023}:d=.023,apad,atrim=end={dur+pad}[a{i}]']
  tracks+=f'[v{i}][a{i}]'
  offset+=n+9
 filters+=[tracks+'concat=n=8:v=1:a=1[outv][outa]']
 sub='Work-With-AI-Preview.en.vtt';Path(sub).write_text(vtt.rstrip()+'\n')
 temp='work/preview.mp4'
 sp.run([F,'-loglevel','error','-y','-threads','2',*inputs,'-filter_complex',';'.join(filters).replace('d=.023','d=0.023'),'-map','[outv]','-map','[outa]','-c:v','libx264','-preset','veryfast','-crf','16','-threads','4','-c:a','alac',temp],check=True)
 sp.run([F,'-loglevel','error','-y','-i',temp,'-i',temp,*course_outro.ffmpeg_args(offset,1280,720,captions=sub),'-c:v','libx264','-preset','veryfast','-crf','20','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','Work-With-AI-Preview.mp4'],check=True)
 print('Sampler',offset+99,'frames')
if __name__=='__main__':build()
