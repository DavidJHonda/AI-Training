"""Narrow scan revision and a one-second natural pause before the camera."""
from pathlib import Path
import sys,json,shutil,subprocess as sp
O=Path(__file__).resolve().parent
prev=O.parent
sys.path.insert(0,str(prev))
import upside
from upside import build,check,sha,rows,stamp,np,ff,R,E,V,B
orig=upside.w
w=orig/'detail'
src=upside.movie
movie=O/src.name
master=O/upside.master.name
vtt=movie.with_suffix('.en.vtt')
at=3799
extra=7
delta=extra/30
def prepare():
 w.mkdir(parents=True,exist_ok=True)
 if not (orig/'audio.raw').exists():upside.prepare()
 for path,h in [(src,'5ab673e2fd1433f699ebd82dfdbf5b45fe8ce02d42dc6de74c53e3fd5dc831c0'),(upside.vtt,'a5ef291d5372de56a4eb4ed3c7c8ca2aa5626dda6bfe0e1b525ee0f97875b246'),(orig/'audio.raw','92ac1ffe19a47969d373783ee62d87869f5b13f90d66bbcb2cb2d4b05d27863b'),(orig/'clock.bin','2e39107106b2a774b4c55cb83e46facd1095e11389d78d6b589e3a8f6eabc5b1'),(prev/'upside.h','07b24eea7f750e318f9ba36d4308bc5ede5249d4bdf4b12c4b2e93ca29802767')]:
  assert sha(path)==h,path
 a=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 c=np.fromfile(orig/'clock.bin',np.int32)
 assert len(a)==len(c)*1600 and len(c)==5302
 # Preserve the breath. Crossfade a palindromic extension of low room tone.
 n=at*1600
 quiet=a[n-2400:n+2880]
 assert abs(quiet).max()<.004
 filler=np.tile(np.vstack((quiet,quiet[::-1])),(2,1))[:extra*1600+960]
 ramp=np.linspace(0,1,480)[:,None]
 x=np.vstack([a[:n-480],filler,a[n+480:]])
 x[n-480:n]=a[n-480:n]*(1-ramp)+x[n-480:n]*ramp
 k=n+extra*1600
 x[k:k+480]=a[n:n+480]*ramp+x[k:k+480]*(1-ramp)
 x.tofile(w/'audio.raw')
 clock=np.r_[c[:at],np.repeat(c[at-1],extra),c[at:]]
 clock.tofile(w/'clock.bin')
 shutil.copyfile(orig/'voice.h',w/'voice.h')
 blocks=['WEBVTT']
 for (s,b,txt),block in zip(rows(upside.vtt),upside.vtt.read_text().strip().split('\n\n')[1:]):
  assert b<=at/30 or s>=at/30
  if s>=at/30:block=stamp(s+delta)+' --> '+stamp(b+delta)+'\n'+block.split('\n',1)[1]
  blocks.append(block)
 assert len(blocks)==45
 vtt.write_text('\n\n'.join(blocks)+'\n')
 m=json.loads((orig/'edit.json').read_text())
 joins={i+(extra if i>=at else 0) for i,h in m['joins']}|{at,at+extra,round(80.97*30),round(99.10*30),round(103.8*30)}
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),priorSeconds=m['seconds'],frames=len(clock)+99,seconds=(len(clock)+99)/30,joins=[[j,0] for j in sorted(joins)],edits=[dict(start=at/30,end=at/30,output=at/30,duration=delta)])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def compile_scene():
 code=(prev/'upside.h').read_text()
 code=code[:code.index('void tissue(')]+(O/'detail.h').read_text()+code[code.index('void scan()'):]
 # Hold the printed menu through the gap, and keep the original readout clock.
 code=code.replace('table=e(124.42,1.7)','table=e(126.89,.68)').replace('T<125.84','T<126.89').replace('approach=e(125.84,2.52)','approach=e(126.89,1.57)').replace('e(126.78,1.84)','e(127.4,1.22)')
 (w/'upside.h').write_text(code)
 upside.O=O;upside.w=w
 upside.compile_scene()
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 upside.O=O;upside.w=w
 if 'preview' in sys.argv:upside.preview(sys.argv[sys.argv.index('preview')+1:])
 if 'render' in sys.argv:build.render(39)
 if 'verify' in sys.argv:upside.validate()
