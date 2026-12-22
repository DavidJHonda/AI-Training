from project import *
import re,difflib
# All scene times are in the untrimmed source clock. Cuts are in quiet gaps.
cuts=[
 [(27.06,30.29),(138.34,141.15)],
 [(55.99,59.78)],
 [(24.06,27.95),(47.72,51.53),(84.19,86.78),(116.05,118.77)],
 [(45.2,49.29),(62.36,71.84),(142.91,153.13)],
 [(25.28,29.4),(59.93,63.41),(118.4,122.03),(142.82,149.32),(202.78,203.66),(218.96,221.32)]
]
if editions[1]==2:cuts[1].append((175.,207.60))
ends=[164.5,259.,200.1,208.2,229.7]
# Clean the supplied human-readable wording against the recording.
fix=[
 [("creation before personal computers,","creation before. Before personal computers,"),("titled winning the race, America's AI action plan.","titled Winning the Race: America’s AI Action Plan."),("clearly, an industrial","clearly. “An industrial"),("AI presents.","AI presents.”")],
 [("program or written","programmer-written"),("Let's think about Imagine","Let's think about traditional software first. Imagine"),("pointing to blinding lights","pointing to Blinding Lights"),("next to as it was.","next to As It Was."),("song shake it off","song Shake It Off"),("AI notice skip","AI know to skip"),("handwriting language","handwriting, language")],
 [("Chinese room","Chinese Room"),("rule book","rulebook"),("Sounds human?","Sounds human.")],
 [("coworkers plan","coworker’s plan"),("Whatever new software, where platform","Whatever new software, platform"),("same software, then","same software. Then")],
 [("Use the right way. It is","Used the right way, it is"),("study mode","Study mode"),("guided learning","Guided Learning"),("Gemini notebook","Gemini Notebook"),("You've one","Move one"),("Move three, forces","Move three forces"),("Them attempt","Then attempt"),("learn. Not to skip","learn, not to skip"),("get back, custom","get back custom")]
]
def norm(s):return re.sub('[^a-z0-9]','',s.lower())
def stamp(t):
 m,ms=divmod(round(t*1000),60000)
 return f'00:{m:02d}:{ms//1000:02d}.{ms%1000:03d}'
def makecaps(i,d,stem,edl):
 full=' '.join(' '.join(b.splitlines()[1:]) for b in (d/'source.vtt').read_text().strip().split('\n\n')[1:])
 for a,b in fix[i]:
  if a not in full:print('missing',a)
  full=full.replace(a,b)
 words=full.replace("'","’").split()
 raw=json.loads((d/'words.json').read_text())
 match=difflib.SequenceMatcher(None,list(map(norm,words)),[norm(w) for a,b,w in raw],autojunk=False)
 times={}
 for a,b,n in match.get_matching_blocks():
  for j in range(n):times[a+j]=raw[b+j][0]
 pos=np.interp(np.arange(len(words)),list(times.keys()),list(times.values()))
 rows=[]
 for start,end,out in edl:
  for j,t in enumerate(pos):
   if start<=t<end:rows.append((max(out,t-start+out-.045),words[j]))
 # Time-aligned text corrections near edits, recorded against retained speech.
 if (d/'script.txt').exists():
  rows=[(float(t),s) for t,s in (r.split(' ',1) for r in (d/'script.txt').read_text().splitlines())]
 else:(d/'script.txt').write_text(''.join(f'{t:.3f} {s}\n' for t,s in rows))
 # Phrase-aware wrapping and cue breaks
 def score(s):
  return 0 if s[-1] in '.?!…”' else (2 if s[-1] in ',:;' else (10 if s.lower() in 'a the an it which then your to on of its their in for and as that you every my'.split() else 4))
 n=len(rows);total=edl[-1][1]-edl[-1][0]+edl[-1][2]
 dp={n:(0,None,'')}
 rows.append((total-.66,''))
 for a in reversed(range(n)):
  best=(1e8,None,'')
  for b in range(a+1,min(n,a+20)+1):
   line=' '.join(w for t,w in rows[a:b]);dur=rows[b][0]-rows[a][0]
   if i==1 and editions[i]==2 and any(rows[a][0]<cut<=rows[b-1][0] for cut in (171.445,176.065,180.685,189.085,193.605)):break
   if len(line)>83 or dur>6:break
   if dur<.84 or b not in dp:continue
   wrap=0
   if len(line)>42:
    opts=[(abs(len(line)/2-j)*.2+score(line[:j]),j) for j,c in enumerate(line) if c==' ' and max(j,len(line)-j-1)<=42]
    if not opts:continue
    wrap,j=min(opts);line=line[:j]+'\n'+line[j+1:]
   cost=dp[b][0]+3+.45*(dur-3)**2+score(rows[b-1][1])+max(0,len(line)/dur-19)**2*.35+wrap*.43+sum(3.2 for t,w in rows[a:b-1] if score(w)==0)
   if cost<best[0]:best=(cost,b,line)
  if best[1]:dp[a]=best
 a=0;vtt='WEBVTT\n\n'
 while a<n:
  _,b,line=dp[a];vtt+=stamp(rows[a][0])+' --> '+stamp(rows[b][0]-.024)+'\n'+line+'\n\n';a=b
 for suffix in ('','-720p'):Path(str(stem)+suffix+'.en.vtt').write_text(vtt.rstrip()+'\n')
 print(d,len(words),n,vtt.count('-->'),round(total,2))
def build(i):
 slug,d,src,stem=project(i)
 x,s=sf.read(d/'source.wav',dtype='float32');assert s==S
 if i==4:
  x[round(149.32*S):round(149.56*S)]=x[round(180.52*S):round(180.76*S)]
 parts=[];edl=[];pos=0;last=0
 for a,b in cuts[i]+[(ends[i],0)]:
  y=x[round(last*S):round(a*S)].copy()
  k=480
  y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k)
  parts.append(y);edl.append((last,a,round(pos,4)));pos+=a-last;last=b
 y=np.concatenate(parts);count=round(pos*30)
 sf.write(d/'voice.wav',y,S,subtype='PCM_24')
 (d/'timeline.json').write_text(json.dumps(dict(source_in_out_and_position=edl,frames=count,close=course_outro.plan(count)),indent=1))
 (d/'clock.h').write_text('double sourceTime(double t){\n'+''.join('if(t<%.5f)return t+%.5f;\n'%(o+b-a,a-o) for a,b,o in edl)+'return t+%.5f;}\n'%(edl[-1][0]-edl[-1][2]))
 makecaps(i,d,stem,edl)
if __name__=='__main__':
 for j in sys.argv[1:]:build(int(j))
