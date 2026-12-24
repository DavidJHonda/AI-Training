from pathlib import Path
import re
def fix(name,*edits):
 p=Path(name)
 s=p.read_text()
 for orig,new in edits:
  assert orig in s,orig
  s=s.replace(orig,new)
 p.write_text(s)
p=Path('retime.py')
s=p.read_text()
s=s[:s.index(' # Use /')]+''' # Keep the original uninterrupted phrase "to answer those questions".
 ins=cut(56.002,57.254)
''' + s[s.index(' def room'):]
s=s.replace(' ins=blend(ins,room(round(3.30*r)-len(ins)+3*f),f)',''' ins=blend(room(round(.18*r)),ins,f)
 ins=blend(ins,room(round(1.7*r)-len(ins)+3*f),f)''').replace("34.52,37.28,'Use a three-step process to answer those questions.'","34.66,35.92,'To answer those questions,'").replace("  if x==122.146", """  if x==34.582:body=body.replace("Step 1","step 1")
  if x==122.146""").replace('dt=(3.3','dt=(1.7')
s=s[:s.index(' side.write_text')]+""" side.write_text('\\n\\n'.join(cues)+'\\n')
if __name__=='__main__':revise()
"""
p.write_text(s)
fix('film.py',('6102','6054'),("34.52,33.8,'Connect the two questions to the three steps',2.76","34.66,33.8,'Hear the original phrase leading into step 1',1.26"),('59.49','57.89'),('125.83','124.23'))
fix('stage.h',('actual>=125.25','actual>=123.65'),('actual>=59.64','actual>=58.04'),('T-3.30','T-1.70'),('-3.3-31533','-1.7-31533'),('36.70,.85','35.66,.47'),('34.81+.26*j','34.62+.17*j'),('35.57+.25*(j-1),.38','35.02+.17*(j-1),.23'),('actual>35.57','actual>35.02'),('36.65,.45','35.65,.27'),('vector<string>{"Quick review","Closer look","Your move"}[j],0,-21,42,ink,HEAVY,302','vector<string>{"Quick review","Dig deeper","Make your move"}[j],0,-21,42,ink,HEAVY,310'),('desk(pine);head("Quick review",152,65);','desk(pine);stageHeading(1,"Quick review",54.22,56.02);'),('head("Make your move",153,62);','stageHeading(3,"Make your move",172.02,176.19);'))
fix('lesson.h',('void draw(int k,double t){','''void stageBadge(int n,double x,double y,double u){
 if(u<=0)return;
 push(x,y,u);dot(0,0,44,accents[n-1],ink,6);txt(to_string(n),0,0,48,ink,HEAVY);end();
}
void stageHeading(int n,string name,double start,double exit){
 double u=pop(start,.36)*(1-e(exit,.38));
 double x=640+55*u;
 stageBadge(n,x-tw(name,63,HEAVY)/2-67,155,u);
 title(name,x,155,63,cream,HEAVY);
}
void draw(int k,double t){'''),('desk(brick);split("Still unsure?","Dig deeper.","",t);','''desk(brick);
 stageBadge(2,327,214,pop(t+.08,.36));
 push(327,386,1+.035*e(t,5),-3);
 title("Dig deeper",0,-38,77,cream,HEAVY,550);
 title("if needed.",0,52,70,butter,SERIF,520);end();
 '''))
p=Path('render.sh')
p.write_text(re.sub('boundary ([0-9]+):',lambda m:'boundary '+str(int(m[1])-48*(int(m[1])>1035))+':',p.read_text()))
fix('validate.py',('6201','6153'),('60.482','58.882'),('Use a three-step process to answer those questions. Step 1 is doing','To answer those questions, step 1 is doing'))
p=Path('sample.py')
s=p.read_text()
s=s[:s.index('times=')]+'''times=[34.1,34.9,35.6,36.55,54.3,56.9,58.21,61,99.25,100.9,105.6,109.6,169.71,172.45,174.45]
'''+s[s.index('im=Image'):]
p.write_text(s)
