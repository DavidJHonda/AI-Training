from project import *
def write_script(d,stem):
 (d/'script.txt').write_text(''.join(f'{a:g} {s}\n' for a,b,s in cues(Path(str(stem)+'.en.vtt'))))
def prepare(i):
 slug,d,src,stem=project(i)
 v=(d/'source.vtt').read_text()
 fixes=[
 [],
 [('for spot','for Spot'),('for max','for Max'),('for buddy','for Buddy')],
 [('jelly, So,','jelly. So,'),('Guess? Check. Adjust.', 'Guess. Check. Adjust.\n\n00:03:18.340 --> 00:03:19.440\nRepeat.')],
 [],[],[],
 [('horse raced past the barn afterward','horse race past the barn afterward'),('cost, meaning','cost. Meaning')],
 [("Pepsi.'s scores", "Pepsi. Pepsi’s scores"),("It's first six", "Its first six"),("Hot coffee scores","Hot coffee’s scores")],
 [('Tokens breaks','Tokens. Breaks'),('pieces,\npositions, marks','pieces.\nPositions. Marks'),('belongs,','belongs.'),('starting vectors turns','Starting vectors. Turns'),('AI selected U. Is now the last token.', 'AI selected “You.”\n“You” is now the last token.'),('spot at','Spot at'),('max at','Max at'),('buddy at','Buddy at')],
 [('100 dries','100 tries')]]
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
 if i==6:
  # Soften the extra final /t/ in “did the horse race past”. Leave all timings intact.
  # Extend the sibilant with its own unvoiced tail and taper into the pause.
  a,b=round(22.285*S),round(22.342*S)
  g=np.interp(np.arange(a,b)/S,[22.285,22.30,22.321,22.342],[0,.96,.80,0])
  noise=y[round(22.298*S):round(22.298*S)-(b-a):-1].copy()
  y[a:b]=y[a:b]*np.maximum(0,1-(np.arange(b-a)/(.015*S)))+g*noise
  y[b:round(22.395*S)]*=np.linspace(0,1,round(22.395*S)-b)**4
 a=round((last+(.11 if i else 1.30))*S);b=min(len(y),a+round(S*.12))
 y[a:b]*=np.linspace(1,0,b-a)
 y[b:]=0
 assert len(y)==n*1600
 sf.write(d/'voice.wav',y,S,subtype='PCM_24')
 (d/'timeline.json').write_text(json.dumps(dict(source_in_out_and_position=[[0,n/30,0]],frames=n,close=course_outro.plan(n)),indent=1))
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):prepare(i)
