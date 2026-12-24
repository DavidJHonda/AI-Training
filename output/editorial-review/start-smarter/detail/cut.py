from base import *
# Edits to the first review timeline. Positions in frames with subframe audio joins.
def F30(t):return round(30*t)
ed={1:[(129.20,132.40)],2:[(77.62,'why'),(108.96,'rest')],3:[(49.79,55.99)],4:[(46.299,'blank')],5:[(43.944,44.944),(50.40,51.50),(59.28,60.08),(114.32,118.65333)],6:[(84.67,88.77),(165.103,176.93633)],7:[(98.898,99.53133),(110.70,'rest'),(110.79,111.82333),(131.45,'four'),(162.17,165.97)]}
dur={'why':147,'rest':30,'blank':23,'four':92}
def ops(i):
 return [(F30(t),-dur[b] if isinstance(b,str) else F30(b-t)) for t,b in ed[i]]
def remap(i,f):
 for a,d in ops(i):
  if f<a:break
  if d>0:f=max(a,f-d)
  else:f-=d
 return f
def at(i,s):return s-sum((min(max(s*30-a,0),d) if d>0 else d*(s*30>=a)) for a,d in ops(i))/30
def oldframe(i,n):
 for a,d in ops(i):
  if n<a:break
  n=max(a,n+d)
 return n
def timing(i,n):
 # The soundtrack and image can lead one another by a few frames at an edit.
 j=oldframe(i,n)
 if i==1 and 3871<=n<3878:return 3870
 if i==2:
  if 2292<=n<2339+dur['why']:return 2291
  if 3269+dur['why']<=n<3270+dur['why']+dur['rest']:return 3268
 if i==3:
  if 504<=n<584:return 503
  if 584<=n<637:return n-80
  if 637<=n<805:return 578+round((n-637)*(805-578)/(805-637))
 if i==4 and 1387<=n<1389+23:return 1386
 if i==5 and 50.17<=(n+30)/30<50.4:return 1505
 if i==6 and n==2539:return 2539
 if i==7:
  if 1675<=n<1727:return 1727
  if 161.98<=j/30<168.62:
   k=n- (4865-19-31+92+dur['rest'])
   return round(np.interp(k,[-6,0,10,30,52,80],[4859,4883,4899,4942,5002,5059]))
 return j
def taper(v,n=340):
 y=v.copy();n=min(n,len(y)//2)
 z=np.linspace(0,1,n,dtype=np.float32)[:,None];y[:n]*=z;y[-n:]*=z[::-1];return y
def piece(i,a,b,n=240):
 return taper(snd(i)[round(a*48000):round(b*48000)],n)
def silence(s):return np.zeros((round(s*48000),2),np.float32)
def inserts(name):
 out=silence(dur[name]/30)
 if name=='why':
  # Keep the entire take intact, matching only its level to the lesson.
  return piece(8,82.506,82.506+dur[name]/30)*1.371
 elif name=='four':
  y=np.concatenate((piece(9,144.491,144.828),silence(.012),piece(9,146.114,146.418,480),piece(9,146.927,148.596,390)))
 else:return out
 start=(len(out)-len(y))//2; assert start>=0
 out[start:start+len(y)]=y
 return out
def mix(i):
 v=snd(i);out=[];p=0
 for (t,b),(a,d) in zip(ed[i],ops(i)):
  k=round(t*48000);out.append(taper(v[p:k],185 if i in (4,7) else 350));p=k
  if d<0:out.append(inserts(b))
  else:p+=d*1600
 return np.concatenate(out+[taper(v[p:])])
def sec(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def vtt(i):
 rows=[]
 def add(a,b,w):rows.append((a,b,w))
 for row in films[i]['vtt'].strip().split('\n\n')[1:]:
  timecode,w=row.split('\n',1);a,b=map(sec,timecode.split(' --> '));x=' '.join(w.split())
  if i==1 and x.startswith('This course focuses'):continue
  if i==1 and 'before chatbots' in x:b=129.17
  if i==2 and x.startswith('AI gives you'):b=77.58
  if i==2 and x.startswith('Start now.'):b=108.94
  if i==3 and x.startswith('It’s the exact'):continue
  if i==3 and 'spreadsheet apply' in x:a=56.12;w='The system waits for a condition,'
  if i==4 and 'Once upon' in x:
   add(a,46.99,'Once upon a…');add(47.049,at(i,b),'time.');continue
  if i==5 and x.startswith('In step'):
   w=x.split(', ',1)[1];w=w[0].upper()+w[1:];a={44:45.032,50:51.62,59:60.27}[int(a)]
  if i==5 and x.startswith('The source existed'):continue
  if i==6 and (84.8<a<88.90 or 165.25<a<176.95):continue
  if i==7 and 'entirely' in x:w="Let’s focus on the study tool track."
  if i==7 and 'On the left side' in x:a=111.89;w="You upload your materials."
  if i==7 and 'class materials into' in x:b=131.38
  a=at(i,a);b=at(i,b)
  if i==7 and x.startswith('and sources your teacher'):b-=dur['rest']/30
  if i==5 and x.startswith('In step'):w=w.replace('slide a note written','slide a note\nwritten')
  add(a,b,w)
 if i==2:
  add(77.62,80.940,'Three specific reasons why you’ll thrive\nin the AI future')
  add(80.964,82.50,'if you begin learning now.')
 if i==7:add(at(i,131.41)+.12,at(i,131.60)-.09,'Four moves to use Gemini Notebook\neffectively.')
 prev=0;v=['WEBVTT']
 for a,b,w in sorted(rows):
  assert b-a>.17 and a>=prev-.001,(i,prev,a,b,w)
  v.append(stamp(a)+' --> '+stamp(b)+'\n'+w);prev=b
 return '\n\n'.join(v)+'\n'
if __name__=='__main__':
 for i in ed:
  print(i,ops(i),len(vtt(i)))
