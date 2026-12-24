from audio import *
v=sf.read('cut.wav',dtype='float32')[0]
def recorded(i,a,b,vol=1):
 x=np.frombuffer(sp.check_output([F,'-v','error','-ss',str(a),'-t',str(b-a),'-i',str(R/('Prompts/work-with-ai-opener-%d.mp4'%i)),'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)*vol
 x[:240]*=np.linspace(0,1,240)[:,None]
 x[-400:]*=np.linspace(1,0,400)[:,None]
 return x
def pause(t):return np.zeros((round(t*s),2))
def seg(l,r):return v[round(l*s):round(r*s)]
b=[recorded(7,66.39,68.133,.89),pause(.16),recorded(5,154.52,155.571),pause(.008),recorded(5,79.35,80.43)]
sf.write('goal-check-preview.wav',np.concatenate([seg(46.4,50.98),pause(.075),*b,pause(.10),seg(51,54.46)]),s)
