from sources import *
stem='What-Is-AI-v1'
for suf in ['','-720p']:
 p=Path(stem+suf+'.mp4')
 out=Path('work')/p.name
 sp.run([ff.get_ffmpeg_exe(),'-v','error','-y','-i',str(p),'-i','work/voice.wav','-map','0:v','-map','1:a','-map','0:s','-c:v','copy','-c:s','copy','-c:a','aac','-ac','2','-b:a','224k','-af','volume=4.1dB,asetpts=PTS-STARTPTS,atrim=end=151.8,apad,atrim=end=155.1','-metadata:s:a:0','language=eng','-disposition:s:0','0','-movflags','+faststart',str(out)],check=True)
 def vid(f):
  return hashlib.sha256(sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-i',str(f),'-map','0:v','-c:v','copy','-f','h264','-'])).hexdigest()
 assert vid(p)==vid(out)
 out.replace(p)
 a=sp.run([ff.get_ffmpeg_exe(),'-hide_banner','-i',str(p),'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True)
 print(a.stderr[-500:-190])
