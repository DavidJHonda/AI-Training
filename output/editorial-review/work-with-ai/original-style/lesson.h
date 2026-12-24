// A working test bench. Reuse the same objects as each job changes.
// Keep the published clock for the original animation cues.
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
void draw(int k,double t){
 switch(k){
 case 0:desk();split("What would","you ask?","",t);monitor(930,339,1.06,"AI",T<3?"Ask anything":T<5.7?"Essay ideas":T<6.9?"Plan my week":T<7.8?"Write code":"Draw an image",T<3?0:T<5.7?3:T<6.9?5.7:T<7.8?6.9:7.8);cursor(1030+37*sin(T),405+12*cos(T*2));break;
 case 1:wipeText("AI does some things","better than others.",t,indigo);break;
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
 case 4:desk(teal);split("Does this","button work?","",t);window(924,355,520,344,"Course page");balloon(925,380,274,T<34?"Next lesson":"Loaded",T<34?butter:mint);
 cursor(1131-166*e(32,1.9),551-160*e(32,1.9));if(T>34)tick(745,380,1.13);break;
 case 6: // Hold the corrected page through the end of the sentence.
 desk(brick);split("Does the","lesson flow?","",37);draft(922,372,true);break;
 case 7:desk(grape);split("Four shapes","of work","",t);tiles(929,375,1.18,t);break;
 case 8:desk(teal);tag("01",127,163,32);head("Reshape your material",172,57);for(int j=0;j<3;j++)page(264+30*j,360,1.28,white,-13+j*13);
 routeLine(464,364,285,0,60.6,1.4);bound(964,364,1,mint,"Guide",4);reveal("Same meaning. New format.",640,569,746,63.9);break;
 case 9:case 10:desk(ocean);if(k==9){note(264,282,"mitosis!","cell splits",butter,-7);double p=e(68.4,1.1);note(344+199*p,490-32*p,"2 cells","",lav,4-10*p,270);}else{pulse(289,361,1.75,mint);tag("VOICE MEMO",282,541,28);}
 routeLine(503,340,121,0,t+.45,.6);paper(960,365,k==9?"Study guide":"To do",k==9?vector<string>{"Mitosis","Cell division","2 cells"}:vector<string>{"Book the gym","Print flyers","Invite teams"},{t+1,t+1.5,t+2.55},496);
 if(k==9){ring(970,487,109,35,70.15);}break;
 case 11:case 12:desk(indigo,1);tag("02",149,165,32,mint);head("Explore possibilities",167,58);
 for(int j=0;j<3;j++){double u=77.7+j*.74,x=260+j*380;if(T<u)continue;enter(x,395,u,3-j*3);note(0,0,vector<string>{"A story","A question","A surprise"}[j],"essay opener",accents[j],0,323);end();}
 if(k==12){ring(640,395,184,119,83);reveal("Try another version",640,568,580,84.4);}break;
 case 14:case 15:case 16:desk(pine);tag("03",150,159,32,lav);head("Find what matters",163);if(k==16){page(312,401,1.93);page(956,401,1.93);tag("Argument A",300,417,31);tag("Argument B",953,417,31,mint);routeLine(489,403,284,0,t,.8);}
 else{for(int j=-2;j<3;j++)page(310+j*42,397,1.68,white,j*7);glass(320+64*sin(T*1.7),404+54*cos(T),1.05);
 paper(924,429,k==14?"Key points":"Scholarship",k==14?vector<string>{"Main idea","Evidence","Conclusion"}:vector<string>{"Due May 1","500 words max","Check page 2"},{t+.5,t+1.3,t+2.2},514,34);if(k==15){tag("SAMPLE",305,564,28,butter);ring(947,406,129,33,103.4);}}break;
 case 17:desk(grape);head("Work through problems",174,64);tag("04",122,171,36,peach);chips({"Goal","What you know","Obstacle"},{110.45,113.85,115.75},429);break;
 case 18:steps("Break it down",{"Steps","Options","Compare"},{117.5,119.3,120},t,teal);break;
 case 20:desk(teal);split("Trip on","a budget",T<127.7?"Which route?":"I’ll take the bus.",T<127.7?123.6:126.8);
 paper(937,365,"$30 budget",{"Train   $42","Bus   $25","$5 left"},{124.65,125.45,128.1},496);
 ring(956,414,158,36,126.62);break;
 case 21:desk(blue);head("Vast exposure");for(int j=0;j<7;j++){double a=t+j*.48;enter(190+150*j,392,a-.4,9*sin(j+T*.5));page(0,0,1.22,white);end();}
 chips(vector<string>{"Training","Examples","Patterns"},{t+.4,t+1.7,t+3.5,t+4.6});break;
 case 23:desk(brick);split("A strong","start","Does it fit?",153.4);page(931,365,2.35,white,5,e(t,3));glass(886+89*sin(T),348+66*cos(T),1.16);break;
 case 24:steps("Your judgment",{"Check facts","Check context","Decide"},{157.2,160.5,162.4},t);break;
 default:ending("Same AI.","Different jobs.","Different results.",t);
 }
}
