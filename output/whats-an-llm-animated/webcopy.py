import subprocess as sp,imageio_ffmpeg as ff
sp.run([ff.get_ffmpeg_exe(),'-v','error','-y','-i','Whats-an-LLM-final.mp4','-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart','Whats-an-LLM-final-720p.mp4'],check=True)
