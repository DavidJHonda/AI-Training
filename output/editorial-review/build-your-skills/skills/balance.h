// Retain the reviewed bike, skate, question cards, four illustrations and close.
#define scene priorBalanceScene
#include "../balance/balance.h"
#undef scene
void decision(double t){
 push(640,314,1,-5);
 dot(8,10,165,ink);dot(0,0,164,butter,ink,8);dot(0,0,143,cream,ink,6);
 for(int k=0;k<24;k++){push(0,0,1,k*15);line(0,-126,0,k%6?-116:-99,ink,k%6?4:8);end();}
 push(0,0,1,-56+91*e(t+.08,.69)+11*beat(t+.55,.44));
 path(0,-111);L(27,0);L(0,108);L(-27,0);paint(mint,ink,6);
 path(0,-111);L(27,0);L(-27,0);paint(coral,ink,6);
 dot(0,0,14,white,ink,6);end();end();
}
void humanSkills(){
 // Design clock in seconds. The final recording will map each phrase to its own beat.
 double times[]={6.34,7.97,9.85,11.46,13.38};
 if(T<times[0]){
  bg(dusk,2,lav);
  double shift=e(3.08,.46);
  title("AI is going to keep getting better",640,295-69*shift,60,cream,HEAVY,1120);
  title("at what it does.",640,391-69*shift,71,cream,HEAVY);
  if(T>=3.40){
   show(3.40);title("So what should you get better at?",640,495,67,mint,SERIF,1140);end();
  }
  line(190*shift,595,1280-190*shift,595,butter,9);return;
 }
 if(T<15.54){
  int i=0;while(i<4&&T>=times[i+1])i++;
  string s[]={"Thinking critically","Working with other people","Making good decisions","Finding creative solutions","Staying curious"};
  bg(i%2?grass:dusk,2,lav);
  if(i==2)decision(times[i]);else skill44(i<2?i:i-1,times[i]);
  title(s[i],640,562,67,cream,HEAVY,1140);return;
 }
 bg(grass,2,mint);
 double v=e(18.39,.46);
 title("These are skills that will matter",640,262,60,cream,HEAVY,1110);
 title("throughout your life,",640,363,78,butter,SERIF,1100);
 if(T>=18.44){show(18.44);mid("no matter how much AI changes.",507,55,cream,BOLD);end();}
 double p=1-e(15.55,2.6);
 path(-16,612);
 for(int i=-16;i<=1296;i+=4)L(i,612+p*sin(T*3.3+i/65.)*27);
 stroke(butter,8);
}
void scene(){
 if(T<16.4)return balance();
 if(T<59.54){T-=16.4;return humanSkills();}
 if(T<76.68)return questions44();
 closeLesson({"The tools will change."},{"The skills are yours to keep."},78.36);
}
