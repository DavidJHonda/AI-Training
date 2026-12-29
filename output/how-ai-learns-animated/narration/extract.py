from pathlib import Path
import av,json,subprocess as sp,hashlib,imageio_ffmpeg
from faster_whisper import WhisperModel
F=imageio_ffmpeg.get_ffmpeg_exe()
sources=[]
for i in [4,5,"live"]:
 p=Path("../../../course-assets/how-ai-learns/how-ai-learns.mp4") if i=="live" else Path('../../../Prompts')/f'how-ai-learns-{i}.mp4'
 with av.open(str(p)) as c:
  a=c.streams.audio[0]
  row=dict(file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rate=a.rate,channels=a.channels,seconds=float(a.duration*a.time_base),subtitles=len(c.streams.subtitles));print(row,flush=True);sources.append(row)
 sp.run([F,'-v','error','-y','-i',str(p),'-map','0:a:0','-ar','48000','-ac','1','-c:a','pcm_s24le',f'raw{i}.wav'],check=True)
Path('sources.json').write_text(json.dumps(sources,indent=2))
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=6,local_files_only=True)
for i in [4,5,"live"]:
 if i=="live": continue
 seg,_=m.transcribe(f'raw{i}.wav',word_timestamps=True,language='en',beam_size=4,condition_on_previous_text=False,vad_filter=False)
 words=[]
 with open(f'asr{i}.txt','w') as f:
  for s in seg:
   print(f'{s.start:.2f} {s.end:.2f} {s.text.strip()}',file=f,flush=True)
   words.extend([[w.start,w.end,w.word] for w in s.words])
 Path(f'words{i}.json').write_text(json.dumps(words))
 print(i,len(words),flush=True)
