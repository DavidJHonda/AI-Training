from build import *
for i in (29,34,43,48,49,50,51,53):
 p=dst(i);info=json.loads((S/f'qa{i}.json').read_text())
 assert sha(p)==info['sha256']
 temp=S/f'update{i}.mp4'
 v=p.with_suffix('.en.vtt');v.write_text(vtt(i))
 sp.run([F,'-v','error','-y','-i',str(p),'-i',str(v),'-map','0:v','-map','0:a','-map','1:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-movflags','+faststart',str(temp)],check=True)
 temp.replace(p)
 qa(i)

