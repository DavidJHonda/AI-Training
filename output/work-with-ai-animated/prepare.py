from project import *
def write_script(d,stem):
 (d/'script.txt').write_text(''.join(f'{a:g} {s}\n' for a,b,s in cues(Path(str(stem)+'.en.vtt'))))
def prepare(i):
 slug,d,src,stem=project(i)
 v=(d/'source.vtt').read_text()
 fixes=[
 [('first hand','firsthand'),('Can try is not built for.', '“Can try” is not “built for.”')],
 [('In and out','In-N-Out'),("It's settings,\nit's features, it's quirks.","Its settings,\nits features, its quirks."),('makes distinct','makes distinct choices')],
 [('week one','weak one'),("55 minutes it's","55 minutes")],
 [('Move to is','Move two is'),('common-app','Common App')],
 [],
 [('writing on it','riding on it'),('The tool is not a realistic option.\n\n00:00:29.980 --> 00:00:32.380\nIs entirely too powerful to','\n00:00:29.320 --> 00:00:32.380\nThe tool is entirely too powerful to'),('00:00:26.540 --> 00:00:29.980','00:00:26.540 --> 00:00:29.280'),('your unsure answer','you’re unsure an answer'),('The tool answers you evaluate.','The tool answers. You evaluate.'),("00:03:49.140","00:03:49.190")],
 [('inversions,','in versions,'),('All serve','I’ll serve')],
 [("physics, and I'm","physics, and am"),('00:02:15.600 --> 00:02:21.500\nI live in Dallas.', '00:02:15.600 --> 00:02:18.100\nI live in Dallas. How long would it\ntake me to drive to\n\n00:02:18.100 --> 00:02:21.370\nTexas A&M in College Station\nversus UT Austin?')]
 ]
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
 y=x[:n*1600].copy()
 if i==5:
  # Remove the recurring tick in the old room-tone loop after "next".
  a,b=round(229.19*S),round(229.245*S)
  y[a:b]*=np.linspace(1,0,b-a)
  y[b:]=0
 y[-4800:]*=np.linspace(1,0,4800)
 assert len(y)==n*1600
 sf.write(d/'voice.wav',y,S,subtype='PCM_24')
 (d/'timeline.json').write_text(json.dumps(dict(source_in_out_and_position=[[0,n/30,0]],frames=n,close=course_outro.plan(n)),indent=1))
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):prepare(i)
