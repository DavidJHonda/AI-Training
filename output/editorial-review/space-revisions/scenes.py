"""Localized changes on the approved animation clocks. Times inside the drawings
are SOURCE times; the review links and render intervals use the delivered time."""
from pathlib import Path
import subprocess as sp, sys, runpy, shutil, tempfile
import numpy as np
from PIL import Image,ImageDraw
OUT=Path(__file__).resolve().parent
E=OUT.parent; ROOT=E.parents[1]; W=ROOT/'tmp/revise-space'
W.mkdir(parents=True,exist_ok=True)
names={3:'ai-is-different',4:'whats-an-llm',7:'learn-with-ai',13:'context-matters',14:'evaluation-matters',21:'embeddings'}
# Include a little unchanged footage on either side of every move.
spans={3:(11,21.5),4:(59,67.5),7:(195,204),13:(52.5,66.8),14:(108,117),21:(42.2,76)}
times={3:[12.8,16,19.45,19.6,19.8,20.5],4:[61,62.5,63,64,65,66],7:[196.5,198,198.5,199,201,202],13:[55,58,60.8,61.4,61.85,64],14:[109,111,111.9,112.65,114.3,116.1],21:[44.8,49,55,61,66,69,73,74.9,76.5]}
def edit(path,old,new):
 s=path.read_text();assert s.count(old)==1,(path,old)
 path.write_text(s.replace(old,new))
def compile_draw(w,src,inc):
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(p) for p in inc],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',src,'-o','revision-draw'],cwd=w,check=True)
def start(i,w):
 p=runpy.run_path(str(E/'start-smarter/numbers/build.py'))['p']
 p.K=W
 # Recreate the stock drawing code in scratch space, without changing original headers.
 p.prepare(i)
 h=w/('scenes.h' if i==4 else 'lesson.h')
 if i!=4:shutil.copyfile(p.editions[i]/'lesson.h',h)
 if i==3:
  # The first point has a freeze on the original clock. Move only once it releases.
  edit(h,'enter(640,312+162*j,at);','''double settle=e(16.81,.48);
   enter(640,j?474+61*(1-settle):408-96*settle,at,0,j?1:1+.12*(1-settle));''')
 if i==4:
  edit(h,'for(int i=0;i<4;i++){double p=ramp(ts[i],.42);','''// Each new strip gives the previous rows one gentle lift as a group.
 // In this source coordinate system, the area above the footer centers at y=388.
 double y0=411-60*e(ts[1]-.12,.50)-65*e(ts[2]-.12,.50)-74*e(ts[3]-.12,.50);
 for(int i=0;i<4;i++){double p=ramp(ts[i],.42);''')
  edit(h,'168+141*i);label(0,0,1106,115,18,cream,5,7);rr(-526,0,49,110,15,cols[i]);','y0+96*i);label(0,0,1106,79,15,cream,5,5);rr(-526,0,49,75,13,cols[i]);')
  edit(h,'path(177,32);','path(177,28);')
  edit(h,'177+7*j,32+3*','177+7*j,28+3*')
 if i==7:
  edit(h,'head("Who does the thinking?",210,65);','''double answer=e(214.22,.59);
  head("Who does the thinking?",378-185*answer,73-8*answer);''')
  edit(h,'title("You do.",641,360,119,butter,SERIF);','title("You do.",641,328,119,butter,SERIF);')
  edit(h,'next step.",645,531,913,216.47,mint);','next step.",640,476,913,216.47,mint,0);')
 compile_draw(w,'film.cpp',[p.editions[i],p.V,p.A])
 return p
def work(i,w):
 sys.path.insert(0,str(E/"work-with-ai/numbers"))
 base=runpy.run_path(str(E/'work-with-ai/numbers/build.py'))
 def tune(i,w):
  base['edit'](i,w)
  h=w/'lesson.h'
  if i==13:
   s=h.read_text();a=s.index('case 9:case 10:case 11:desk(teal)');b=s.index('case 12:',a)
   edit(h,s[a:b],'''case 9:case 10:case 11:{
  desk(teal);head("Earlier in Nate’s chat");
  double slide=e(60.81,.78), arrive=e(61.17,.87);
  double x=640-310*slide, y=356+48*e(56.62,.53)-43*slide;
  push(x,y,1.42-.47*slide);
  balloon(0,0,571,"I love pickup trucks.",butter,40);
  if(T>=57.12)ring(0,1,300,73,57.32,coral);
  end();
  if(k==9){push();alpha(1-e(56.57,.41));glass(640+180*sin(1.85*(T-53)),477,.78);end();}
  if(k==11){
   routeLine(638,366,66,0,t+.32,.55);
   push(510*(1-arrive),0);
   car(938,346,.96,true,arrive);tag("Ford Raptor",938,492,33,peach);end();
  }
 }break;
 ''')
  else:
   edit(h,'case 23:desk(ocean);subhead("Match the check to the task");','''case 23:{
  desk(ocean);
  // Hold the numbered heading. Only the example below it changes size.
  double rows=e(130.9,.57);
  txt("Match the check to the task",640,404-162*rows,68-24*rows,cream,BOLD,1115);''')
   edit(h,'label(0,0,916,91,14,white);','label(0,0,916,82,14,white);')
   edit(h,'taskRow(332,','taskRow(321,')
   edit(h,'taskRow(441,','taskRow(417,')
   edit(h,'taskRow(550,','taskRow(513,')
   edit(h,'135.54,peach);break;','135.54,peach);}break;')
 base['p'].prepare(i,W,tune)
 return None
def understand(i,w):
 p=runpy.run_path(str(E/'understand-ai/footer/first_render.py'))
 p['rebuild'].W=W
 # Use the same source time table as the installed Embeddings cut.
 d,wd,_,_=p['files'](21)
 p['prepare'](21,ROOT/'course-assets/embeddings/embeddings.mp4')
 h=wd/'lesson.h';shutil.copyfile(d/'lesson.h',h)
 edit(h,'T<79.6?"A vector is a row of numbers"','T<75.8?"A vector is a row of numbers":T<79.6?"Fizz is a dimension. Coke’s value is 10."')
 edit(h,'double p=e(92.65,1);','''// Lay out the two scored drinks as one unit. Keep all six column anchors.
 double two=e(50.52,.52)*(1-e(78.92,.65));
 double row=319+44*two, step=91+19*two;
 double p=e(92.65,1);''')
 edit(h,'double y=319+91*j;','double y=row+step*j;')
 edit(h,'double y=319+j*91;','double y=row+j*step;')
 edit(h,'enter(x,238,u);','enter(x,238+35*two,u);')
 edit(h,'0,0,31,i==6?butter:cream,HEAVY,120','0,0,31+5*two,i==6?butter:cream,HEAVY,137')
 edit(h,'if(T<51)band("A row for each drink",45.6,mint,596);if(T>=75.8&&T<79.6)band("Dimension = fizz     •     Value for Coke = 10",75.8,mint,596);','if(T<51){push();alpha(1-e(50.39,.46));band("A row for each drink",45.6,mint,516);end();}')
 edit(h,'(T>=75.9&&T<79.6&&i==2)','(T>=75.8&&T<79.6&&i==2&&j==1)')
 edit(h,'31+5*two,i==6?butter:cream','31+5*two,(i==6||(T>=75.8&&T<79.6&&i==2))?butter:cream')
 compile_draw(wd,'rows.cpp',[wd,p['layout'],p['embeddings'],d,p['B'],p['A']])
 return None
def prepare(i):
 w=W/str(i);w.mkdir(exist_ok=True)
 return (start if i<8 else work if i<17 else understand)(i,w)
def command(i,p,a,n,size):
 w=W/str(i);cwd=w;args=['./film',str(size),str(a/30),str(n),'30','8'];clock=None
 if i<8:
  ids=[p.draw(i,j) for j in range(a,a+n)]
  assert all(mode=='film' for mode,x in ids)
  clock=tempfile.TemporaryFile();clock.write(np.asarray([x for _,x in ids],dtype=np.int32).tobytes());clock.seek(0)
  cwd=p.editions[i];args=[str(w/'revision-draw'),str(size),'0',str(n),'30',str(p.bar(i))]
 if i==21:
  cwd=W/'embeddings';args=['./revision-draw',str(size),str(a),str(n),'30']
 return args,dict(cwd=cwd,stdin=clock)
def preview(i):
 p=prepare(i);sheet=Image.new('RGB',(1350,276*((len(times[i])+2)//3)))
 for k,t in enumerate(times[i]):
  args,kw=command(i,p,round(t*30),1,1280)
  raw=sp.check_output(args,**kw)
  im=Image.frombytes('RGB',(1280,720),raw,'raw','BGRX')
  x,y=k%3*450,k//3*276;sheet.paste(im.resize((450,253)),(x,y));ImageDraw.Draw(sheet).text((x+3,y+254),str(t))
 sheet.save(W/f'{i}.jpg',quality=95)
if __name__=='__main__':
 for arg in sys.argv[1:]:preview(int(arg))
