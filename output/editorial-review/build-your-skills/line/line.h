#include "numbered_heading.h"
namespace ethics {
void effects(){
 desk(berry);head("What can be affected?",158,58);
 for(int i=0;i<3;i++){
  double t=47.7+i*.78;if(T<t)continue;
  enter(245+i*395,378,t-.16,0,1+.04*beat(49.15+i*.8));
  if(!i){
   push(0,0,1,-6);label(0,3,246,151,17,russet);
   for(int j=0;j<3;j++){push(-10, -67+43*e(48.1+j*.25,.9),1,j*12-12);label(0,0,164,82,4,mint,4,2);dot(0,0,30,sea);txt("$",0,0,42,cream,HEAVY);end();}
   label(0,19,251,126,14,peach);rr(98,16,68,49,8,butter,ink);dot(87,16,8,ink);end();
  }else if(i==1){
   push(0,0,1+.05*sin(7*T));path(0,105);Q(-168,-7,-93,-80);Q(-47,-122,0,-60);Q(47,-122,93,-80);Q(168,-7,0,105);paint(coral,ink,8);
   path(-127,0);L(-40,0);L(-20,-32);L(5,33);L(31,-8);L(43,0);L(125,0);stroke(white,9);end();
  }else{
   for(int j=0;j<2;j++){int a=j?1:-1;push(a*(35+18*e(49.9,.86)),a*43);label(0,0,162,83,20,j?lav:cream);path(28*a,38);L(58*a,61);L(51*a,38);paint(j?lav:cream,ink,4);for(int k=-1;k<=1;k++)dot(32*k,0,9,ink);end();}
  }
  title(Words{"Finances","Health","Relationships"}[i],0,176,43,cream,HEAVY,365);end();
 }
}
void history(){
 desk(ocean);head("Every bet leaves a record",153,56);
 double slide=e(55.7,.85);
 push(640-301*slide,409,1.14-.14*slide,-2);
 label(0,0,511,353,16,white);txt("Betting history",0,-124,41,ink,HEAVY);
 for(int j=0;j<3;j++){
  if(T<52.65+j*.85)continue;
  int y=-49+77*j;txt(Words{"Mon","Tue","Wed"}[j],-185,y,31,ink,HEAVY);
  for(int k=0;k<1+j*2;k++){double x=-97+45*k;
   double v=e(52.65+j*.85+k*.12,.32);
   if(v)rr(x,y,33*v,(28+9*j)*v,5,j==2?coral:blue);}
  txt(Words{"−$5","−$20","−$50"}[j],167,y,32,russet,HEAVY);
 }
 end();
 for(int j=0;j<3;j++){
  double t=vector<double>{57.0,60.9,62.55}[j];if(T<t)continue;
  enter(937,287+115*j,t);tile(0,0,Words{"How often?","How much per bet?","How much lost?"}[j],525,accents[j],91,37);end();
 }
}
void decision(){
 if(T<73.2){
  desk(indigo);head("Same history. Two possible goals.",165,55);
  folder(318,413,.91,"Betting history",65);
  if(T>67.2){arrow(567,381,105*e(67.2,.5),0,cream,7);enter(953,397,67.35);
   title("Who might lose",0,-65,48,white);title("more after",0,0,50,butter,SERIF);title("a promotion?",0,66,50,butter,SERIF);end();}
 }else if(T<79.75){
  desk(brick);head("What if the app sends a bonus?",166,53);
  letter(309,402,74.75);
  if(T>=76.94){enter(881,403,76.94,1.5);label(0,0,614,226,15,cream);txt("“Place a bet today",0,-37,48,ink,BOOK,552);txt("and get bonus bets.”",0,38,48,ink,BOOK,554);end();}
 }else if(T<90.7){
  desk(pine);head("What if the goal changes?",155,59);
  letter(321,374,0);title("Offer a bonus",321,560,44);
  if(T>81.42){enter(945,386,81.45);rr(0,0,242,267,27,ink);rr(0,0,224,247,19,cream);rr(0,-108,91,19,10,ink);
   dot(0,-30,57,mint,ink);line(-27,-30,27,-30,ink,15);line(0,-57,0,-3,ink,15);
   txt("Get help",0,72,36,ink,HEAVY);end();
   title("Offer support",945,560,44,mint);}
 }else{
  desk(indigo);title("When should DraftKings",640,266,67,cream,HEAVY,1170);
  title("stop encouraging someone",640,367,68,butter,SERIF,1160);
  title("to keep playing?",640,466,68,butter,SERIF);
 }
}
void race(double x,double y,double s,double t,bool offer,bool block=false){
 push(x,y,s,-2);
 label(0,0,493,342,35,cream,7,10);
 push();clip(-225,-144,450,288);rect(-225,-144,450,288,sea);
 for(int i:{-1,1}){line(i*160,-170,i*160,160,white,22);for(int j=0;j<6;j++)line(i*160,-204+j*70+fmod(T*80,70.),i*160,-170+j*70+fmod(T*80,70.),coral,22);}
 rect(-148,-151,296,302,0x444161);
 for(int j=0;j<7;j++){double Y=-210+j*62+fmod(T*102,62.);line(0,Y,0,Y+33,white,7);}
 push(-64+8*sin(4*T),53+3*sin(T*5),.86);
 for(int j:{-1,1})for(int k:{-1,1})rr(39*j,38*k,21,34,5,ink);
 rr(0,0,78,137,19,butter,ink,5);rr(0,-13,63,53,9,ink);rr(0,0,51,36,6,sky);rr(0,54,105,16,4,coral,ink,5);end();
 for(int j=0;j<3;j++)if(T>t+j*.8){dot(-73+73*j,-88,27,white,ink,4);cross(-73+73*j,-88,.95);}
 end();
 if(offer){
  push(12,23,1,4);label(0,0,385,157,12,butter,5,7);txt("Upgrade for $4.99",0,-35,37,ink,HEAVY,345);
  int u=max(0,(int)(T-315.4));int sec=max(0,300-u);
  txt(to_string(sec/60)+":"+(sec%60<10?"0":"")+to_string(sec%60),0,32,49,russet,MONO);end();
 }
 if(block)stamp("BLOCKED",0,20,348.4,sea,1.2);end();
}
void gaming(){
 if(T<310){
  desk(brick);lever(952,386,300);title("A prediction",322,274,59);title("can be right.",322,360,64,butter,SERIF);
  reveal("Who could it hurt?",321,488,535,302.7,cream,-2,40);
 }else if(T<321){
  desk(indigo);head("You’re designing a game",153,54);race(339,412,1,312.3,T>=315.4);
  if(T>=312.3){title("Three losses",943,330,53);if(T>=315.4)title("A paid upgrade",942,414,55,butter,SERIF);if(T>=318)title("Five minutes",942,499,43,mint);}
 }else if(T<325){desk(grape);head("Four moves for responsible AI",162,56);tiles(640,405,1,321);}
 else{
  int k=T<335?0:T<344?1:T<356?2:3;
  desk(vector<C>{teal,indigo,ocean,pine}[k]);
  numberedHeading(k+1,Words{"Consider everyone affected","Be clear with people","Build in protection","Own the outcome"}[k],156);
  if(k==0){
   race(333,416,1,312.3,true);title("Who benefits?",939,325,51);
   if(T>=329.7){title("Who feels pressure",935,429,49,butter,SERIF,548);title("to spend?",935,495,49,butter,SERIF);}
  }else if(k==1){
   race(330,417,.99,312.3,true);
   if(T>=336.8){enter(939,419,336.8,1.6);label(0,0,542,256,13,cream);
    txt("Why this offer?",0,-73,44,ink,HEAVY,495);
    if(T>=339.1){txt("AI picked this moment",0,1,36,ink,BOLD,496);txt("after three losses.",0,59,38,sea,HEAVY,496);}end();}
  }else if(k==2){
   race(332,417,.99,312.3,true,T>=348.4);
   for(int j=0;j<3;j++){double t=vector<double>{345.8,347.3,351.9}[j];if(T<t)continue;
    enter(945,298+j*109,t);tick(-252,0,1.13,mint);txt(Words{"Test for harm.","Block timed offers.","Let players appeal."}[j],21,0,38,white,HEAVY,469);end();}
  }else{
   monitor(328,395,.98,"Player feedback","“I felt pushed.”",358.6,mint);
   title("Still feeling pressure?",944,321,47,cream,HEAVY,543);
   if(T>=361){rr(938,471,342,123,60,dark,ink,7);double p=e(362.2,.55);dot(1044-212*p,471,47,p>.5?coral:mint,ink,4);txt(p>.5?"OFF":"ON",p>.5?990:886,471,47,cream,HEAVY);}
  }
 }
}
}
void scene(){
 if(T>=300){ethics::gaming();return;}
 if(T<7.03)draw(0,0);
 else if(T<13.67){
  desk(pine);title("What do we ask AI to do?",640,295,65,cream,HEAVY,1160);
  if(T>=10.25){title("Who could be affected?",640,450,73,butter,SERIF,1150);line(218,519,218+839*e(10.3,.71),509,mint,7);}
 }else if(T<29.85)draw(2,13.8);
 else if(T<40.66)draw(4,29.93);
 else if(T<47.72)draw(5,40.66);
 else if(T<52.24)ethics::effects();
 else if(T<64.8)ethics::history();
 else if(T<96.46)ethics::decision();
 else if(T<130.34)draw(12,96.19);
 else if(T<141.65)draw(13,130.34);
 else if(T<192.9){desk(indigo);title("A responsible decision considers",640,317,63,cream,HEAVY,1165);title("the people who live with it.",640,431,72,butter,SERIF,1145);}
 else{bg(dark,2);title("We the people make the call.",640,272,69,cream,HEAVY,1164);
  if(T>=195.1)title("What should AI do?",640,386,78,butter,SERIF);
  reveal("That’s our responsibility.",640,521,792,196.43,mint,0,43);}
}
