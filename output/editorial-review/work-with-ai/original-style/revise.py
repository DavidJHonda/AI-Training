from pathlib import Path
A=Path('../../../work-with-ai-animated')
st=(A/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','')
Path('studio.h').write_text(st)
s=(A/'where-ai-works-best/lesson.h').read_text()
def replace(a,b,contents):
 global s
 s=s[:s.index(a)]+contents+s[s.index(b,s.index(a)):]
replace('vector<double> starts','void draw', '''// Keep the published clock for the original animation cues.
// The edit clock is converted once in stage.h.
vector<double> starts={0,9.73,14.43,25.14,31,37,45.6,50.1,57.6,67,72,75.3,82,87.7,93.45,99,106.7,109.9,117.55,121.8,124.36,130.25,140.3,148.56,157.25,164.33};
vector<double> wipes={14.43,50.1,57.6,75.3,93.45,109.9,130.25,164.33};
void draft(double x,double y,bool repair){
 double p=repair?e(39.96,.79):0;
 double apart=repair?e(39.5,.46)*(1-e(40.75,.46)):0;
 push(x,y,1,3);
 notebook(0,0,524,357,white);
 txt(repair && T>=41?"Revised order":"First draft",0,-100,43,ink,HEAVY);
 const string lines[]={"Conclusion","Example","Explanation"};
 for(int i=0;i<3;i++)line(-232,3+72*i,232,3+72*i,0xc7d0dd,2);
 for(int i=0;i<3;i++){
  double y=-23+72*i+(i==0?144:-72)*p;
  double x=(i==0?153:-144)*apart;
  push(x,y,1-.21*apart,0);
  if(apart>0)rr(0,0,353,65,9,i==0?butter:white,ink,2);
  dot(-148,0,23,accents[(i+2)%3],ink,3);
  txt(to_string((i+2)%3+1),-148,0,29,ink,HEAVY);
  txt(lines[i],22,0,35,ink,HEAVY,226);end();
 }
 if(!repair){strike(15,-23,229,26.2);ring(0,49,190,36,28.0);}
 else if(T<39.5)ring(0,-23,185,35,37.9);
 end();
 if(repair && T>=41)stamp("REORDERED",952,568,41.45,teal,.82);
 else if(!repair || T<39.5)pencil(1109-67*sin(T),532,.75,29);
}
''')
replace(' case 1:', ' case 4:', ''' case 1:wipeText("AI does some things","better than others.",t,indigo);break;
 case 2:
 if(T<20.86){
  desk(ocean);split("Building","this course","",t);
  monitor(919,358,1.05,"Course code",T<18.15?"<button>":"Next lesson →",T<18.15?16.68:18.15);
  stamp("A+",1093,479,19.72,teal,1.25);
 }else{
  desk(brick);split("Drafting","the lessons","",21.9);
  paper(915,379,"Lesson draft",{"Conclusion","Example","Explanation"},{21.9,22.39,22.88},516,35);
  stamp("C−",1121,208,24.02,russet,1.22);
 }
 break;
 case 3:case 5:desk(brick);split(k==3?"Right ideas?":"Does the",k==3?"Right order?":"lesson flow?","",t);
 draft(922,372,k==5);break;
''')
s=s.replace('case 6:ending("Same AI.","Different jobs.","Different results.",t);break;', 'case 6: // Hold the corrected page through the end of the sentence.\n desk(brick);split("Does the","lesson flow?","",37);draft(922,372,true);break;')
s=s.replace('tag("01",152,163,32);','tag("01",127,163,32);')
s=s.replace('note(344,490,"2 cells","",lav,4,290);','double p=e(68.4,1.1);note(344+199*p,490-32*p,"2 cells","",lav,4-10*p,270);')
s=s.replace('routeLine(522,361,112,0,t+.45,.6);paper(940,365,k==9?', 'routeLine(503,340,121,0,t+.45,.6);paper(960,365,k==9?')
s=s.replace('{"Mitosis","Cell division","Two new cells"}','{"Mitosis","Cell division","2 cells"}')
s=s.replace('{t+1,t+1.5,t+2},496);break;', '''{t+1,t+1.5,t+2.55},496);
 if(k==9){ring(970,487,109,35,70.15);}break;''')
s=s.replace('if(k==13&&T<90.6)k=11;', 'if(k==13)k=12;')
s=s.replace('if(k==12){ring(640,395,184,119,83);reveal("Try another version",640,579,580,84.4);}', 'if(k==12){ring(640,395,184,119,83);reveal("Try another version",640,579,580,84.4);}')
s=s.replace('desk(grape);head("Work through problems",167,58);tag("04",145,164,32,peach);', 'desk(grape);head("Work through problems",174,64);tag("04",122,171,36,peach);')
replace(' case 19:', ' case 21:', ''' case 20:desk(teal);split("Trip on","a budget",T<127.7?"$30 to spend":"I’ll take the bus.",T<127.7?123.6:126.8);
 paper(937,365,"Compare routes",{"Train   $42","Bus   $25","$5 left"},{124.65,125.45,128.1},496);
 ring(956,414,158,36,126.62);break;
''')
s=s.replace('case 21:case 22:', 'case 21:').replace('chips(k==21?vector<string>{"Training","Examples","Patterns"}:vector<string>{"Code","Essays","Emails","Conversations"}','chips(vector<string>{"Training","Examples","Patterns"}')
s=s.replace('default:ending("AI does some things","better than others.","“Can try” is not “built for.”",t);','default:ending("Same AI.","Different jobs.","Different results.",t);')
# The essay examples are visible while the narrator asks for variations.
replace(' case 11:', ' case 14:', ''' case 11:case 12:desk(indigo,1);tag("02",149,165,32,mint);head("Explore possibilities",167,58);
 for(int j=0;j<3;j++){double u=77.7+j*.74,x=260+j*380;if(T<u)continue;enter(x,395,u,3-j*3);note(0,0,vector<string>{"A story","A question","A surprise"}[j],"essay opener",accents[j],0,323);end();}
 if(k==12){ring(640,395,184,119,83);reveal("Try another version",640,568,580,84.4);}break;
''')
s=s.replace('vector<string>{"Deadline","Word limit","Who can apply"}','vector<string>{"Due May 1","500 words max","Check page 2"}').replace('if(k==15)ring(947,476,158,34,103.4);','if(k==15){tag("SAMPLE",305,564,28,butter);ring(947,406,129,33,103.4);}')
s=s.replace('paper(937,365,"Compare routes"', 'paper(937,365,"$30 budget"').replace('T<127.7?"$30 to spend":"I’ll take the bus."','T<127.7?"Which route?":"I’ll take the bus."')
Path('lesson.h').write_text(s)
