from info import *
import soundfile as sf
import textwrap
# Edits use the review-cut clock. A splice specified in frames is shared by sound, art and captions.
def F30(t):return int(round(30*t))
edits={
 9:[(8.72,14.43,164.7,166.93),(21.133,21.90),(46.60,50.10),(121.70,124.366),(140.30,148.57),(164.33,170.533,46.6,50.10)],
 10:[(166.0,170.07)],
 11:[(62.93,82.23)],
 12:[(88.53,98.17)],
 13:[(80.7,82.433),(83.9,84.10)],
 14:[(25.033,25.033,-1,0),(55.533,56.267)],
 15:[(31.1,45.47),(110.967,113.1),(128.5,132.13),(198.433,199.90),(217.70,221.966)]}
def length(i):return len(plan(i))
def chunks(i):
 p=0
 for ent in edits[i]:
  a,b,*donor=map(F30,ent)
  yield p,a
  if donor:yield tuple(donor)
  p=b
 if i==9:yield -30,0
 if p<length(i):yield p,length(i)
def at(i,secs):
 f=0
 for a,b in chunks(i):
  if a<=secs*30<b:return f/30+secs-a/30
  f+=b-a
raiseif=lambda *a:None
names={i:file(i).name for i in edits}
def target(i):return X/names[i]
def voice(i):
 data,s=sf.read(X/f'{i}.wav',dtype='float32');assert s==48000
 out=[]
 for a,b in chunks(i):
  y=np.zeros(((b-a)*1600,2),np.float32) if a<0 else data[a*1600:b*1600].copy()
  r=160 if i in [9,13] else 370
  if a!=0:y[:r]*=np.linspace(0,1,r)[:,None]
  y[-r:]*=np.linspace(1,0,r)[:,None]
  assert len(y)==(b-a)*1600
  def taper(t,cut,ms):
   z=round(t*48000)-a*1600
   if 0<z<=len(y):
    y[z:]=0
    y[z-ms*48:z]*=np.linspace(1,0,ms*48)[:,None]
  if i==9 and b==F30(21.133): taper(21.116,0,5)
  if i==15 and b==F30(110.967):taper(110.893,0,18)
  if i==14 and b==F30(55.533):
   # The final s merges into "shown". Blend the first s from the very same word.
   z=round(55.451*48000)-a*1600
   s0=round(55.287*48000);n=len(y)-z
   f=np.linspace(0,1,n)[:,None];curve=np.minimum(1,f*5)
   y[z:]=y[z:]*(1-curve)+data[s0:s0+n]*curve*(1-f**3)*.91
  out.append(y)
 x=np.concatenate(out)
 sf.write(X/f'voice{i}.wav',x,48000,subtype='PCM_24')
def caps(i):
 replace={
 9:{3:None,4:(14.63,16.56,'We saw this firsthand building this course.'),6:(20.91,25.14,'But when asked to draft actual lessons, it scored a C-minus.'),12:(45.16,46.24,'what needed to change.'),33:None,38:(138.86,140.14,'could read in a lifetime.'),39:None,44:(164.89,166.73,'AI does some things better than others.')},
 10:{44:None},11:{16:None,17:None,18:None,19:None,20:(82.54,85.16,"Answers got cheap, questions didn’t.")},12:{23:None,24:None,25:None},
 13:{19:(78.52,80.39,'storage space on a hard drive.'),20:(82.433,86.42,'Five specific sources feed information into this working memory tray.')},
 14:{14:(53.61,55.533,'Let’s focus on the quick review process.')},
 15:{7:None,8:None,9:None,28:(109.13,110.967,'And here is the AI’s response.'),33:None,51:(196.09,198.23,'car washing, and selling crafts online.')}}
 extra={9:[(46.92,49.95,'Same AI. Different jobs. Different results.')],14:[(56.55,58.1,'Step 1 is to read.')],15:[(200.02,201.59,'You prompt, “I’m considering a lawn'),(201.59,204.61,'cutting business. I’ll serve homes within biking distance.')]}
 if i==15:replace[15].update({52:None,57:(222.12,224.067,"The next level starts after the first answer.")})
 original=[replace[i].get(n,x) for n,x in enumerate(cues(i))]+extra.get(i,[])
 rows=[]
 for j,(a,b) in enumerate(chunks(i)):
  offset=sum(z-y for y,z in list(chunks(i))[:j])/30-a/30
  for l,r,s in sorted(x for x in original if x):
   if a<=l*30<b:
    rows.append([l+offset,at(i,r-.00001)+.00001 if r*30>b and at(i,r-.00001)!=None else r+offset,s])
 if i==15:
  k=next(k for k,r in enumerate(rows) if 'You prompt,' in r[2])
  l=rows[k][0];r=rows[k+1][1]
  rows[k:k+2]=[[l,l+2.56,'You prompt, I’m considering a lawn cutting business.'],[l+2.60,r,'I’ll serve homes within biking distance.']]
 v=['WEBVTT'];end=0
 for a,b,s in rows:
  lines=textwrap.wrap(s,42,break_long_words=False,break_on_hyphens=False)
  if len(lines)>2: print('wrap',i,a,s)
  if b-a<.99 or len(s)/(b-a)>24.1:print('timing',i,a,b,s)
  assert a>=end-.0001 and b>a and len(lines)<=2,(i,a,b,s,end)
  end=b;v.append(stamp(a)+' --> '+stamp(b)+'\n'+'\n'.join(lines))
 target(i).with_suffix('.en.vtt').write_text('\n\n'.join(v)+'\n')
def log(i):
 p=0;shift=0;lines=[]
 for entry in edits[i]:
  a,b,*z=map(F30,entry)
  change=b-a-(z[1]-z[0] if z else 0)
  lines.append([round((a-shift)/30,3),round(a/30,3),'Pause' if a==b else 'Revised' if z else 'Cut',round(abs(change)/30,3)])
  shift+=change
 return lines
if __name__=='__main__':
 for i in edits:
  voice(i);caps(i);print(i,log(i))
