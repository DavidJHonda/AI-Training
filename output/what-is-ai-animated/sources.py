import hashlib, subprocess as sp, imageio_ffmpeg as ff
from pathlib import Path
import numpy as np
def source(n):
 src=Path(f'../../Prompts/what-is-ai-{n}.mp4')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=={'5':'085a13929d3df5715efb428edf49e7159c4710ddd419785cd92161c55bf4dd1e','v19':'7fbdb27ea14176b3268b9d71a3c8a567ff1c80bf365d34cb76349f63d19e43aa'}[n]
 return np.frombuffer(sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-i',str(src),'-vn','-ac','1','-ar','48000','-f','f32le','-']),np.float32)
