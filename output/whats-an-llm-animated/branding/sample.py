import subprocess as s,imageio_ffmpeg as ff
F=ff.get_ffmpeg_exe()
p=s.Popen(['work/draw','1280','0','305','30'],stdout=s.PIPE)
s.run([F,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-i','work/bar.png','-i','../Whats-an-LLM-v2.mp4','-filter_complex','[1:v]scale=1280:80:flags=lanczos[bar];[0:v][bar]overlay=0:0:format=rgb,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]','-map','[v]','-map','2:a','-af','afade=t=out:st=9.99:d=.16'.replace('=.16','=0.16'),'-t','10.16','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','16','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart','Title-bar-study.mp4'],stdin=p.stdout,check=True)
assert not p.wait()
for i in [3,7,9]:
 s.run([F,'-v','error','-y','-ss',str(i),'-i','Title-bar-study.mp4','-frames:v','1','-vf','scale=896:504',f'work/test{i}.png'],check=True)
