"""Alternate track with only the opening countdown, typing and tap cues."""
from pathlib import Path
import numpy as np
import soundfile as sf
import subprocess as sp
import imageio_ffmpeg as ff

F=ff.get_ffmpeg_exe()
voice,sr=sf.read('work/voice.wav',dtype='float32')
assert sr==48000
track=np.repeat(voice[:,None],2,axis=1)
# Use the original opening, where the countdown precedes all accompaniment.
track[:4*sr]=sf.read('work/mix.wav',frames=4*sr,dtype='float32')[0]
rng=np.random.default_rng(831)
t=np.arange(round(.09*sr))/sr
for start in [93.39+.080*i for i in range(11)]+[96.34]:
    n=round(start*sr)
    noise=np.convolve(rng.normal(size=len(t)+12),np.ones(13)/13**.5,'valid')
    tap=(.55*noise+.45*np.sin(2*np.pi*612*t))*np.minimum(1,t/.001)*np.exp(-t*72)
    tap*=np.clip((.09-t)/.04,0,1)*(.034 if start>96 else .022)
    track[n:n+len(t)]+=tap[:,None]
track[-18000:]*=np.linspace(1,0,18000)[:,None]
sf.write('work/cues-only.wav',track,sr,subtype='PCM_24')
root='Whats-an-LLM-final'
out=root+'-no-background-music'
caps=Path(root+'.en.vtt').read_text().strip().split('\n\n')
assert caps[-1].endswith('[Music resolves]')
Path(out+'.en.vtt').write_text('\n\n'.join(caps[:-1])+'\n\n')
for suffix in ('.mp4','-720p.mp4'):
    sp.run([F,'-v','error','-y','-i',root+suffix,'-i','work/cues-only.wav','-i',out+'.en.vtt',
            '-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','224k',
            '-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng',
            '-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-metadata','comment=Original animation, countdown and keyboard cues. AI narration from NotebookLM and Kokoro.',
            '-movflags','+faststart',out+suffix],check=True)
    cues=sp.check_output([F,'-v','error','-i',out+suffix,'-map','0:s','-f','webvtt','-']).decode()
    assert cues.count('-->')==len(caps)-2 and 'Music resolves' not in cues
    def video_hash(p):
        return sp.check_output([F,'-v','error','-i',p,'-map','0:v','-c:v','copy','-f','hash','-'])
    assert video_hash(out+suffix)==video_hash(root+suffix)
    print(out+suffix,'verified video and captions')
