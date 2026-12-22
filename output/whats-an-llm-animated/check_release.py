"""Check encoded frames, caption timing, audio and approved end-card hold."""
from pathlib import Path
import subprocess as sp
import re
import cv2
import numpy as np
import imageio_ffmpeg as ff

F = ff.get_ffmpeg_exe()
stem = 'Whats-an-LLM-final-outro'
original = 'Whats-an-LLM-final-no-background-music'
card = cv2.imread('../../scripts/video/assets/course-outro.png')
def extract(path, *args):
    return sp.check_output([F,'-v','error','-i',path,*args,'-'])
def sound(path):
    return np.frombuffer(extract(path,'-map','0:a','-ac','1','-ar','48000','-f','f32le'),np.float32)
def cues(s):
    return re.sub(r'00:(?=\d\d:\d\d\.)','',s.strip())

expected=Path(original+'.en.vtt').read_text()
assert Path(stem+'.en.vtt').read_text()==expected
reference=sound(original+'.mp4')[:142*48000]
for suffix,width in [('.mp4',1920),('-720p.mp4',1280)]:
    path=stem+suffix
    assert cues(extract(path,'-map','0:s','-f','webvtt').decode())==cues(expected)
    audio=sound(path)
    assert abs(len(audio)-145.8*48000)<1024
    assert np.corrcoef(reference,audio[:len(reference)])[0,1]>.999
    assert np.max(np.abs(audio[round(142.5*48000):]))<.0001
    cap=cv2.VideoCapture(path)
    assert cap.get(3)==width and cap.get(4)==width*9//16 and cap.get(5)==30
    target=cv2.resize(card,(320,180),interpolation=cv2.INTER_AREA)
    n=0
    errors=[]
    while cap.grab():
        if n%15==0 or n>=4274:
            ok,frame=cap.retrieve()
            assert ok
            thumb=cv2.resize(frame,(320,180),interpolation=cv2.INTER_AREA)
            assert thumb.std()>8
            if n>=4274:errors.append(cv2.absdiff(thumb,target).mean())
        n+=1
    cap.release()
    assert n==4374 and max(errors[-90:])<5
    assert np.all(np.diff(errors[1:11])<0)
    print(path,n,'frames, 59 captions, narration matches, silent outro verified',flush=True)
