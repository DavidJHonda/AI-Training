// Original art for Where AI Works Best. T is the prior review clock in seconds.
using Words=vector<string>;
constexpr C cobalt=0x153b91, forest=0x064d49, wine=0x76183e, redpen=0xb32834, grass=0x078152;
void lefty(string s,double x,double y,double z,C c=ink,int f=BOLD,double w=1040){txt(s,x,y,z,c,f,w,0);}
void skill(int n,string s){
 double z=65,w=min(990.,tw(s,z,HEAVY)),x=640-(w+104)/2;
 dot(x+38,160,41,ink);dot(x+34,155,39,butter,ink,4);
 txt(to_string(n),x+34,155,48,ink,HEAVY);
 title(s,x+104+w/2,157,z,cream,HEAVY,990);
}
void burst(double x,double y,double t){
 double a=e(t,.55);
 if(a>0&&a<1){push(x,y);for(int j=0;j<16;j++){push(0,0,1,22.5*j);
 line(0,110+45*a,0,110+45*a+45*sin(a*pi),accents[j%6],8*(1-a));end();}end();}}
void grade(bool plus,double x,double y,double at){
 if(T<at)return;
 double z=e(at,.26),p=beat(at+.26,.22);
 push(x,y,1+.72*(1-z)-.07*p,plus?-11:9);alpha(z);
 C c=plus?0x006443:0xac1c38;
 rr(4,7,228,185,26,ink);rr(0,0,228,185,26,c,cream,8);rr(0,0,205,162,18,c,cream,3);
 txt(plus?"A+":"C−",0,-17,105,white,HEAVY,181);
 txt(plus?"CODING":"DRAFTING",0,53,24,cream,MONO,176);end();
 burst(x,y,at+.18);
}
void surface(C col){
 bg(col);for(int j=0;j<11;j++){
 double y=90+j*63;push();alpha(.11);line(0,y,1280,y,ink,4);
 for(int k=0;k<14;k++){double x=jitter(14*j+k)*1310,y1=y+6+jitter(k+j)*49;line(x,y1,x+47+jitter(k)*160,y1,cream,2.6);}end();}}
void rocket(double x,double y,double s){
 push(x,y,s,-32);path(-14,51);L(0,87+6*sin(19*T));L(14,51);paint(butter,ink,4);
 for(int k:{-1,1}){path(17*k,9);L(42*k,36);L(43*k,66);L(15*k,49);paint(coral,ink,4);}
 path(0,-75);Q(42,-41,22,50);L(-22,50);Q(-42,-41,0,-75);paint(cream,ink,5);
 dot(0,-5,17,sky,ink,4);line(-20,35,20,35,blue,6);end();}
void lessonPage(bool next){
 rect(-375,-190,750,380,white);
 rect(-375,-190,750,58,cobalt);lefty("Start Smarter",-340,-161,27,white,HEAVY);
 txt(next?"02 / 07":"01 / 07",281,-161,23,white,MONO);
 for(int n=0;n<7;n++)rect(-375+n*107,-132,105,9,n<=int(next)?mint:lav);
 lefty(next?"Why Learn AI?":"What Is AI?",-327,-70,49,ink,HEAVY,422);
 if(next){lefty("Imagine you’re a scribe",-325,1,30);lefty("in the 1450s.",-325,42,30);
 bound(228,13,.83,peach,"1450s",6);pencil(181,103,.83,37);}
 else{lefty("You need to start your next",-325,0,29,ink,BOLD,402);
 lefty("history project.",-325,42,29);dot(219,12,103,plum,ink,5);rocket(215,9,1.07);}
 push(-186,117,1-(next?0:.12*beat(29.81,.26)));
 rr(0,0,281,65,32,next?cobalt:forest);txt("Next lesson", -24,0,30,white,HEAVY);arrow(85,0,25,0,white,3);end();
}
void laptop(){
 bool test=T>23;
 double arrival=test?1:e(10.93,.62),hit=test?0:beat(16.37,.22),now=test?26.89:11.03;
 bg(test?0x175479:0x372475,2);
 rect(0,565,1280,190,0xd88f52);line(0,565,1280,565,ink,6);
 for(int i=0;i<10;i++)line(50+i*153,568,-98+i*184,720,0xb6784c,3);
 oval(642,615,507,31,0x955233);
 // A short stack of reference books and a cup beside the laptop.
 for(int j=0;j<3;j++){double x=48-18*(j%2),y=598-j*49;label(x,y,281,48,9,accents[j]);rr(x+20,y,217,27,4,white,ink,2);}
 rr(1256,535,110,87,38,peach,ink,6);rr(1188,534,136,151,19,peach,ink,6);
 oval(1188,463,68,17,white,ink,5);oval(1188,466,55,10,0x693421);
 for(int j=0;j<2;j++){push(1173+30*j,431);alpha(.43);path(0,0);B(-22,-34,19,-38,6*sin(3*T+j),-77);stroke(cream,6);end();}
 push(640,366+492*(1-arrival)+5*hit,1+.035*e(now,3.1));
 rr(0,0,797,426,26,0x424361,ink,8);dot(0,-201,5,ice);rr(0,0,755,384,10,ink,ink,5);
 push();clip(-375,-190,750,380);
 if(!test){
  Words code={"<h1>What Is AI?</h1>","<button id=\"next\">","  Next lesson","</button>","","next.onclick = () => {","  openLesson(2);","};"};
  for(int j=0;j<8;j++){
   double t=11.55+j*.396,y=-154+j*44;
   lefty(to_string(j+1),-343,y,24,0xaca1cb,MONO);
   string part=type(code[j],t,.38);lefty(part,-277,y,32,j==2?butter:j>=5?mint:sky,MONO,599);
   if(T>=t&&T<t+.396)rect(-270+tw(part,32,MONO),y-17,4,33,butter);
  }
  double x=-375+751*e(14.69,.93);
  push();clip(-375,-190,x+375,380);lessonPage(false);end();line(x,-191,x,191,butter,7);
 }else{
  double p=e(30.02,.55);
  push(-750*p,0);lessonPage(false);end();
  push(750*(1-p),0);lessonPage(true);end();
  double u=e(27.45,2.26);
  cursor(179-316*u,42+74*u-69*sin(pi*u),.77-.14*beat(29.81,.28));
 }
 end();path(-399,207);L(399,207);L(460,236);Q(462,248,434,250);L(-434,250);Q(-462,248,-460,236);paint(0xa5bbda,ink,6);
 rr(0,222,191,14,5,0x657ba1);
 end();
 if(!test)grade(true,1041,281,16.07);
 else if(T>30.64){enter(1045,261,30.64,7);dot(0,0,63,mint,ink,6);tick(0,0,2.28,forest);end();}
}
void draft(){
 bool fixing=T>30;
 surface(0xc37c54);
 bound(24,175,1.24,forest,"",13);bound(1262,615,1.23,blue,"",-16);
 push(643,392+650*(1-(fixing?1:ramp(17.26,.53))),1,-1.5);
 label(0,0,952,512,9,white,5,11);
 for(int j=0;j<11;j++)line(-469,-131+j*43,472,-131+j*43,0xd1dce5,2);
 line(-390,-250,-390,252,0xeaa0a1,3);
 for(int j=-3;j<=3;j++)rr(j*112,-248,43,14,6,ink);
 lefty(fixing?"Our revision":"First draft",-361,-187,49,ink,SERIF);
 double p=fixing?e(34.14,1.32):0;
 double out=fixing?e(33.12,.68):0;
 double fix=fixing?ramp(37.92,.6):0;
 for(int j=2;j>=0;j--){
  if(j==1 && out==1)continue;
  double v=fixing?1:ramp(17.72+j*.45,.54);
  double y=j==0?-66+181*p:j==1?24:115-181*p;
  double x=13+(j==2?-195:j==0?202:0)*sin(p*pi)+(j==1?1080*out:0);
  push(x+(1-v)*(j==1?-920:920),y+90*out*(1-out),1-.22*sin(p*pi),(j-1)*1.4+(j==1?out*18:0));
  alpha(v);label(0,0,734,73,5,j==0?0xe3dcff:j==1?0xffefd4:0xc4f0d5,3,4);
  txt(Words{"Improve this prompt.","Use impressive words.","What is a prompt?"}[j],0,0,39,ink,BOOK,685);
  if(j==1 && (fixing||T>21.32)){double a=fixing?1:e(21.32,.64);
   line(-246,9,-246+492*a,9-21*a,redpen,7);}
  end();
 }
 if(!fixing){
  if(T>=21.26&&T<22.8){double p=e(21.32,.64);pencil(-231+492*p,34-21*p-64*e(22.03,.64),1.08,29);}
  if(T>23.13){push();alpha(e(23.13,.41));path(-365,112);Q(-513,109,-426,-68);stroke(redpen,7);arrow(-426,-68,46,-24,redpen,6);end();}
  if(T>24.63){enter(-249,195,24.63,-2);txt("Define it first!",0,0,42,redpen,HAND);end();}
 }else{
  if(fix>0){push(12+(1-fix)*900,24,1,.6);label(0,0,734,74,5,0xffea9f,3,4);txt("A prompt is what you ask AI to do.",0,0,38,ink,BOOK,693);end();}
  if(T>39.26){enter(0,194,39.26);txt("Now try it yourself.",-29,0,36,forest,HAND);tick(185,0,1.3*ramp(39.65));end();}
 }
 end();
 if(!fixing)grade(false,1063,227,19.98);
}
#include "examples.h"
void revision(int){
 if(T<17.34)laptop();
 else if(T<26.77)draft();
 else if(T<32)laptop();
 else if(T<42.36)draft();
 else if(T<64.13)notesScene();
 else if(T<67.47)memoScene();
 else if(T<80)branches();
 else if(T<102)searchScene();
 else trip();
}
