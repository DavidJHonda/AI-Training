import numpy as np, wave,hashlib
from pathlib import Path
src=Path('Prompts/people-skills-narration-2.wav')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='470c2d32f74e905afdca4a0ebdab4668a17a1ebdd05be52ba92b7408db9e8022'
out=Path(__file__).parent/'people-skills-clean.wav'
with wave.open(str(src)) as w:
    params=w.getparams()
    x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2')
s=params.framerate
y=x.copy()
sample=lambda t: round(t*s)
windows=[(33.065,33.20),(67.575,67.705),(101.715,101.81),(111.975,112.15),(125.435,125.565)]
for a,b in windows:
    i,j=map(sample,[a,b])
    # Isolated mouth noises only. Keep the room tone on both sides.
    envelope=np.ones(j-i)*.02
    ramp=np.linspace(1,.02,sample(.011))
    envelope[:len(ramp)]=ramp
    envelope[-len(ramp):]=ramp[::-1]
    y[i:j]=np.rint(x[i:j]*envelope)
    print(a,b,round(20*np.log10(max(abs(x[i:j]))/32768),1),round(20*np.log10(max(abs(y[i:j]))/32768),1))
with wave.open(str(out),'wb') as dst:
    dst.setparams(params)
    dst.writeframes(y.tobytes())
with wave.open(str(out)) as check:
    assert check.getparams()==params and check.readframes(check.getnframes())==y.tobytes()
print(hashlib.sha256(out.read_bytes()).hexdigest())
