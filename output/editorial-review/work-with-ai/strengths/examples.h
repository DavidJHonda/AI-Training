void printShop(double x,double y,double scale,double t){
 push(x,y,scale);
 double p=e(t+.06,.52)-e(t+1.07,.55),pull=e(t+1.65,.73);
 label(0,116,315,25,6,0xad543a);
 for(int j:{-1,1}){
  rr(107*j,-5,32,241,4,0xb9623f,ink,5);rr(107*j,78,35,27,3,peach,ink,4);
 }
 rr(0,-51+p*56,34,201,6,smoke,ink,5);
 for(int k=0;k<9;k++)line(-16,-137+k*19+p*56,16,-150+k*19+p*56,ice,5);
 rr(0,-118,297,39,7,0xe5924e,ink,6);
 for(int i:{-1,1})dot(107*i,-118,6,ink);
 rr(0,0+60*p,196,33,4,0xbd5a35,ink,5);
 rr(0,92,209,24,4,ink);
 push(132*pull,75+35*pull,1,8*pull);rect(-94,-9,188,16,white);
 if(pull>.12){label(27,-25-43*pull,131,145*pull,6,cream);
 if(pull>.75){txt("Aa",26,-95,39,ink,BOOK);for(int j=0;j<3;j++)line(-17,-63+j*15,69,-63+j*15,ink,4);}}
 end();
 push(0,-59,1,14-26*p);line(0,0,160,0,ink,21);line(0,0,160,0,peach,10);dot(158,0,17,coral,ink,5);end();end();
}
void notesScene(){
 bg(forest,1);skill(1,"Reshape your material");
 double settle=e(50.33,1.1),move=e(52.41,1.42);
 push(627-187*move,433+500*(1-settle),1,-4+4*move);
 label(4,0,771,397,19,0x3da28f,5,9);
 rr(0,-10,745,385,15,white,ink);
 for(int j=0;j<7;j++){rr(-363,-161+j*52,61,16,7,0xb9c6dd,ink,4);line(-310,-113+j*49,331,-113+j*49,0xb6d3ea,2);}
 double guide=e(59.82,1.15);
 lefty(guide>.45?"Study guide":"My notes",-300,-159,39,ink,BOOK);
 if(guide>.45)lefty("PRINTING IN EUROPE",9,-159,23,cobalt,MONO,292);
 else{path(121,-151);Q(160,-174,212,-140);Q(239,-123,283,-162);stroke(cobalt,4);}
 for(int i=0;i<3;i++){
  double p=e(59.76+i*.52,.85),a=e(50.95+i*.84,.45);
  double x=mix((double[]){-273,-107,-260}[i],-40,p),y=mix((double[]){-61,24,109}[i],-68+99*i,p);
  if(p>.35){push();alpha(q((p-.35)/.65));lefty(Words{"When?","What?","Result?"}[i],-299,y,32,forest,HEAVY,186);end();}
  push(x,y+(1-a)*23,1,(1-p)*(i==1?4:-3));alpha(a);
  string text=Words{"1450s","Reusable letters","Faster copying"}[i];
  if(i==0){rect(-7,-22,138*e(56.62,.64),46,0xffde67);}
  lefty(text,0,0,41,blue,p>.55?BOLD:HAND,338);end();
 }
 if(T>54.12 && T<59.78){
  push();alpha(1-e(59.3,.46));lefty("printing press",-66,-62,37,blue,HAND,348);
  arrow(-78,-51,-57,41,blue,4);arrow(130,72,-48,32,blue,4);end();}
 end();
 double p=e(52.44,1.05);push(1043+529*(1-p),416,.89);
 printShop(0,0,1,54.34);end();
 if(T>=57.27){enter(1049,594,57.27,-4);label(0,0,225,63,10,butter);txt("1450s",0,0,40,ink,BOOK);end();}
}
void memoScene(){
 bg(forest,1);skill(1,"Reshape your material");
 push(327,422,1,-3);label(0,0,494,298,42,ink,5,6);rr(0,0,468,269,30,plum);
 dot(-184,-86,12,coral);lefty("VOICE MEMO",-145,-85,24,cream,MONO);
 for(int j=0;j<43;j++){double x=-188+j*9,h=7+43*jitter(j+14)*(.45+.55*abs(sin(7*T+.4*j)));line(x,-h,x,h,x<380*e(64.14,1.7)-188?mint:lav,5);}
 txt("Book a room. Text the team.",0,88,29,white,BOLD,427);end();
 arrow(602,422,82,0,butter,9);
 enter(963,427,64.69,3);notebook(0,0,471,322);txt("To do",0,-84,42,ink,SERIF);
 for(int k:{0,1}){double y=0+78*k;push();alpha(e(65.22+.49*k,.35));rr(-177,y,37,37,6,white,forest,4);lefty(k?"Text the team":"Book a room",-131,y,35,ink,BOLD,329);end();}end();
}
void coin(double x,double y,double s){
 push(x,y,s);dot(4,6,48,ink);dot(0,0,48,butter,ink,5);dot(0,0,36,gold,ink,3);txt("$",0,0,51,ink,HEAVY);end();}
void bundle(double x,double y,double s){
 push(x,y,s,-8);label(-6,7,188,133,5,white);
 for(int j=0;j<3;j++){rr(0,-4*j,184,123,4,cream,ink,3);}
 txt("NEWS",0,-40,38,ink,BOOK);rect(-76,-11,67,46,blue);
 for(int j=0;j<4;j++)line(5,-10+14*j,75,-10+14*j,ink,4);end();}
void branches(){
 bg(0x312450,2);skill(2,"Explore possibilities");
 double choice=e(73.72,.72),zoom=e(74.86,.85);
 double start=67.64;
 push(640-zoom*1350,277+30*(1-ramp(start)));
 txt("An essay about the printing press",0,0,42,cream,BOOK,1120);end();
 push();alpha(1-zoom);
 for(int k=-1;k<=1;k++){
  double x=640+404*k,p=e(69.55+.59*(k+1),.52);C c=k==0?butter:lav;
  path(640,322);Q(640+k*330*p,324,640+k*404*p,322+59*p);stroke(c,6);
  if(p>.95)arrow(x-k*10,371,k*10,14,c,4);
 }dot(640,322,10,butter,ink,3);end();
 for(int k=-1;k<=1;k++){
  double x=640+k*(404+640*zoom),y=467-87*zoom;
  double a=ramp(69.83+.6*(k+1),.49);
  if(!a)continue;
  push(x,y+36*(1-a),1+(k?0:.06*choice+.27*zoom));alpha(a*(k?1-.65*choice:1));
  if(k<0)printShop(-8,-1,.42,70.24);
  if(!k){bound(-27,-9,.47,peach,"BOOKS",-12);coin(59,23,.85);}
  if(k>0)bundle(0,0,.78);
  end();
  txt(Words{"How did it work?","Who could afford books?","How did news travel?"}[k+1],x,588-60*zoom,33+6*zoom,k==0?butter:cream,HEAVY,375+344*zoom);
 }
 if(T>72.45 && T<75.46){
  push();alpha(1-e(74.82,.48));cursor(892-155*e(72.45,1.43),481+39*e(72.45,1.24),.85-.18*beat(73.76));end();}
 if(T>=75.83){enter(640,605,75.83);txt("How did book prices change?",0,0,47,mint,HEAVY,1050);end();}
}
#include "search.h"
