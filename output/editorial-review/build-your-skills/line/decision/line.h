#define scene firstCut
#include "../line.h"
#undef scene
namespace choice {
void definition(){
 desk(pine,1);
 const double a=e(15.35,.45);
 title("Ethics",640,383-188*a,103-20*a,butter,HEAVY);
 if(T>=16.15){
   title("It means thinking through",640,314,56,cream,BOLD);
   title("what you should do",640,389,66,mint,HEAVY);
   title("and how your decisions",640,476,56,cream,BOLD);
   title("affect other people.",640,553,66,mint,HEAVY);
 }
}
void intro(){
 desk(grape);
 title("Online",367,328,86);
 title("gambling",367,437,94,butter,SERIF);
 // A betting slip on a phone
 push(927,386+10*(1-e(400,.44)),1,-6+3*e(400,2.8));
 rr(0,0,292,472,44,ink);rr(0,0,266,445,34,cream);
 rr(0,-194,83,14,6,ink);rr(0,196,88,10,5,ink);
 txt("Bets",0,-141,44,ink,HEAVY);
 for(int i=0;i<3;i++){
  double t=400.27+i*.46;if(T<t)continue;
  enter(0,-61+i*83,t);
  rr(0,0,204,64,12,i==2?peach:lav,ink,4);
  dot(-62,0,14,cream,ink,3);
  txt(Words{"$5","$20","$50"}[i],20,0,34,ink,HEAVY);end();
 }
 end();
}
void question(){
 desk(indigo);
 title("When should DraftKings stop",640,240,57,cream,HEAVY,1186);
 title("encouraging a customer to play",640,325,57,cream,HEAVY,1186);
 title("if continued gambling",640,439,73,butter,SERIF,1186);
 title("could harm them?",640,530,73,butter,SERIF,1186);
}
void finding(){
 desk(ocean);
 head("According to The New York Times",152,50);
 push(336,340,.84);letter(0,0,422.7);end();
 push(936,337,.84);
 rr(0,0,227,274,28,ink);rr(0,0,209,253,20,cream);rr(0,-104,91,15,10,ink);
 dot(0,-18,54,mint,ink);line(-25,-18,25,-18,ink,14);line(0,-43,0,7,ink,14);
 txt("Get help",0,75,34,ink,HEAVY);end();
 title("Targeted promotions",336,502,41,cream,HEAVY,564);
 title("Early warning system",936,502,41,cream,HEAVY,564);
 if(T>=426.54){
  reveal("Put into use",336,605,427,426.54,mint,-1,39);
  reveal("Not put into use",936,605,427,426.54,peach,1,39);
 }
}
}
void scene(){
 if(T>=420)choice::finding();
 else if(T>=410){double save=T;T=90.5;ethics::decision();T=save;}
 else if(T>=400)choice::intro();
 else if(T>=13.6666&&T<21.09)choice::definition();
 else if(T>=90.69&&T<96.2)choice::question();
 else firstCut();
}
