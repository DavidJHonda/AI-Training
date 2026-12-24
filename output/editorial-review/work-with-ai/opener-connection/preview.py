from build_opener import *
start=43.5
end=62.53+added/30
result=['WEBVTT']
for cue in vtt.read_text().strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1)
 a,b=map(clock,t.split(' --> '))
 if a>=end or b<=start:continue
 if a<start:words='They end up with a crisp,\nprofessional-looking image.'
 result.append(stamp(max(0,a-start))+' --> '+stamp(min(b,end)-start)+'\n'+words)
Path('transition.en.vtt').write_text('\n\n'.join(result)+'\n')
sp.run([F,'-v','error','-y','-ss',str(start),'-i',str(outfile),'-i','transition.en.vtt','-t',str(end-start),'-map','0:v','-map','0:a','-map','1:s','-c:v','libx264','-crf','16','-preset','veryfast','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','transition.mp4'],check=True)
