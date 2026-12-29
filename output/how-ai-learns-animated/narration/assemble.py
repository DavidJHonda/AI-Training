from pathlib import Path
import numpy as np, soundfile as sf, json, subprocess, imageio_ffmpeg
L="live"
# Source cut points in quiet areas, seconds. Pause adds silence after the clip.
cuts=[
(L,0,11.02,0,"Question and basketball"),
(4,13.60,26.00,0,"The rim, more power, and a similar loop"),
(L,63.04,65.46,0,"Guess, check, adjust"),
(L,71.74,100.46,0,"Cloud, jelly, next example and weights"),
(4,54.91,61.35,0,"A model and examples"),
(L,27.57,31.82,0,"Starting values"),
(L,36.74,42.84,0,"Sources of examples"),
(L,45.41,48.53,0,"Introducing the phases"),
(L,59.18,65.55,.20,"One loop across all three"),
(L,48.58,59.08,0,"Three purposes"),
(L,100.52,104.21,0,"Pretraining"),
(5,118.35,123.74,0,"Peanut butter prediction"),
(L,104.29,120.38,0,"Scale, patterns, fluent language"),
(L,129.04,148.96,0,"Instruction tuning and its limits"),
(L,151.12,171.90,.21,"Preference tuning"),
(L,174.19,194.59,0,"Errors, normal chat and closing")
]
r=48000
a={i:sf.read(f'raw{i}.wav')[0] for i in [L,4,5]}
parts=[]; spans=[]; p=0
for i,l,h,extra,t in cuts:
 y=a[i][round(l*r):round(h*r)].copy()
 energy=np.mean(y[:len(y)//480*480].reshape(-1,480)**2,axis=1)
 gain=min(1.2,max(-2.5,-19.3-10*np.log10(np.mean(energy[energy>1e-4]))),20*np.log10(.87/max(abs(y))))
 y*=10**(gain/20)
 fade=np.linspace(0,1,600);y[:600]*=fade;y[-600:]*=fade[::-1]
 parts.extend([y,np.zeros(round(extra*r))])
 print(f'{p:.2f} {t} {i} {l}–{h} {gain:.1f}dB')
 spans.append(dict(take=i,start=l,end=h,output=round(p,3),until=round(p+h-l,3),pause=extra,gain_db=round(gain,3),topic=t))
 p+=h-l+extra
y=np.concatenate(parts)
print(len(y)/r,np.max(abs(y)))
sf.write('How-AI-Learns.wav',y,r,subtype='PCM_24')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-i','How-AI-Learns.wav','-c:a','libmp3lame','-q:a','2','How-AI-Learns.mp3'],check=True)
Path('edit.json').write_text(json.dumps(spans,indent=1))
