from common import *
# Match exact spoken stretches against aligned production words; snap to low energy boundaries and audit joins.
drops={
20:['On the board, you can see','Look at this diagram.*?same text.'],
21:['This table shows.*?test.'],
22:['This diagram shows.*?approach.',"This board shows.*?meaning.",'This board contrasts two phrases.'],
26:['Take a look at this probabilities chart.'],
28:['Look at this Chat interface.','This infographic.*?technical level.'],
29:['This graphic provides.*?training bias.'],
31:['This graphic breaks.*?main reasons.'],
32:['Take a look at this comparison board.','This diagram shows how that happens.','This table outlines.*?flattery reflex.','As shown at the bottom,','The ultimate rule.*?right here.'],
33:["Let's look at this board. It shows what happens when","To avoid this trap.*?actually help with."],
34:['Now look at the right side.','This board outlines.*?checking clips.'],
36:['Now look at the right side.','Looking at this chart.*?clear divide.'],
37:['This graphic addresses the central question,'],
38:['This diagram outlines three AI safety layers.','This sequence shows how quickly it escalated.'],
39:['This graphic illustrates.*?functions.','This diagram shows a practical solution.','As shown here,'],
40:['This chart visualizes the current predictions.'],
42:['Look at the bottom of the board.'],
43:['Looking at this chart.*?adds up.','Moving to the middle,','On the far right,','Looking at the bottom left,','on the bottom right,'],
45:['This graphic provides.*?left side states,','Which leads.*?at the bottom.'],
46:['This graphic breaks.*?As you look at it,','This chart maps.*?tiers.'],
49:['This graphic breaks.*?Look at the top left.','Next to that,','Down on the bottom left,','shown on the top left,','on the top right,','on the bottom left,'],
50:['In this first panel,','Over on the right,','as this last panel explains,']}
def norm(x):return re.sub('[^a-z0-9]','',x.lower())
def cues(i):
 return [(a,b,w.replace('\n',' ')) for a,b,w in rows(films[i]['vtt'])]
def scan(i):
 p=R/'output'/(group(i)+'-animated')/src(i).stem
 words=json.loads((p/'words.json').read_text())
 script=' '.join(r[2] for r in cues(i));align=' '.join(norm(w) for a,b,w in words)
 arr=track(i)[:,0];rms=np.sqrt(np.mean(arr[:len(arr)//240*240].reshape(-1,240)**2,axis=1))
 def quiet(t,d=.12):
  if t<.08:return 0
  x=round(200*t);l=round(200*d)
  return (min(range(x-l,x+l+1),key=lambda j:np.mean(rms[j-2:j+3])+.001*abs(j-x)/l)+.5)/200
 offset=0;cuts=[]
 for regex in drops.get(i,[]):
  m=re.search(regex,script[offset:],re.I);assert m,regex
  phrase=m.group();offset+=m.end()
  k=' '.join(map(norm,phrase.split()))
  idx=align.find(k)
  if idx<0:print(i,'miss',phrase);continue
  j=align[:idx].count(' ');end=j+len(k.split())
  a=words[j][0];b=words[end-1][1];prev=words[j-1][1] if j else 0;after=words[end][0]
  x=quiet(max(prev,min(a-.09,(prev+a)*.5))) if j else 0;y=quiet(min(after,max(b+.09,(after+b)*.5)))
  cuts.append([x,y,phrase])
  print(i,round(x,3),round(y,3),words[j-1][2] if j else '',phrase[:15],words[end][2],int(20*np.log10(rms[int(x*200)]+.00001)),int(20*np.log10(rms[int(y*200)]+.00001)))
 return cuts
if __name__=='__main__':
 (S/'cuts.json').write_text(json.dumps({i:scan(i) for i in drops},indent=1,ensure_ascii=False))
