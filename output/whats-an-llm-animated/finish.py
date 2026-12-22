import subprocess as sp, imageio_ffmpeg as ff
from pathlib import Path
F=ff.get_ffmpeg_exe()
def timestamp(t):
 m,r=divmod(round(t*1000),60000)
 return f'00:{m:02}:{r//1000:02}.{r%1000:03}'
cues=[(float(t),s.replace('|','\n')) for t,s in [line.split(' ',1) for line in Path('captions.txt').read_text().splitlines()]]
caps='WEBVTT\n\n'
for (a,text),(b,_) in zip(cues,cues[1:]+[(143.75,'')]):
 if a==130.83:b=134.20
 if a==2.39:b=3.98
 assert b-a>.9
 caps+=f'{timestamp(a)} --> {timestamp(b-.03)}\n{text}\n\n'
Path('Whats-an-LLM-final.en.vtt').write_text(caps)
sp.run([F,'-y','-v','error','-i','work/final-picture.mp4','-i','work/mix.wav','-i','Whats-an-LLM-final.en.vtt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','224k','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-metadata','title=What’s an LLM? | Be Smarter Than the Tool','-metadata','comment=Original animation and music. AI narration from NotebookLM lesson recordings and a locally generated Kokoro voice for the three revised definitions.','-movflags','+faststart','Whats-an-LLM-final.mp4'],check=True)
