from common import *
def add(y):
 from plan import mapped
 st=round((mapped(49,175.95)-7.4666666667)*48000)
 raw=np.frombuffer(sp.check_output([F,'-v','error','-i',str(S/'trailer.aiff'),'-af','highpass=f=240,lowpass=f=3900','-f','f32le','-ar','48000','-ac','1','-']),np.float32)
 v=np.zeros(350000);v[51400:51400+len(raw)]=raw*min(.84/np.max(abs(raw)),.083/np.std(raw))
 t=np.arange(19600)/48000
 rng=np.random.default_rng(4)
 for i in [6000,18560,32900]:
  v[i:i+len(t)]+=(.30*np.sin(2*np.pi*t*212)+.18*np.cos(2*np.pi*t*356)+.09*rng.normal(size=len(t)))*np.exp(-24*t)*np.minimum(1,t*1000)
 y[st:st+len(v)]=v[:,None]

