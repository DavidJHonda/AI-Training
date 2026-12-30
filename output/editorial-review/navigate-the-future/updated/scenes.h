#include "draft.h"
void classic(double a){
 T=a;int k=0;for(int j=1;j<base::starts.size();j++)if(T>=base::starts[j])k=j;
 push(0,28);base::draw(k,base::starts[k]);end();
}
void thoughtLines(Lines words,double x,double y,double size,double w,C c=cream,int face=BOLD){
 centerLines(words,x,y-(words.size()-1)*size*.65,w,size,c,face,1.30);
}
void closeLesson(Lines a,Lines b,double t){
 bg(0x251e50,2,lav);
 double y=375-(b.size()*.5+0.4)*80*e(t-.43,.43);
 thoughtLines(a,640,y,60,1145,cream,HEAVY);
 if(T>=t){show(t);thoughtLines(b,640,y+(a.size()+b.size())*40+45,59,1145,mint,SERIF);end();}
}
void scene(){
#if ID == 35
 if(T<16){base::statement("You’re smarter","than the tool.","So what’s next?",10.64,dark);return;}
 if(T<44.9)return classic(T);
 if(T<109.54){voyage(false);if(T>84)mid("Both outcomes are possible.",611,42,cream,BOOK);return;}
 if(T<114.4)return classic(T);
 if(T<131.65){
 bg(0x30225a,2,lav);
 mid("Three questions for the journey",142,49,cream);
 double times[]={117.43,122.03,126.47};
 for(int j=0;j<3;j++)if(T>=times[j]){
 double y=280+145*j;show(times[j]);push(640,y,1,j==1?.65:-.55);
 C c=accents[j];label(0,0,1156,j==1?143:110,18,cream,4,5);
 dot(-510,0,33,c,ink,3);txt(to_string(j+1),-510,0,42,ink,HEAVY);
 thoughtLines(j==0?Lines{"Why do people disagree so much about AI’s future?"}:j==1?Lines{"What could AI do to make society better,","and where could it go wrong?"}:Lines{"How could AI change my future life and work?"},40,0,40,990,ink);
 end();end();}return;}
 double u=T;T=45;voyage(false);T=u;
 rr(775,150,933,108,10,0x153958);txt("Nobody has a map of what’s coming.",759,208,48,cream,BOOK,903);
 double p=e(131.65,4.45);push(286+679*p,400-42*sin(p*pi),1,4*sin(T*3));
 path(-57,0);L(59,0);L(29,27);L(-33,27);paint(peach,ink,4);line(0,0,0,-89,cream,5);
 path(-6,-81);L(-6,-11);L(-49,-11);paint(cream);path(7,-71);L(7,-11);L(46,-11);paint(butter);end();
 if(T>133.51){show(133.51);rr(646,560,1132,107,20,paper);mid("You’re ready to sail into the blank space.",560,46,navy,BOOK,1078);end();}return;
#elif ID == 38
#include "scene38.h"
#elif ID == 37
#include "scene37.h"
#elif ID == 39
#include "scene39.h"
#elif ID == 41
#include "scene41.h"
#elif ID == 36
#include "scene36.h"
#elif ID == 40
#include "scene40.h"
#elif ID == 42
#include "scene42.h"
#elif ID == 43
#include "scene43.h"
#else
 classic(T);
#endif
}
