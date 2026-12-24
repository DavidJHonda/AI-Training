from pathlib import Path
import json,sys,hashlib,subprocess as sp,shutil,concurrent.futures as cf
import numpy as np, soundfile as sf,av,imageio_ffmpeg
from PIL import Image
root=Path(__file__).resolve().parent
W=root.parent
R=W.parents[2]
A=R/'output/work-with-ai-animated/beyond-the-first-answer'
live=R/'course-assets/beyond-the-first-answer/beyond-the-first-answer.mp4'
sys.path.append(str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
movie=root/live.name
side=movie.with_suffix('.en.vtt')
wav=root/'narration.wav'
def clock(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def path15():return range(5931)
def edits15():
 return [[34.3,34.3,'Skip the preview list',335/30],
  [46.13,57.3,'Go straight to the student',38/30],
  [99.8,3367/30,'Keep the speaker cue',64/30],
  [111.4,125.967,'Finish on the worked example',223/30],
  [130.13,4564/30,'Go straight to the college prompt',47/30],
  [149.9,173.467,'Use the numbered fourth move from the opening',77/30],
  [157.53,180.3,'Go straight to the early round',261/30],
  [169.8,6038/30,'Introduce the later request',44/30],
  [187.6,220.133,'Pause and replace the old closing',211/30]]
