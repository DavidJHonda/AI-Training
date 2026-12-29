from pathlib import Path
import av,json,subprocess as sp,hashlib,imageio_ffmpeg
F=imageio_ffmpeg.get_ffmpeg_exe()
sources=[]
for i in [3,4,5,7,8,9,"live"]:
 p=Path("../../../course-assets/transformer/transformer.mp4") if i=="live" else Path('../../../Prompts')/f'transformer-{i}.mp4'
 with av.open(str(p)) as c:
  a=c.streams.audio[0]
  row=dict(file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rate=a.rate,channels=a.channels,seconds=float(a.duration*a.time_base),subtitles=len(c.streams.subtitles));print(row,flush=True);sources.append(row)
 sp.run([F,'-v','error','-y','-i',str(p),'-map','0:a:0','-ar','48000','-ac','1','-c:a','pcm_s24le',f'raw{i}.wav'],check=True)
Path('sources.json').write_text(json.dumps(sources,indent=2))
