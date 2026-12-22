import imageio_ffmpeg as ff, subprocess as sp
F=ff.get_ffmpeg_exe()
sp.run([F,'-v','error','-y','-ss','134.9','-i','Whats-an-LLM-final-no-background-music-720p.mp4','-loop','1','-framerate','30','-i','branding/work/outro.png',
'-filter_complex','[0:v]setpts=PTS-STARTPTS,fps=30[lesson];[1:v]scale=1280:720:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setpts=PTS-STARTPTS,fps=30[card];[lesson][card]xfade=transition=fade:duration=0.30:offset=7.6[v];[0:a]apad[a]',
'-map','[v]','-map','[a]','-t','10.90','-colorspace','bt709','-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','16','-c:a','aac','-b:a','192k','-movflags','+faststart','branding/Outro-preview.mp4'],check=True)
sp.run([F,'-v','error','-y','-ss','9','-i','branding/Outro-preview.mp4','-frames:v','1','-vf','scale=800:-2','-q:v','2','work/outro-check.jpg'],check=True)
