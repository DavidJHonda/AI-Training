from common import *
def add(y):
 from plan import mapped
 raw=np.frombuffer(sp.check_output([F,'-v','error','-i',str(S/'menu-read.aiff'),'-f','f32le','-ar','48000','-ac','1','-']),np.float32)
 st=round((mapped(39,139.56)-2.47)*48000)
 y[st:st+len(raw)]=raw[:,None]*min(.85/np.max(abs(raw)),.075/np.std(raw))

