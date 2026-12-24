from project import *
def write_script(d,stem):
 (d/'script.txt').write_text(''.join(f'{a:g} {s}\n' for a,b,s in cues(Path(str(stem)+'.en.vtt'))))
def prepare(i):
 slug,d,src,stem=project(i)
 v=(d/'source.vtt').read_text()
 fixes=[[["it's strange", 'its strange'], ['hack systems', 'hacks systems'], ['sailing, with they', 'sailing. What they'], ['with something completely', 'was something completely']], [["don't don't", "don't"]], [], [['hugging face', 'Hugging Face'], ['Hugging face', 'Hugging Face']], [], [['one less past', 'one less pest'], ['hard-proof', 'hard proof'], ['of tales.', 'of tails.'], ['the tag to', 'the tech to'], ['edXcels', 'it excels'], ['Question. Between', 'Between'], ['03:10.100 -->', '03:10.940 -->'], ["navigation, the system's\nprecise", "navigation, the\nsystem's precise"], ['01:55.160 --> 00:01:59.680\nYoung cell phone users figured out how to\nuse the tech to message each other, turning', '01:55.160 --> 00:01:57.380\nYoung cell phone users figured out\n\n00:01:57.380 --> 00:01:59.680\nhow to use the tech to message\neach other, turning']], [['dug to our', 'dug through our'], ['you You are', 'you are']], [], [['isle', 'aisle'], ["there's the issue", 'there is the issue'], ['U.S. Electricity', 'U.S. electricity']]]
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
 a=round((last+.26)*S);b=min(len(y),a+round(S*.12))
 y[a:b]*=np.linspace(1,0,b-a)
 y[b:]=0
 if i==6:
  # The initial sound of 'dissects' is missing. Borrow 'di' from
  # 'digital' in this same take without moving any later word.
  di=x[round(164.24*S):round(164.36*S)].copy()*1.25
  di[-240:]*=np.linspace(1,0,240)
  di[:144]*=np.linspace(0,1,144)
  end=round(157.182*S)
  y[round(157.02*S):end]=0
  y[end-len(di):end]=di
 assert len(y)==n*1600
 sf.write(d/'voice.wav',y,S,subtype='PCM_24')
 (d/'timeline.json').write_text(json.dumps(dict(source_in_out_and_position=[[0,n/30,0]],frames=n,close=course_outro.plan(n)),indent=1))
if __name__=='__main__':
 for i in map(int,sys.argv[1:]):prepare(i)
