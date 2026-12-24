from project import *
import base64
f,t,n,r=sys.argv[1:]
i=int(f);_,d,src,stem=project(i)
path=d/'voice.wav' if float(r)==1 else str(stem)+'-720p.mp4'
print(base64.b64encode(grab(path,'-ss',t,'-t',n,'-vn','-af','atempo='+r,'-ar','16000','-ac','1','-f','mp3','-b:a','48k')).decode())
