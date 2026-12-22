"""Build listening copies without touching the installed lesson."""
from mix import render, S, F, base, sf, np, sp, Path
import re
original = base/'Whats-an-LLM-final-outro'
stem = 'Whats-an-LLM-NotebookLM'
live = Path('../../course-assets/whats-an-llm/whats-an-llm.mp4')
assert live.read_bytes()==Path(str(original)+'-720p.mp4').read_bytes()
track, voice = render()
assert np.max(np.abs(voice)) < .95
sf.write('Definitions.wav', voice, S, subtype='PCM_24')
master = np.zeros((round(S*145.8),2),np.float32)
n=round(S*142.5)
master[:n]=track[:n]
sf.write('work/mix.wav',master,S,subtype='PCM_24')
blocks=original.with_suffix('.en.vtt').read_text().strip().split('\n\n')
assert blocks[11].startswith('00:00:20.620') and blocks[17].startswith('00:00:36.460')
blocks[11:17]='''00:00:20.620 --> 00:00:22.170
Large means billions

00:00:22.200 --> 00:00:25.280
of internal settings
learned during training.

00:00:25.310 --> 00:00:27.180
Language describes what it does.

00:00:27.210 --> 00:00:30.650
Reads, writes, summarizes,
translates, and explains.

00:00:30.680 --> 00:00:32.800
And model? A mathematical system

00:00:32.830 --> 00:00:36.430
that uses learned patterns
to predict what comes next.'''.split('\n\n')
assert len(blocks)==60
vtt=Path(stem+'.en.vtt')
vtt.write_text('\n\n'.join(blocks)+'\n')
def run(*args):
 return sp.check_output([F,'-v','error','-y',*args])
def check_cues(dest, expected):
 captions=run('-i',dest,'-map','0:s','-f','webvtt','-').decode()
 def norm(s):return re.sub(r'00:(?=\d\d:\d\d\.)','',s.strip())
 assert norm(captions)==norm(expected)
def picture(src):
 return run('-i',src,'-map','0:v','-c:v','copy','-f','hash','-')
def audio(src):
 return np.frombuffer(run('-i',src,'-map','0:a','-af','pan=mono|c0=0.5*c0+0.5*c1','-ar',str(S),'-f','f32le','-'),np.float32)
def encode(dest,*args):
 run(*args,'-c:a','aac','-b:a','224k','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng',
     '-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-metadata','comment=Course animation with edited NotebookLM narration','-movflags','+faststart',dest)
for suffix in ['-720p.mp4','.mp4']:
 src=str(original)+suffix
 dest=stem+suffix
 encode(dest,'-i',src,'-i','work/mix.wav','-i',vtt,'-map','0:v','-map','1:a','-map','2:s','-c:v','copy')
 assert picture(src)==picture(dest)
 check_cues(dest,vtt.read_text())
 z=audio(dest)
 ref=audio(src)
 assert len(z)==len(ref) and abs(len(z)-len(master))<1024
 assert np.max(np.abs(z[round(142.5*S):]))<.0001
 for a,b in [(0,20.28),(36.40,142.50)]:
  sl=slice(round(a*S), round(b*S))
  assert np.corrcoef(z[sl],ref[sl])[0,1]>.999
 part=z[round(20.38*S):round(36.3*S)]
 assert np.corrcoef(part,voice)[0,1]>.998 and np.max(np.abs(part))<1
 print(dest,'Verified original picture, 59 captions, change confined to definitions, silent outro. Peak in passage', np.max(np.abs(part)),flush=True)
# Include the complete app and engine explanation and the lead into training.
left=10500
right=40667
def shift(m):
 moment=int(m[1])*60000+int(m[2])*1000+int(m[3])
 ms=max(0,min(moment,right)-left)
 return '00:00:%02d.%03d'%divmod(ms,1000)
sample=re.sub(r'00:(\d\d):(\d\d)\.(\d\d\d)',shift,'\n\n'.join([blocks[0]]+blocks[7:19])+'\n')
Path('work/sample.vtt').write_text(sample)
dest='Definition-preview.mp4'
encode(dest,'-ss','10.500','-i',str(original)+'-720p.mp4','-ss','10.500','-i','work/mix.wav','-i','work/sample.vtt','-t','30.167','-map','0:v','-map','1:a','-map','2:s','-c:v','libx264','-threads','6','-crf','17','-preset','veryfast')
check_cues(dest,sample)
print('Preview verified')
