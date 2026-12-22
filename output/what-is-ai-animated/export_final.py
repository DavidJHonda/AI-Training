"""Build the no-background-music release from the original animation and WAV."""
from pathlib import Path
import subprocess as sp
import sys
import imageio_ffmpeg as ff

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts/video'))
import course_outro

start = round(151.80 * 30)
stem = 'What-Is-AI-v1'
sp.run([sys.executable,'voice.py'],check=True)
sp.run([sys.executable,'captions.py'],check=True)
F = ff.get_ffmpeg_exe()
sp.run(['sh','compile'],check=True)
with sp.Popen(['work/draw','1920','0',str(start),'30'],stdout=sp.PIPE) as draw:
    sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30',
            '-i','pipe:0','-i','work/voice.wav',
            *[arg.replace('[1:a]asetpts','[1:a]volume=4.1dB,asetpts') for arg in course_outro.ffmpeg_args(start,1920,1080,captions=stem+'.en.vtt')],
            '-c:v','libx264','-crf','19','-preset','fast','-threads','6',
            '-c:a','aac','-ac','2','-b:a','224k','-disposition:s:0','0',
            '-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng',
            '-metadata:s:s:0','handler_name=English','-metadata','title=What Is AI? | Be Smarter Than the Tool',
            '-movflags','+faststart',stem+'.mp4'],stdin=draw.stdout,check=True)
    if draw.wait():
        raise RuntimeError('Animation render failed')
sp.run([F,'-v','error','-y','-i',stem+'.mp4','-map','0','-c:a','copy','-c:s','copy',
        '-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6',
        '-preset','veryfast','-movflags','+faststart',stem+'-720p.mp4'],check=True)
