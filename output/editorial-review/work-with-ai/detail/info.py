import sys,os
from pathlib import Path
X=Path(__file__).resolve().parent
sys.path.insert(0,str(X.parent/'simple'))
from render import *
def cues(i):
 rows=[]
 for b in file(i).with_suffix('.en.vtt').read_text().strip().split('\n\n')[1:]:
  t,s=b.split('\n',1);a,z=map(clock,t.split(' --> '));rows.append((a,z,s.replace('\n',' ')))
 return rows
if __name__=='__main__':
 for i in range(9,16):
  print(i)
  for n,(a,b,s) in enumerate(cues(i)):
   if (i==9 and (a<27 or a>108))or(i==10 and a>146)or(i==11 and 49<a<92)or(i==12 and 76<a<100)or(i==13 and (76<a<102 or a>156))or(i==14 and (19<a<62 or a>159))or i==15:
    print(n,round(a,2),round(b,2),s)
