from project import *
def write_script(d,stem):
 (d/'script.txt').write_text(''.join(f'{a:g} {s}\n' for a,b,s in cues(Path(str(stem)+'.en.vtt'))))
def prepare(i):
 slug,d,src,stem=project(i)
 v=(d/'source.vtt').read_text()
 fixes=[
 [('hallucinites','hallucinates'),('trainedly','trained'),('tone, think','tone. Think')],
 [('1200','1,200'),('23.000 --> 00:00:27.420\nWant me to help you build a study\nplaylist? The study does not exist.', '23.000 --> 00:00:25.030\nWant me to help you build\na study playlist?\n\n00:00:25.260 --> 00:00:27.420\nThe study does not exist.'),('is improved.',"isn’t proof.")],
 [('hours roll','hours rule')],
 [('standard files','standard fouls'),('many files','many fouls'),('six-file','six-foul'),('Quote, the','Quote the')],
 [('high stakes','high-stakes')],
 [('sick-authentic','sycophantic'),('concrete create','concrete'),('quote, evidence','quote evidence'),('Is just asking for approval?', 'is just asking for approval.'),('the Great Gatsby','The Great Gatsby')],
 [('me and just tomorrow.', 'me and Jess tomorrow.'),('the chatbots response','the chatbot’s response'),("daughter Sophie.'s family knew she was\nstruggling with her mental health,", "daughter Sophie. Sophie’s family knew\nshe was struggling with her mental health,")],
 [('hits your feet.', 'hits your feed.'),('NC mex, take it down,','NCMEC’s Take It Down'),('the user name','the username')]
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
 y=np.zeros(n*1600,dtype=x.dtype)
 y[:min(len(x),len(y))]=x[:len(y)]
 if i==0:
  # Remove the stray syllable after "trained" without moving later speech.
  a,b=round(69.424*S),round(69.606*S)
  y[a:b]*=np.interp(np.arange(a,b)/S,[69.424,69.443,69.586,69.606],[1,0,0,1])
 a=round((last+.26)*S);b=min(len(y),a+round(S*.12))
 y[a:b]*=np.linspace(1,0,b-a)
 y[b:]=0
 assert len(y)==n*1600
 sf.write(d/'voice.wav',y,S,subtype='PCM_24')
 (d/'timeline.json').write_text(json.dumps(dict(source_in_out_and_position=[[0,n/30,0]],frames=n,close=course_outro.plan(n)),indent=1))
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):prepare(i)
