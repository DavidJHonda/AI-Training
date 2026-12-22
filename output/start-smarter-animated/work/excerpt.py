from project import *
from prepare import stamp
import re
slug,d,src,stem=project(1)
f=Path(str(stem)+'-720p.mp4')
vtt=f.with_suffix('.en.vtt')
dest=d/'Playlist-comparison.mp4'
st=143.466667
stop=216.833333
def sec(t):
 h,m,s=t.split(':');return 3600*int(h)+60*int(m)+float(s)
def retime(m):return stamp(max(0,min(stop-.02,sec(m[0]))-st))
blocks=vtt.read_text().strip().split('\n\n')[1:]
new='WEBVTT\n\n'+'\n\n'.join(re.sub(r'\d\d:\d\d:\d\d\.\d{3}',retime,block) for block in blocks if st<=sec(block.split()[0])<stop)+'\n'
dest.with_suffix('.en.vtt').write_text(new)
sp.run([F,'-loglevel','error','-y','-ss',str(st),'-i',str(stem)+'.mp4','-i',dest.with_suffix('.en.vtt'),'-t',str(stop-st),'-map','0:v','-map','0:a','-map','1:s','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','192k','-c:s','mov_text','-disposition:s:0','0','-metadata:s:s:0','language=eng','-movflags','+faststart',dest],check=True)
print(new[:140],new[-120:])
