"""Rebuild the short question from the archived Why Learn AI lesson narration."""
import numpy as np

def vowel(x,marks,contour,length):
    # Pitch-synchronous overlap-add, preserving each vocal pulse's shape.
    y=np.zeros((length+1200,2),float)
    total=np.zeros((len(y),1),float)
    center=400.
    while center<length+800:
        f=np.clip((center-600)/length,0,1)
        hz=np.interp(f,np.linspace(0,1,len(contour)),contour)
        source=np.interp(f,[0,1],[marks[0],marks[-1]])
        nearest=int(np.argmin(np.abs(marks-source)))
        mark=marks[nearest]
        span=int(round(.5*(marks[min(nearest+1,len(marks)-1)]-marks[max(0,nearest-1)]))) if 0<nearest<len(marks)-1 else 278
        win=np.hanning(span*2+1)[:,None]
        sl=slice(round(center)-span,round(center)+span+1)
        y[sl]+=win*x[mark-span:mark+span+1]
        total[sl]+=win
        center+=48000/hz
    return (y[600:-600]/total[600:-600]).astype(np.float32)

def build(x):
    a=x[round(83.94*48000):round(84.22*48000)]
    marks=np.array([2402,2681,2981,3271,3561,3847,4135,4424,4714,5006,5300,5596,5894,6198,6501,6804,7109,7414,7718,8020,8324,8624,8922,9220,9512,9802,10094,10376,10656,10937,11204,11477,11746,12017,12294])
    profileHz=[185,209,226,224,207,189]
    first=vowel(a,marks,profileHz,round(.253*48000))
    first*=np.interp(np.linspace(0,1,len(first)),[0,.07,.31,.75,.9,1],[0,1.68,2.11,2,1.64,0])[:,None]
    start,end,gain=40.407,40.923,1.68
    last=x[round(start*48000):round(end*48000)].copy()*gain
    last[:310]*=np.linspace(0,1,310)[:,None]
    last[-600:]*=np.linspace(1,0,600)[:,None]
    join=320
    first[-join:]+=last[:join]
    y=np.concatenate([first,last[join:]])
    return y
