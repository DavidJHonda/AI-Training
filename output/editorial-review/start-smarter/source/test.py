import subprocess as sp,numpy as np, pathlib,json,wave
p=pathlib.Path(__file__).resolve().parent
fs=json.loads((p/'tracker-original.html').read_text().split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films'][:7]
ff=__import__('imageio_ffmpeg').get_ffmpeg_exe()
for f,(a,b) in zip(fs,[(86,95),(76,86),(93,102),(82,88),(95,99),(124,136),(161,165)]):
 x=np.frombuffer(sp.check_output([ff,'-loglevel','error','-i',str(p.parent.parent/f['src']),'-ac','1','-ar','24000','-f','f32le','-']),'<f4')
 if a==86:
  def pos(x,y):return np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(y,len(x)).conj()).argmax()
  w=wave.open(str(p.parent.parent/'what-is-ai-1m29s-audition.wav'))
  cmp=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
  print([(i,round((pos(x[80*24000:100*24000],cmp[i*24000:(i+1)*24000])/24000+80),4)) for i in range(10)])
 print(f['i'],a,b)
 for t in range(a,b):
  print(t,''.join(' ._:+=*#@'[min(8,max(0,int((20*np.log10(1e-6+i)+52)//5)))] for i in np.max(abs(x[24000*t:24000*(t+1)].reshape(50,-1)),axis=1)))
