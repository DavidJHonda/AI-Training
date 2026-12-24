from film import *
for path in [root/'evaluation-matters-master-1080p.mp4',movie]:
 def cc():
  return sp.check_output([F,'-v','error','-i',str(path),'-map','0:s','-f','webvtt','-']).decode()
 if 'follow a three-step process.' not in cc():
  print('Balancing caption lines in',path)
  revised=path.with_suffix('.reflow.mp4')
  sp.run([F,'-y','-v','error','-i',str(path),'-i',str(side),'-map','0:v','-map','0:a','-map','1:0','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart',str(revised)],check=True)
  revised.replace(path)
 assert 'follow a three-step process.' in cc()
