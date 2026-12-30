"""Support Trap's safety transition, placed in the existing silent hold."""
import hashlib, subprocess, numpy as np
from support_read import path, digest, start, finish, gain
rate=48000
# The pause includes the original room tone before "First".
support_gap=round((finish-start+.42+.60)*30)/30
def add_pickup(root,ff,a,clock,keep,data):
 source=root/path
 assert hashlib.sha256(source.read_bytes()).hexdigest()==digest
 voice=np.frombuffer(subprocess.check_output([ff,'-v','error','-i',source,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 line=voice[round(start*rate):round(finish*rate)].copy()*gain
 fade=np.linspace(0,1,480)[:,None]
 line[:480]*=fade
 line[-480:]*=fade[::-1]
 idx=next(j for j,item in enumerate(keep) if item[2].startswith('First, leave the chat.'))
 end=keep[idx][0]-1.
 l=round(end*rate)-len(line)
 r=l+len(line)
 first=np.searchsorted(clock,round(169.17*30))*1600
 assert 0.38<l/rate-first/rate<.46 and np.max(abs(a[l:r]))<.001
 assert abs(line).max()<.996
 # Remove the trailing inhale and the fragment of room noise at the old cut.
 onset=first-round(.165*rate)
 assert abs(a[onset:l]).max()<.023 and abs(a[r:r+rate]).max()<.02
 a[onset:onset+960]*=np.linspace(1,0,960)[:,None]
 a[onset+960:l]=0
 a[l:r]=line
 a[r:r+rate]=0
 keep[idx-1][1]=first/rate
 keep.insert(idx,[l/rate,end,'If someone may be in danger, get help now.'])
 data['pickup']=dict(path=path,sha256=digest,start=start,end=finish,gain=gain,outputStart=l/rate,outputEnd=end,quietEnd=keep[idx+1][0])
 data['joins'].extend([[round(l/1600),0],[round(r/1600),30]])
 data['joins'].sort()
 data['cues']=len(keep)
