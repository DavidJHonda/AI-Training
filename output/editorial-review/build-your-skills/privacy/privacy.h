// Times below 105.1 are on the retained track. After the seam, use pickup-relative seconds.
#include "numbered_heading.h"
namespace privacy {
void essay(){
 desk(indigo); head("You asked for feedback",145,55);
 double f=e(4.45,.75);
 for(int i=0;i<2;i++){
  if(i&&!f)continue;
  push(i?1525-590*f:640-295*f,408,1,i?2:-2);
  notebook(0,0,532,294,i?cream:white);
  txt(i?"A friend’s essay":"Your essay",0,-79,38,ink,HEAVY);
  for(int j=0;j<3;j++)line(-220,16+j*48,220,16+j*48,0xbfb9cb,2);
  if(!i){
   if(T>4.6)rect(-221,-28,442*e(4.6,.58),90,butter);
   txt("It started on a rainy",0,-5,34,ink,BOOK);
   txt("Tuesday at the pool.",0,43,34,ink,BOOK);
  }
  end();
 }
 if(T>5.26){
  double p=e(5.26,1.04);push(345+590*p,427-89*sin(pi*p),1+.08*sin(pi*p),-2+4*p);
  rr(0,0,454,98,6,butter,ink,3);txt("It started on a rainy",0,-24,34,ink,BOOK);
  txt("Tuesday at the pool.",0,24,34,ink,BOOK);end();
 }
}
void opening(){
 if(T<9.05){essay();return;}
 if(T<13.5){draw(1,9.05);return;}
 if(T<22.3){
  desk(pine); head("If your name goes on it…",154,56);
  for(int i=0;i<3;i++){
   double t=vector<double>{15.1,18.85,20.4}[i];if(T<t)continue;
   enter(640,290+i*123,t);
   pointNumber(i+1,-421,0,36);
   txt(Words{"What did you create?","How did AI help?","Did you follow the rules?"}[i],-348,0,48,cream,HEAVY,824,0);end();
  }return;
 }
 if(T<27.08){
  desk(indigo,1);head("Where’s the learning?",171);
  card(339,400,546,255,"Build a skill",{"Ask for feedback.","Try a revision."},22.2,mint,-2);
  card(939,400,546,255,"Skip the practice",{"Have AI do","the assignment."},24.55,peach,2);return;
 }
 if(T<50.84){
  desk(ocean);head("Using AI in school",159,58);
  double timings[]={27.08,35.45,43.12,50.84};
  for(int i=0;i<3;i++){
   double t=timings[i];if(T<t)continue;
   double x=240+i*400;
   card(x,391,370,296,Words{"Acceptable","Follow the rules","Unacceptable"}[i],
    vector<Words>{{"Practice.","Get feedback.","Revise your work."},{"Check the policy.","Disclose your use."},{"Claim AI’s work.","Use it when banned."}}[i],
    t-.12,vector<C>{mint,butter,peach}[i],0,1.62);
   if(T<timings[i+1])arrow(x,618,0,-50-6*sin(3*T),cream,8);
  }return;
 }
 if(T<58.4){
  desk(brick);head("What did you skip?",193);row({"AI draft","Your practice","Submit"},397,50.8,.45);
  strike(640,397,314,54.1);return;
 }
 if(T<68.83){
  slide("Permission","to use AI","Keep a record",64.1,teal);folder(929,395,.99,"Class policy",59.35);stamp("ALLOWED",913,450,60.65,sea,.87);return;
 }
 if(T<84){
  desk(indigo);
  int k=T<73.15?0:T<78.4?1:2;
  double t=vector<double>{68.83,73.15,78.4}[k];
  numberedHeading(k+1,Words{"Understand it","Show your process","Explain AI’s role"}[k],159);
  if(!k){notebook(338,407,340,273);txt("Why?",338,399,64,ink,SERIF);pencil(454,454,1.38,31-6*sin(T*2));}
  if(k==1)folder(337,445,.95,"Drafts",t+.32,butter);
  if(k==2)handset(340,408,.82,"Feedback",{"Your draft","AI feedback","Your edits"},t+.15);
  enter(873,408,t+.88);
  txt(Words{"Explain your ideas","Keep drafts, sources","Say what you did"}[k],0,-35,47,cream,BOLD,604);
  txt(Words{"and choices yourself.","and AI conversations.","and how AI helped."}[k],0,35,47,mint,HEAVY,597);end();return;
 }
 if(T<87.9){
  desk(pine,1);title("If your name is on the work,",640,298,63,cream,HEAVY,1144);
  title("you own how it was made.",640,414,65,butter,SERIF,1144);return;
 }
 if(T<92.7){
  desk(indigo);title("Honesty",345,304,66,butter);txt("What do I claim?",345,412,49,white,BOLD);
  if(T>90.06){enter(936,304,90.06);title("Privacy",0,0,66,mint);txt("What do I reveal?",0,108,49,white,BOLD);end();}
  return;
 }
 if(T<100.95){chat("A new chat","Help me improve my percentage.","Which percentage?",92.7,97.32,"",0,teal);return;}
 desk(ocean);head("Same word, different goals",155,56);
 ball(323,363,.88,100.95);bookT(938,359,.81,"Physics",butter,7);
 chips({"Free throws","Physics grade"},{101.72,103.42},568);
}
void grades(double x,double y,double size,double t,bool alert){
 push(x,y,size);rr(0,0,700,420,26,ink);
 dot(0,-197,5,sky);rr(0,4,656,365,13,white);
 rr(0,-130,640,81,9,indigo);txt("Sam Lee",-176,-130,38,white,HEAVY);
 txt("Student ID 04821",128,-130,32,white,MONO,346);
 for(int j=0;j<3;j++){
  double a=-42+88*j;
  if(j==0)rr(0,a,635,79,8,butter);
  txt(Words{"Physics","English","Art"}[j],-283,a,39,ink,HEAVY,205,0);
  rr(55,a,227,17,8,0xdedfe5);double d=227*vector<double>{.82,.88,.94}[j]*ramp(t+j*.14,.7);
  if(d>0)rr(-59+d/2,a,d,17,8,j?grape:teal);
  txt(Words{"82%","88%","94%"}[j],246,a,40,ink,HEAVY);
 }
 rr(0,209,783,34,15,ice,ink,6);rr(0,201,113,11,5,smoke);
 if(alert){
  if(T>t+6)ring(-178,-132,120,39,t+6,butter);
  if(T>t+7.3)ring(128,-132,176,39,t+7.3,butter);
  if(T>t+9.05)ring(242,90,76,87,t+9.05,russet);
 }
 end();
}
void question(int n,C c){
 desk(c);
 numberedHeading(n,Words{"What does AI actually need?","Who am I sharing it with?","What could happen if this got out?"}[n-1],149);
}
void physics(){
 question(1,teal);
 if(T<29){
  // Equal time ticks on a moving ball get farther apart as it speeds up.
  for(int j=0;j<2;j++){
   double y=278+j*104;
   txt(j?"Speeding up":"Steady speed",370,y,37,white,HEAVY,285,1);
   line(416,y+29,1147,y+29,cream,4);
   double p=sat((T-18.3)/3.65);
   for(int k=0;k<5;k++){
    double u=k/5.;if(u>p)break;
    dot(444+665*(j?u*u:u),y,9,cream);
   }
   push(444+665*(j?p*p:p),y,1,p*990);
   dot(0,0,26,j?butter:mint,ink,4);line(-24,0,24,0,ink,3);end();
  }
  if(T>21.3){enter(640,530,21.3,-1);balloon(0,0,1055,"“I keep mixing up speed and acceleration.”",cream,44);end();}
 }else{
  for(int j=0;j<3;j++){
   double a=vector<double>{33.9,30.6,32.05}[j];if(T<a)continue;
   double x=257+j*383;
   enter(x,370,a,j-1);notebook(0,0,329,236,j==0?mint:j==1?white:butter);
   txt(Words{"Current grade","Final weight","Goal"}[j],0,-41,34,ink,HEAVY,286);
   txt(Words{"82%","20%","85%"}[j],0,48,77,ink,HEAVY);end();
  }
  txt("What do you need on the final?",640,375+196*e(29.9,.7),48,cream,HEAVY);
 }
}
void aid(){
 question(2,indigo);double p=e(43.6,1.15);
 push(640-322*p,409,1-.15*p,-2-3*p);
 label(0,0,695,393,15,white,6,10);
 rr(0,-137,660,77,8,teal);txt("College financial aid",0,-138,42,white,HEAVY);
 txt("Social Security number",-285,-48,34,ink,BOLD,531,0);
 for(int i=0;i<9;i++){double x=(i-4)*54+((i<3)?-24:i<5?0:24);rr(x,12,46,52,5,ice,ink,3);if(T>39.6+i*.12)dot(x,12,9,ink);}
 line(-293,68,293,68,smoke,2);
 rr(0,125,618,70,8,butter);txt("Who’s a FAFSA contributor?",0,125,37,ink,HEAVY,577);
 end();
 if(T>43.62){
  enter(945,407,43.7);
  window(0,0,540,307,"AI chat");
  if(T>46.75){
   double k=e(46.75,1.03);
   push(-617*(1-k),105-87*k-150*sin(pi*k),.91+.09*k,-5*(1-k));
   label(0,0,480,139,21,butter);txt("Who’s a FAFSA",0,-29,35,ink,HEAVY);txt("contributor?",0,28,35,ink,HEAVY,433);end();
  }end();
 }
}
void friendChat(){
 question(3,pine);
 double p=e(55,.83);
 push(640-296*p,416,.95,-4);
 label(0,0,428,464,41,ink);rr(0,0,400,437,31,white);
 rr(0,-195,90,13,6,ink);txt("Jordan",0,-145,34,ink,HEAVY);
 rr(-15,-54,322,86,20,lav);txt("Can we talk?",-15,-54,37,ink,BOLD);
 rr(-14,72,334,131,21,ice);txt("Please keep this",-14,47,34,ink,BOLD);txt("between us.",-14,99,34,ink,BOLD);
 rr(0,189,118,8,4,ink);end();
 if(T>55){
  enter(910,404,55);window(0,0,565,341,"Chat history");
  txt("Physics final",-227,-48,36,smoke,BOLD,446,0);
  line(-229,1,226,1,lav,3);
  rr(0,79,491,109,14,lav);
  if(T<60.18)txt("Help with a reply",-223,80,37,ink,BOLD,448,0);
  else {txt("“Please keep this",0,53,36,ink,BOOK);txt("between us.”",0,103,36,ink,BOOK);}
  if(T<60.85){cursor(232-53*e(59.17,.94),114-32*e(59.17,.94),.81-.13*beat(60,.35));}
  end();
 }
}
void safeguards(){
 desk(ocean);
 if(T<75.6){
  lead("Keep it","private",309,355,477,81);
  push(877,380,1,-3);
  double p=e(66,1);
  path(-99,-62);L(-99,-109+63*p);B(-99,-260+63*p,99,-260+63*p,99,-109+63*p);L(99,-53+63*p);stroke(ink,43);
  path(-99,-62);L(-99,-109+63*p);B(-99,-260+63*p,99,-260+63*p,99,-109+63*p);L(99,-53+63*p);stroke(white,29);
  label(0,35,424,278,33,butter,6,9);
  if(T<69.6){dot(0,7,34,ink);rr(0,59,30,81,8,ink);}
  for(int i=0;i<4;i++)if(T>=69.6+i*1.31){enter(0,-50+i*57,69.6+i*1.31);txt(Words{"Passwords","Sign-in codes","Account numbers","ID numbers"}[i],0,0,36,ink,HEAVY,388);end();}
  end();
 }else{
  handset(343,359,1.14,"Jordan",{"Can we talk?","Keep this","between us."},75.5);
  title("Your friend’s",897,283,66,cream,HEAVY,560);
  title("private message",897,370,60,butter,SERIF,580);
  reveal("Keep it between you.",900,497,530,77.2,mint,-2,40);
 }
}
void closing(){
 desk(0x142947);
 title("Own what you submit.",640,243,75,cream,HEAVY,1162);
 if(T>=89.8){enter(640,354,89.8);title("Check what you share.",0,0,73,mint,HEAVY,1160);end();}
 if(T>=91.8){enter(640,508,91.8,-1);txt("Is the help worth what you’re sharing?",0,0,53,butter,SERIF,1176);end();}
}
void pickup(){
 if(T<13){
  desk(ocean);double p=e(1.18,.78);
  double k=e(0,.69);
  push(938-636*k-540*p,367,1,2-4*k);bookT(0,0,.81+.29*k,"Physics",butter,5);end();
  grades(1650-730*k-280*p,375,.75+.34*p,0,true);
  if(T>3.34&&T<5.23)cursor(1180-199*e(3.34,.9),560-109*e(3.34,.9),1-.16*beat(4.12,.26));
  if(T>=4.2&&T<4.55){push();alpha(.6*(1-e(4.2,.34)));rect(0,0,1280,720,white);end();}
 }else if(T<17){
  desk(indigo);title("Before you hit send…",640,291,74);
  if(T>14.35)for(int j=0;j<3;j++){double t=14.35+j*.32;if(T>=t){enter(480+160*j,462,t);pointNumber(j+1,0,0,55);end();}}
 }else if(T<37.3)physics();
 else if(T<52.1)aid();
 else if(T<64.7)friendChat();
 else if(T<79.3)safeguards();
 else if(T<87.9){
  desk(ocean);
  double p=e(81.65,1.12);
  push(640,416,1.06);
  clip(-325,-84-130*p,650,85+312*p);grades(0,0,1,73,false);end();
  head(p<.5?"One grade":"A whole screenshot",136,51);
  if(T>84)line(355,308,355+570*e(84,.62),308,butter,6);
 }else closing();
}
}
void scene(){
 if(T<105.1)privacy::opening();
 else {T=round((T-105.1)*30)/30.;privacy::pickup();}
}
