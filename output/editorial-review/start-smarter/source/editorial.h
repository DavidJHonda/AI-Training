// Source material for the seven private review copies. All cues here use the edited clock.
const C navy=0x161d39,paper=0xfff9ea,muted=0x565771,rust=0xb02c36, ocean=0x145a59;
void left(string s,double x,double y,double size,C col=ink,int font=BOLD,double w=1100){txt(s,x,y,size,col,font,w,0);}
void accent(double x,double y,double w,double a,C c=butter,double h=42){
 double f=e(a,.45);if(f>0)rr(x+w*f*.5,y,w*f,h,5,c);
}
void rule(double x,double y,double w,C c=0xc7c4c0){line(x,y,x+w,y,c,2);}
void eyebrow(string s,double x,double y,C c=teal,double w=555){left(s,x,y,24,c,MONO,w);}
void posterArt(double x,double y,double z,double rot,double edit){
 push(x,y,z,rot);
 label(0,0,316,394,2,white,4,8);
 push();clip(-145,-184,290,368);
 rect(-145,-184,290,368,0x23459d);
 for(int j=0;j<17;j++){push(33,40,1,360.*j/17);path(0,0);L(-33,380);L(33,380);paint(0x3357bb);end();}
 double v=edit;
 push(12+22*v,3+44*v,1,20*v);
 dot(0,0,129,ink);for(int j=0;j<8;j++){pen(j%2?0x3f3652:0x685f7a,2);CGContextStrokeEllipseInRect(g,CGRectMake(-118+6*j,-118+6*j,236-12*j,236-12*j));}
 dot(0,0,52,coral);dot(0,0,12,cream);end();
 push(0,-147,1-0.33*v);
 txt("SPRING SHOW",0,0,36,white,HEAVY,255);end();
 push(0,30-104*v,.33+.67*v,-6*v);title("LIVE",0,0,98,butter,FAT,259);end();
 rr(0,146,290,76,0,mint);
 txt("FRIDAY   /   7 PM",0,145,18+13*v,ink,HEAVY,268);
 end();end();
}
void publish(){
 if(T<66.9){
  bg(0x192b4b,2);double slide=e(50.3,1),next=e(58.05,1);
  string cap=T<51?"The printing press":T<58.6?"The drafting table":"Desktop publishing";
  left(cap,70,166,54,white,HEAVY,975);
  for(int j=0;j<3;j++){C c=j==0||j==1&&slide>.55||j==2&&next>.55?butter:0x67799b;rr(1084+47*j,165,36,10,5,c);}
  push(-1280*(slide+next),0);
  press(318,416,.91,T-47,true);
  for(int k=0;k<3;k++){
    double f=e(47.3+.5*k,.72);if(!f)continue;
    page(323+f*(425+151*k),530-109*f,.22+f*1.11,white,5*(k-1));
  }
  txt("Make more copies.",910,603,38,butter,SERIF);
  push(1280,0);label(350,436,515,384,4,paper);
  for(int j=0;j<7;j++)line(131,296+j*43,563,296+j*43,0xb1c5d9,2);
  double a=sat((T-51.4)/5.15);
  for(int j=0;j<5;j++){
   double k=sat(5*a-j); if(k>0)line(138,317+j*54,138+(j%2?300:400)*k,317+j*54,blue,5);}
  double q1=min(4.,floor(a*5));double yy=317+54*q1;
  rr(349,yy+25,458,41,3,butter,ink,3);for(int j=0;j<40;j++)line(134+j*11,yy+7,134+j*11,yy+(j%5?16:25),ink,2);
  pencil(138+(int(q1)%2?300:400)*sat(5*a-q1),yy,1,33);
  left("Every line",723,352,69,white,HEAVY);left("by hand.",723,442,75,butter,SERIF);end();
  push(2560,0);
  mac(343,410,.95,e(59.25,1.25));
  for(int j=0;j<3;j++){
   double p=e(61.21+.83*j,.91);if(p>0)posterArt(340+(408+110*j)*p,380+16*abs(j-1),.24+.56*p,(-15+15*j)*p,0);
  }
  txt("Design a poster at home.",888,607,37,butter,SERIF,660);
  end();end();
  return;
 }
 // The same gig moves into a student’s poster editor. Only the hierarchy changes.
 bg(0x141c31);rect(0,80,1280,72,0x27314e);dot(54,116,10,mint);
 left("SPRING SHOW    /    POSTER STUDIO",82,116,23,white,MONO);
 left(T<73.7?"Working with AI":"Design review",950,116,27,mint,HEAVY,290);
 double change=e(70.24,.82);
 for(int j=0;j<2;j++){
  double x=252+j*447;
  txt(j?"Your edit":"AI draft",x,197,28,j?mint:cream,HEAVY);
  posterArt(x,424,.98,0,j?change:0);
 }
 if(T<73.6){
  double f=e(67.8,.48);if(f>0){push(0,0);alpha(f*(1-e(71.6,.74)));pen(mint,4);
   double w=112+147*change,h=45+63*change,y=453-101*change;
   CGContextStrokeRect(g,CGRectMake(699-w/2,y-h/2,w,h));for(int a:{-1,1})for(int b:{-1,1})rr(699+a*w/2,y+b*h/2,12,12,1,white,ink,2);
   cursor(699+w/2,y+h/2,.68);end();}
  eyebrow("YOUR CALL",923,252,butter);left("What should",923,320,40,white,HEAVY,324);left("stand out?",923,374,42,white,HEAVY,324);
  if(T>70.44){accent(916,468,310,70.44,mint,59);if(T>70.82)left("The event.",939,468,38,ink,HEAVY,279);}
  if(T>71.26){accent(916,541,310,71.26,mint,59);if(T>71.6)left("The time.",939,541,38,ink,HEAVY,276);}
 }else{
  eyebrow("AI CAN HELP",923,237,butter);left("Try a draft",923,296,43,white,HEAVY,311);left("sooner.",923,349,43,white,HEAVY);
  if(T>74.56){eyebrow("YOU DECIDE",923,441,mint);left("What’s worth",923,500,42,white,HEAVY,320);left("keeping?",923,552,42,white,HEAVY);}
  if(T>76.4){push();alpha(e(76.4,.38));bg(sea,2);title("Why start now?",640,390,85);end();}
 }
}
void data(){
 if(T>120){
  T+=160./30+36.39;
  comparison();
  // Leave on the same three-colour wipe as the original close.
  if(T>=253.22){
   push(-1160+3590*q((T-253.48+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
  }
  return;
 }
 bg(plum,2);
 double f=e(84.16,.49);
 if(f>0){
  push(0,30*(1-f));alpha(f);
  left("TRAINING",75,162,26,butter,MONO);
  left("The model learns patterns from examples.",75,233,51,white,HEAVY,1130);
  for(int k=0;k<3;k++){if(T>85.02+k*.33){enter(155+k*94,407,85.02+k*.33,(k-1)*9,.96);page(0,0,1,accents[k]);end();}}
  if(T>86.1){arrow(459,403,96*e(86.1,.45),0,cream,6);cog(691,403,pop(86.48)*1.0,butter,17*T);}
  if(T>87.45){arrow(822,403,81*e(87.45,.45),0,cream,6);enter(1065,403,87.85);rr(0,0,229,105,23,mint,ink,4);txt("Reply",0,0,43,ink,HEAVY);end();}
  end();
 }
 if(T>=90.3){
  accent(75,580,1129,90.3,butter,74);
  if(T>=90.72)txt("People write the training code.",640,580,43,ink,HEAVY,1060);
  if(T>=93.42)txt("They don’t write each answer.",640,651,36,white,BOLD);
 }
}

// A conversation as evidence. Do not pass a reconstructed comment off as a screenshot.
void room(){
 if(T<82){
  bg(plum,2);
  push(0,40*(1-e(73.14,.6)));alpha(e(73.14,.6));
  label(331,270,421,106,11,white);label(945,270,448,106,11,mint);txt("你好吗？",331,268,53,ink,ZH);txt("我很好，谢谢！",945,268,51,ink,ZH);
  arrow(575,270,107,0,butter,7);
  txt("How are you?",331,363,30,white,BOLD);txt("I’m fine, thank you!",945,363,30,white,BOLD);
  end();
  if(T>73.64){enter(640,481,73.64);txt("A convincing answer alone",0,0,63,white,HEAVY);end();}
  if(T>74.7){enter(640,566,74.7);txt("doesn’t prove understanding.",0,0,63,butter,SERIF,1132);end();}
  if(T>77.4){double a=e(77.4,.84);line(505,609,505+600*a,607,mint,7);}
  return;
 }
 bg(0xf4ead9);
 rect(0,80,1280,73,navy);
 left("SEARCH    /    FOOD",53,117,24,mint,MONO);left("Check the context",909,117,30,cream,HEAVY,334);
 double r=e(92.42,.48);
 pizza(217,365,.91,-12+36*e(88.34,3.15));if(r>0)cross(309,431,4*r,rust);
 if(T<92.22){
  txt("How do I keep cheese",803,320,50,ink,HEAVY,812);
  txt("from sliding off my pizza?",803,390,50,ink,HEAVY,818);
  return;
 }
 left("How do I keep cheese from sliding off my pizza?",405,203,38,ink,HEAVY,820);
 rule(405,244,822);
 eyebrow("AI ANSWER",405,284,blue);
 if(T>92.65){
  left("The AI suggested glue.",405,340,45,ink,HEAVY,777);
  rr(216,549,331,68,10,rust);txt("Do not try this.",216,549,33,white,HEAVY,304);
 }
 if(T>=94.04){
  double f=e(94.04,.44);push(0,38*(1-f));alpha(f);
  rr(813,473,824,183,15,paper,ink,3);rect(405,424,9,112,0xed663f);
  eyebrow("REDDIT REPLY   /   PARAPHRASED",445,427,rust,694);
  if(T>100.3)accent(442,485,484,100.3,0xffdc72,46);
  left("Mix glue into the sauce",450,485,39,ink,BOOK,518);
  left("to keep the cheese in place.",450,534,38,ink,BOOK,703);
  if(T>98.75){push(1100,428,pop(98.75),-5);rr(0,0,163,55,7,rust);txt("A JOKE",0,0,29,white,HEAVY);end();}
  end();
  string note=T<97.9?"Would you take that reply seriously?":T<105.8?"The writer made a joke sound like advice.":T<111?"The AI found the words and missed the joke.":"The Reddit comment was real. The cooking advice was not.";
  rr(640,626,1190,73,10,T<97.9?butter:navy);txt(note,640,626,35,T<97.9?ink:white,HEAVY,1136);
 }
}
void later(int);
void revision(int i){
 if(i==2)publish();else if(i==3)data();else if(i==5)room();else later(i);
}
#include "more.h"
