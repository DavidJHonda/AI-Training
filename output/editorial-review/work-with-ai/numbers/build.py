"""Number connected teaching points on the installed Work With AI timelines."""
from pathlib import Path
import sys, shutil, json
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'footer'))
import work_render as p
from PIL import Image,ImageDraw
K=p.R/'tmp/work-numbers'
K.mkdir(exist_ok=True)
def base(i):
 old=p.review(i)
 f=p.films[i]
 installed=p.R/'course-assets'/old.stem/old.name
 assert p.sha(installed)==f['installedSha256']
 if f.get('numberReview') and f.get('spaceInstalled'):
  proof=next(row for row in json.loads((HERE/'manifest.json').read_text()) if row['id']==i)
  assert p.sha(old)==proof['prior'] and proof['sha256']==f['installedSha256']==p.sha(HERE/old.name)
 else:assert p.sha(old)==f['installedSha256']
 assert old.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
 return old

def edit(i,w):
 def change(name,a,b):
  path=w/(name+'.h')
  raw=path.read_text()
  assert raw.count(a)==1,(i,name,a)
  path.write_text(raw.replace(a,b))
 def section(name,a,b,new):
  raw=(w/(name+'.h')).read_text()
  change(name,raw[raw.index(a):raw.index(b,raw.index(a))],new+'\n')
 shutil.copyfile(p.R/'scripts/video/numbered_heading.h',w/'numbered_heading.h')
 s=w/'studio.h'
 s.write_text('#include "numbered_heading.h"\n'+s.read_text())
 if i==8:
  shutil.copyfile(HERE/'monitor_intro.h',w/'monitor_intro.h')
  change('stage','void scene(){','''#include "monitor_intro.h"
void scene(){
 if(T>=6.0 && T<392./30){
  if(T<12.80){push(0,25);monitorIntro();end();}
  else {push(0,25);draw(4,28.28);end();}
  // Reuse the course wipe into the first phone. The camera clock resumes on frame 392.
  if(abs(T-12.80)<.26){
   push(-1160+3590*q((T-12.54)/.52),360,1,12);
   rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);
   rect(-770,-760,99,1520,coral);end();
  }
  return;
 }''')
  # Keep the published two-action layout and staggered question cards.
  # Replace only the four generic tiles before the first question.
  change('lesson','case 11:{listT("Work With AI",','''case 11:{
   if(T<83.35){
    desk(pine);head("Three questions",192,60);
    for(int j=0;j<3;j++){
     enter(380+260*j,418,t+.22*j,6*j-6);
     balloon(0,0,202,"?",accents[j],70);end();
    }
   }else listT("Work With AI",''')
  change('lesson','if(T<83.34)tiles(640,408,.91,t);','')
 if i==10:
  change('studio','dot(0,-110,48,accents[j],ink,5);txt(to_string(j+1),0,-110,49,ink,HEAVY);','pointNumber(j+1,0,-110,39);')
 if i==11:
  section('qualities','void heading(','void ask(', 'void heading(int n,string word){numberedHeading(n,word,154);}')
  # These are times, not the four qualities of a good question.
  change('lesson','steps("Time to an answer",{"Half a day","One hour","Seconds"},{50.5,51.8,52.7},t,grape);','''{
  desk(grape);head("Time to an answer");
  const double at[]={50.5,51.8,52.7};
  for(int j=0;j<3;j++){
   if(T<at[j])continue;
   enter(244+396*j,400,at[j],j*2-2);
   label(0,0,348,205,18,cream);
   txt(vector<string>{"Library","Search","AI"}[j],0,-42,39,teal,HEAVY);
   txt(vector<string>{"Half a day","One hour","Seconds"}[j],0,35,48,ink,HEAVY,309);end();
  }}''')
  change('qualities','pencil(-167+p*334,91,.72,78);','if(p<1)pencil(-167+p*334,91,.65,106);')
  change('qualities','enter(842,404','enter(842,436')
  change('qualities','enter(824,404','enter(824,436')
  change('qualities','paper(928,419','paper(928,436')
 if i==14:
  section('lesson','void stageBadge(','void draw(', 'void stageHeading(int n,string name){numberedHeading(n,name,155);}')
  change('stage','dot(0,0,44,accents[j],ink,6);\n  txt(to_string(j+1),0,0,48,ink,HEAVY);','pointNumber(j+1,0,0,39);')
  change('stage','"Dig deeper"','"Dig Deeper"')
  change('stage','"move",0,1,42,ink,HEAVY,300','"move",0,1,j==1?33:42,j==1?teal:ink,j==1?BOLD:HEAVY,300')
 if i==15:
  section('motion','void heading(','void conversation(', 'void heading(int n,string name){numberedHeading(n,name,154);}')
  change('stage','dot(0,0,62,accents[j],ink,7);\n   txt(to_string(j+1),0,0,72,ink,HEAVY);','pointNumber(j+1,0,0,54);')
  change('motion','paper(923,366','paper(923,406')
  change('motion','paper(923,364','paper(923,395')
 if i in (9,12,13):
  from number_scenes import revise
  revise(i,change,section)
times={
 8:[6,6.5,6.8,7.55,8.3,9.95,10.33,10.63,10.98,11.5,12.5,12.8,13.1,54,74],
 9:[39,43,51,57,64,74,82,91,98.5,103,127,129],
 10:[53.8,57.7,60],
 11:[54,75,88.8,95,107,118.5,131,141,151],
 12:[11.7,45,49,59,66,72,77.8,87,94,99,106,119,129,139,151],
 13:[91,99.9,104,114,119,129,135,142,148],
 14:[33.9,37,42,54,61,85,110,145,178],
 15:[33.6,37,50,63,80,106,118,149,151,164,186,190]}
def timeline(i):
 spans=p.spans(i)
 if i!=8:return spans
 # Replace the early student chat and camera hold only. All later edits stay on their original clocks.
 frames=[(mode,j) for mode,start,n in spans for j in range(start,start+n)]
 assert frames[392]==('film',856)
 frames[:392]=[('film',j) for j in range(392)]
 result=[]
 for mode,j in frames:
  if result and result[-1][0]==mode and result[-1][1]+result[-1][2]==j:result[-1][2]+=1
  else:result.append([mode,j,1])
 return result
def preview(i):
 base(i)
 folder=p.prepare(i,K,edit)
 frames=times[i]
 sheet=Image.new('RGB',(1200,244*((len(frames)+2)//3)))
 for j,t in enumerate(frames):
  k=round(t*30)
  for mode,start,length in timeline(i):
   if k<length:break
   k-=length
  raw=p.sp.check_output(['./'+mode,'1280',str((k+start)/30),'1','30','8'],cwd=folder)
  im=Image.frombytes('RGB',(1280,720),raw,'raw','BGRX')
  x=j%3*400;y=j//3*244
  sheet.paste(im.resize((400,225),Image.Resampling.LANCZOS),(x,y))
  ImageDraw.Draw(sheet).text((x+5,y+226),str(t))
 sheet.save(K/f'{i}.jpg',quality=94)
 print('Preview',i,flush=True)
def render(i):
 if p.films[i].get('numberReview') and p.films[i].get('spaceInstalled'):
  print('Skipping installed review',i)
  return
 p.render(i,HERE,base(i),K,edit,timeline(i))
if __name__=='__main__':
 with p.cf.ThreadPoolExecutor(2) as pool:
  list(pool.map({'preview':preview,'render':render}[sys.argv[1]],list(map(int,sys.argv[2:])) or times))
