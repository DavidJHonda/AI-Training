from project import *
def write_script(d,stem):
 (d/'script.txt').write_text(''.join(f'{a:g} {s}\n' for a,b,s in cues(Path(str(stem)+'.en.vtt'))))
def prepare(i):
 slug,d,src,stem=project(i)
 v=(d/'source.vtt').read_text()
 fixes=[[], [('banded it', 'abandoned it')], [], [('create it.', 'created.'), ('prohibit it', 'prohibited'), ('physics,', 'physics?'), ('providing that context', 'Providing that context')], [('premixed', 'predict'), ('and continue', 'and continued'), ('and determine ', 'and determined '), ('choices, targeted', 'choices. Targeted')], [('the work people', 'the work. People')], [('advantage is a magic', 'advantage isn’t a magic')], [('Calling your inputs puts', 'Culling your inputs')], []]
 for a,b in fixes[i]:v=v.replace(a,b)
 for suffix in ('','-720p'):Path(str(stem)+suffix+'.en.vtt').write_text(v)
 write_script(d,stem)
 last=0
 for a,b,s in cues(Path(str(stem)+'.en.vtt')):
  if not (b-a>=.98999 and len(s)<=24*(b-a)+.001 and a>=last):print('check',i,a,b,s)
  last=b
 for l in v.splitlines():
  if len(l)>42:print('wrap',i,l)
 x,s=sf.read(d/'source.wav',dtype='float32'); assert s==S
 n=round((last+1.4)*30)
 y=np.zeros(n*1600,dtype=x.dtype)
 y[:min(len(x),len(y))]=x[:len(y)]
 if i==4:
  # Two stops in the same sentence position in the same recording.
  a,b,c,h=[round(t*S) for t in [106.093,106.421,68.44,68.925]]
  donor=x[c:h].copy()
  # Preserve pitch during a small change of pace.
  import io
  wav=sp.run([F,'-v','error','-f','f32le','-ar','48000','-i','-','-af','atempo=1.32','-f','f32le','-'],input=donor.tobytes(),stdout=sp.PIPE,check=True).stdout
  z=np.frombuffer(wav,np.float32).copy()
  # Keep the release before the next word.
  cut=(a+b-len(z))//2
  print(len(z)/S,cut/S)
  z*=.94*np.minimum(1,np.minimum(np.arange(len(z)),np.arange(len(z))[::-1])/220)
  y[cut:cut+len(z)]=z + y[cut:cut+len(z)]*np.maximum(0,1-np.minimum(np.arange(len(z)),np.arange(len(z))[::-1])/200)
 a=round((last+.26)*S);b=min(len(y),a+round(S*.12))
 y[a:b]*=np.linspace(1,0,b-a)
 y[b:]=0
 assert len(y)==n*1600
 sf.write(d/'voice.wav',y,S,subtype='PCM_24')
 (d/'timeline.json').write_text(json.dumps(dict(source_in_out_and_position=[[0,n/30,0]],frames=n,close=course_outro.plan(n)),indent=1))
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):prepare(i)
