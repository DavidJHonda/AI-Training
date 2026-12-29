"""Tokens review. Drop the recap between quiet AAC packet boundaries."""
from pathlib import Path
import av, subprocess as sp
import numpy as np
import rebuild as r

START, STOP = 4478, 4590
DROP = STOP - START
AUDIO_START = 6996 * 1024
AUDIO_DROP = DROP * 1600
assert AUDIO_DROP == 175 * 1024
RECAP = 'Tokenization turns text into token IDs the model can use.'

def revise_clock(w):
    clock=np.fromfile(w/'frames.bin',dtype='int32')
    assert len(clock)==5111 and clock[STOP]==STOP+858
    shortened=np.concatenate((clock[:START],clock[STOP:]))
    shortened.tofile(w/'frames.bin')
    return len(shortened)

def captions(src):
    def stamp(t):
        mm,rest=divmod(round(t*1000),60000)
        return f'00:{mm:02}:{rest//1000:02}.{rest%1000:03}'
    cues=list(r.rows(src.with_suffix('.en.vtt').read_text()))
    revised=[row for row in cues if row[0]<125.66]
    revised.extend([
        (125.66,127.95,'The number identifies the token,\nnot its meaning.'),
        (128.46,131.87,'Here is a diagram showing the full process\nof what happens when you hit send.'),
        (132.36,133.9,'Step 1, start with text.'),
        (134.25,135.65,'You type a question or message.'),
        (136.28,137.98,'Step 2, split into tokens.'),
    ])
    for a,b,words in cues:
        if a<138:continue
        if a<START/30:
            assert b<START/30
            revised.append((a,b,words))
        elif a>=STOP/30:revised.append((a-DROP/30,b-DROP/30,words))
        else:assert ' '.join(words.split())==RECAP
    def text(rows):return ' '.join(' '.join(w.split()) for a,b,w in rows)
    assert text(revised)==text(cues).replace(RECAP+' ','')
    return 'WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{w}' for a,b,w in revised)+'\n'

def tracks(src,w):
    # No new recording or audio encode. Preserve encoder priming and the silent outro.
    media=w/src.name
    vtt=media.with_suffix('.en.vtt')
    vtt.write_text(captions(src))
    with av.open(str(src)) as ip,av.open(str(w/'voice.m4a'),'w') as op:
        a=ip.streams.audio[0]
        assert a.rate==48000 and a.time_base.numerator==1 and a.time_base.denominator==48000
        out=op.add_stream_from_template(a)
        for p in ip.demux(a):
            if not p.size:continue
            if AUDIO_START<=p.pts<AUDIO_START+AUDIO_DROP:continue
            if p.pts>=AUDIO_START+AUDIO_DROP:
                p.pts-=AUDIO_DROP
                p.dts-=AUDIO_DROP
            p.stream=out
            op.mux(p)
    sp.run([r.F,'-v','error','-y','-i',str(w/'voice.m4a'),'-i',str(vtt),'-map','0:a','-map','1:s','-c:a','copy','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0',str(media)],check=True)
    return media

def check(src,output,verify):
    movie=output/src.name
    master=output/'tokens-master-1080p.mp4'
    cap=movie.with_suffix('.en.vtt')
    assert cap.read_text()==captions(src)
    cues=list(r.rows(cap.read_text()))
    n=5210-DROP
    packets=verify.packets(src,'audio')
    expected=[(t if t*48000<AUDIO_START else t-DROP/30,h)
              for t,d,h in packets if t*48000<AUDIO_START or t*48000>=AUDIO_START+AUDIO_DROP]
    for file,width in [(movie,1280),(master,1920)]:
        with av.open(str(file)) as f:
            v=f.streams.video[0]
            assert v.frames==n and v.average_rate==30 and v.width==width and v.height==width*9//16
            assert f.streams.subtitles[0].metadata['language']=='eng'
            a=f.streams.audio[0]
            assert abs(float(a.duration*a.time_base)-n/30)<.01
        got=verify.packets(file,'audio')
        assert len(got)==len(expected)
        assert all(abs(t-a)<1e-7 and h==b for (t,d,h),(a,b) in zip(got,expected))
        raw=sp.check_output([r.F,'-loglevel','error','-i',str(file),'-map','0:s','-f','srt','-']).decode()
        raw='WEBVTT\n\n'+'\n\n'.join(c.split('\n',1)[1].replace(',', '.',2) for c in raw.strip().split('\n\n'))
        def norm(rows):return [(round(a*1000),round(b*1000),' '.join(s.split())) for a,b,s in rows]
        assert norm(r.rows(raw))==norm(cues)
        verify.verify_footer(file,n,src.with_name('tokens-footer.png'))
        for t in [.5,2.9]:
            a,b=[np.asarray(r.grab(p,frames/30-t).resize((320,180)),float) for p,frames in [(src,n+DROP),(file,n)]]
            assert np.abs(a-b).mean()<3
    print('Verified',len(expected),'retained audio packets,',len(cues),'cues,',n,'frames and outro in both exports')
    return dict(id=20,frames=n,seconds=n/30,cues=len(cues),prior=r.sha(src),sha256=r.sha(movie),
                master=r.sha(master),captions=r.sha(cap),priorCaptions=r.sha(src.with_suffix('.en.vtt')),
                audioAndCaptionsMatchPrior=False,retainedAudioAndCaptionsVerified=True,cutFrames=[START,STOP])
