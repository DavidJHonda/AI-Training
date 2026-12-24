from pathlib import Path
import re
def edit(name,*changes):
 p=Path(name);s=p.read_text()
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('film.py',('range(6111)','range(6127)'),("[59.79,55.533","[37.741,37.1,'Pause before step 1',1.0],[60.309,55.533"),('126.13,128.25','126.649,128.25'))
edit('retime.py',('round(3.60*r)-len(ins)','round(3.60*r)+24906-len(ins)'),('dt=(3.6 if','dt=(3.6+24906/r if'))
edit('stage.h',(' double actual=T;', ''' // Freeze the complete three-step diagram for the added room tone.
 if(T>=37.405) T=max(37.405,T-24906./48000.);
 double actual=T;'''),('desk(brick);head("Challenge the answer",153,61);','desk(brick);subhead("Challenge the answer");'),('enter(258,405,t,-5);page(0,0,1.83)','enter(258,439,t,-5);page(0,0,1.72)'),('389+40*cos(T)','425+40*cos(T)'),('enter(827,403,t+.3,2)','enter(827,438,t+.3,2)'),(' end();T=now;', ''' end();T=now;
 bool deeper=now>=97.43 && now<171.97;
 bool inner=deeper && now>=97.69 && now<171.71;
 if(deeper && !inner)stageHeading(2,"Dig Deeper");'''),('if(abs(relative)<.26){','''if(abs(relative)<.26){
   if(inner) {push();clip(0,209,1280,511);}'''),('99,1520,coral);end();','99,1520,coral);end();if(inner)end();'),('for(double at:{11.2','for(double at:{11.2'))
p=Path('stage.h');s=p.read_text().rstrip();p.write_text(s[:-1]+''' if(inner)stageHeading(2,"Dig Deeper");
}
''')
edit('lesson.h',('void balance(double t){','''void subhead(string s){txt(s,640,242,44,cream,BOLD,1070);}
void taskRow(double y,string kind,string question,double at,C c){
 if(T<at)return;
 enter(640,y,at);
 label(0,0,916,91,14,white);
 rr(-350,0,183,66,9,c,ink,3);
 txt(kind,-350,0,36,ink,HEAVY,162);
 txt(question,100,0,40,ink,BOLD,635);
 end();
}
void balance(double t){'''),('head("How much is riding on it?",155,60);','subhead("How much is riding on it?");push(640,456,.86);push(-640,-418);'),('}end();}end();\n }\nvoid receipt','}end();}end();end();end();\n }\nvoid receipt'),('ticket(310,292,1.32','ticket(310,324,1.27'),('ticket(316,457,1.26','ticket(316,481,1.24'),('paper(910,367','paper(910,412'),('ring(931,409','ring(931,454'),(''' stageBadge(2,327,214);
 push(327,386,1+.035*e(t,5),-3);
 title("Dig deeper",0,-38,77,cream,HEAVY,550);
 title("if needed.",0,52,70,butter,SERIF,520);end();
 page(910,360,2.38,white,-4);glass(963+61*sin(T*1.44),338+81*cos(T),1.32);break;
 case 23:desk(ocean);head("Match the check to the task");field(640,277,907,"Fact","Is it accurate?",131.5);field(640,412,907,"Draft","Is it clear?",133.61,mint);field(640,546,907,"Plan","Will it work?",135.54,peach);break;''',''' push(359,403,1+.03*e(t,5),-3);
 title("Unsure?",0,-64,74,cream,HEAVY,555);
 if(T>125.1){enter(0,44,125.1);title("High stakes?",0,0,68,butter,SERIF,565);end();}end();
 page(933,407,2.06,white,-4);glass(955+54*sin(T*1.44),390+73*cos(T),1.18);break;
 case 23:desk(ocean);subhead("Match the check to the task");
 taskRow(332,"Fact","Is it accurate?",131.5,butter);
 taskRow(441,"Draft","Is it clear?",133.61,mint);
 taskRow(550,"Plan","Will it work?",135.54,peach);break;'''),('paper(930,358','paper(930,414'),('window(919,369,543,404','window(919,411,543,365'),('page(919,407,1.44','page(919,443,1.37'),('357+57*cos(T)','402+57*cos(T)'),('monitor(924,364,1','monitor(924,397,.98'))
edit('validate.py',('6210','6226'),('25.915,60.782','25.915,38.741,61.301'))
p=Path('render.sh');p.write_text(re.sub('boundary ([0-9]+):',lambda m:'boundary '+str(int(m[1])+16*(int(m[1])>1035))+':',p.read_text()))
p=Path('sample.py');s=p.read_text();p.write_text(s[:s.index('times=')]+'''times=[38.2,105.8,112.9,116.4,120.5,124.9,131.4,137.7,143.55,150.6,157.35,164.99,168.8,171.99,181.45]
'''+s[s.index('im=Image'):])
