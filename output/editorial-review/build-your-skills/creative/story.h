#include "numbered_heading.h"
namespace ct {
const C midnight=0x22204a,rose=0xde4b50,sea=0x257f81;
void beam(double x,double y,double r,C c){
 for(int i=0;i<8;i++){push(x,y,1,i*45);line(0,-r,0,-r-22,c,7);end();}
}
void idea(){
 desk(grape);
 push(641,331,1+.075*beat(2.06,.72),-4);
 balloon(0,0,667,"Good idea!",butter,92);
 if(T>1.7){double p=e(1.7,.45);for(int i=0;i<2;i++)for(int k=-1;k<=1;k++){
 push(i?325:-325,0,1,k*26+(i?0:180));line(49,0,49+p*(k?50:88),0,cream,9);end();}}
 end();
 if(T>3.84){enter(640,505,3.84);title("What did you notice?",0,0,56,cream,SERIF);end();}
}
void wall(){
 desk(pine);
 double u=e(7.62,1.2),v=e(9.6,1.12),a=e(10.72,1.15),b=e(11.87,.67),s=e(12.5,.68);
 push(0,-35*s);
 for(int i=-3;i<=3;i++)rr(640,341+31*i,79,27,4,peach,ink,4);
 line(157,341,157+384*u,341,cream,10);
 if(v>0)line(541,341,541,341-144*v,butter,10);
 if(a>0)line(541,197,541+566*a,197,butter,10);
 if(b>0)line(1107,197,1107,197+144*b,butter,10);
 dot(157,341,26,mint,ink,5);dot(1107,341,31,cream,ink,5);dot(1107,341,15,rose);
 dot(157+384*u+566*a,341-144*v+144*b,18,butter,ink,4);
 if(b==1)tick(1107,341,1.15,ink);
 end();
 if(T<12.5)head("Find another way through",105,56);
 else{head("Creative thinking",80,59);txt("It’s the ability to see a problem differently,",640,475,43,white,BOLD,1170);
 if(T>15.61)txt("question the obvious approach,",640,535,43,white,BOLD);
 if(T>17.04)txt("and find an angle other people missed.",640,595,43,butter,BOLD);}
}
void artTools(){
 desk(indigo,1);head("Who thinks creatively?",110);
 double p=e(24.75,.87);
 push(640-272*p,363,.99-.18*p);
 push(-224,-8,1,-19);oval(0,0,100,138,cream,ink,6);oval(35,57,19,30,indigo,ink,4);
 for(int i=0;i<4;i++) dot(61*cos(2.95+.69*i),88*sin(2.95+.69*i),19,accents[i],ink,3);end();
 if(T>=22.27){enter(-5,2,22.27,24);rr(0,5,52,211,6,butter,ink,6);rr(0,-109,52,39,6,peach,ink,6);path(-26,107);L(26,107);L(0,165);paint(cream,ink,5);line(-5,151,0,163,ink,8);end();}
 if(T>=23.75){enter(226,-8,23.75,-8);oval(-52,92,42,32,mint,ink);oval(60,60,42,32,mint,ink);line(-13,90,-13,-80,mint,12);line(98,60,98,-111,mint,12);line(-9,-78,93,-109,mint,33);end();}
 end();
 if(p){push(919,350,p);cog(0,0,1.66,butter,T*28);end();txt("Problem solvers",919,538,46,cream,HEAVY);}
}
void computer(){
 desk(ocean,1);
 double p=e(34.68,1.1);
 if(T<34.68){push(316,319,1,-3);title("A different",0,-40,75,cream,HEAVY,490);title("angle",0,67,99,butter,SERIF);end();}
 else head("What if it were simpler?",81,57);
 push(910-270*p,322+36*p,.92+.09*p);
 label(0,0,534,425,29,cream,7,11);rr(0,-33,478,304,22,dark,ink,6);
 dot(-201,165,12,mint,ink,4);rr(115,163,194,11,4,ink);
 for(int i=0;i<6;i++)rr(-147+i*14,165,7,26,3,0xb4a289);
 label(0,242,561,49,10,white);for(int i=-11;i<=11;i++)rr(i*22,242,16,19,2,0x847d93);
 if(T<35.1){txt("READY",0,-37,55,mint,MONO);if(fmod(T,.8)<.4)rect(96,-16,31,5,mint);}
 else if(T<40.4){
  if(T<36.96)txt("> cd reports",-186,-101,36,mint,MONO,365,0);
  else {txt("> cd reports",-186,-105,34,mint,MONO,365,0);txt("> ls",-186,-38,34,mint,MONO,365,0);}
  if(T>38.17)txt("> open play.txt",-186,32,34,mint,MONO,394,0);
 }else{
  double pick=e(40.6,1.63),open=e(42.24,.32);
  if(open<1){push();alpha(1-open);
   for(int i=-1;i<=1;i++){push(i*142,-43,1);rr(-23,-34,52,23,5,accents[i+1],ink,3);rr(0,0,109,75,9,accents[i+1],ink,4);line(-49,-22,49,-22,ink,4);end();}
   txt("Play",0,33,31,white,BOLD);end();}
  if(open){push(0,-30,open);rr(0,0,336,230,9,white);rr(0,-91,336,46,7,lav);dot(-144,-91,8,rose);txt("Act One",0,-33,33,ink,BOOK);for(int i=0;i<3;i++)rr(-16*(i==2),16+31*i,224-32*(i==2),8,3,0x948fa1);end();}
  cursor(173-169*pick,73-98*pick+70*open,.71-.2*beat(42.12));}
 end();
}
void habit(){
 desk(pine);head("Creativity",105,64);
 for(int j=0;j<2;j++){if(T<44.3+j*1.35)continue;double x=350+j*580;label(x,291,492,113,12,cream);txt(j?"Personality trait":"Job title",x,291,43,ink,HEAVY);
 double p=e(45.5+j*1.32,.53);if(p)line(x-213,310,x-213+426*p,310-39*p,rose,10);}
 if(T>47.98){enter(640,477,47.98,-2);title("A habit of thinking",0,0,80,butter,SERIF,1050);end();}
}
void cup(double x,double y,double z,C c){
 push(x,y,z);path(-45,-55);L(45,-55);L(33,60);L(-33,60);paint(white,ink,5);rr(0,-59,103,20,6,ink);rr(0,-70,87,17,6,ink);rr(0,0,86,51,4,c,ink,3);dot(0,0,13,cream);end();
}
void cafe(){
 desk(brick);head("An entrepreneur",91);
 double p=e(57.5,.75);
 push(640-282*p,364,.95-.09*p);
 label(0,0,556,299,10,cream,6);rect(-253,-120,506,223,0x733438);
 for(int j=-4;j<=4;j++){rr(j*63,-145,64,111,12,j%2?white:peach,ink,3);}
 for(int i=-1;i<=1;i++)cup(i*107,33,.83,peach);
 rr(0,110,584,34,5,0xb76440,ink);label(0,166,381,80,11,butter);txt("20 min wait",0,166,43,ink,HEAVY);
 end();
 if(p){enter(941,366,57.51,5);label(0,0,282,431,37,ink);rr(0,0,251,394,23,cream);rr(0,-176,84,14,8,ink);
 cup(0,-59,1.05,mint);rr(0,91,226,86,18,e(59.57,.28)>.5?mint:butter,ink);
 txt(T>59.71?"Ready!":"Order ahead",0,91,32,ink,HEAVY,208);cursor(138-100*e(58.32,1.3),171-69*e(58.32,1.3),.68);end();}
}
void bridge(){
 desk(ocean);head("An engineer",97);
 double p=e(63.36,1.16),f=e(64.38,1.97);
 for(int i=0;i<5;i++)for(int j=-1;j<10;j++){double x=j*171+fmod(T*36+i*55,171.);path(x,561+i*21);Q(x+32,544+i*21,x+76,561+i*21);stroke(sky,5);}
 for(int i:{-1,1}){rr(640+i*459,448,151,256,12,cream,ink);rr(640+i*459,342,194,31,9,butter,ink);}
 rr(640,437-124*p,60,210*(1-p)+2,5,cream,ink);
 if(p){path(178,324);Q(640,324-316*p,1102,324);stroke(butter,19);
 for(int j=1;j<10;j++){double x=178+92.4*j;line(x,325,x,325-632*p*j/10*(1-j/10.),butter,6);}}
 rr(640,311,1255,32,9,cream,ink,6);
 push(400+104*e(60.92,1.35)+459*f,497+3*sin(T*6));
 path(-75,-12);L(81,-12);L(44,45);L(-41,45);paint(coral,ink,6);rr(-7,-39,71,51,4,white,ink);rect(-33,-53,51,22,sky);end();
 if(T>62.31&&T<63.42){line(562,414,602,454,peach,10);line(562,454,602,414,peach,10);}
}
void poster(double x,double y,double scale,double angle=0){
 push(x,y,scale,angle);label(0,0,334,412,4,cream,5,8);rect(-153,-192,306,384,midnight);
 for(int i=0;i<25;i++)dot(-145+290*jitter(6+i),-175+jitter(8+i)*133,2+2*jitter(i),butter);
 dot(0,-107,66,butter);dot(-22,-124,59,midnight);
 path(-153,-16);L(-93,-48);L(-65,-29);L(-29,-73);L(43,-29);L(93,-55);L(153,-15);L(153,174);L(-153,174);paint(ink);
 txt("Midnight",0,19,53,cream,BOOK,277);txt("Mystery",0,77,61,butter,SERIF,277);
 txt("FRIDAY   •   7 PM",0,147,27,white,MONO);
 push(0,-203,1,2);alpha(.88);rect(-58,-15,116,30,0xf7d099);end();end();
}
void walker(double x,double y,double z,int k,bool flip=false){
 push(x,y,z);
 if(flip)CGContextScaleCTM(g,-1,1);
 C coat=accents[k%5],skin=k%2?0xc48259:0xffbc88,hair=k%3?ink:0x513035;
 double a=sin(T*8+k),b=abs(a);
 for(int j:{1,-1}){
 push(j*16,0,1,j*a*28);
 rr(0,45,41,117,16,midnight,ink,4);push(0,92,1,max(0.,j*cos(T*8+k))*29);
 rr(0,41,36,116,14,midnight,ink,4);rr(14,99,75,28,9,white,ink,4);end();end();}
 push(0,6*b,1,4);
 rr(0,-82,119,198,31,coat,ink,6);
 rr(-68,-91,83,163,28,k%2?ocean:berry,ink,6);rr(-85,-63,54,75,12,peach,ink,4);
 path(-62,-154);Q(11,-212,37,-121);Q(40,-66,-45,-70);stroke(ink,15);
 rr(3,-186,42,58,9,skin,ink,4);
 path(-34,-221);Q(-56,-293,12,-298);Q(67,-295,62,-240);L(73,-221);L(61,-218);Q(61,-183,41,-184);L(18,-184);L(5,-170);L(-24,-173);paint(skin,ink,4);
 path(62,-264);Q(40,-245,21,-258);L(1,-216);L(-11,-204);L(-34,-187);Q(-97,-303,5,-312);Q(59,-318,77,-274);paint(hair,ink);
 if(k%3==0){oval(-59,-242,42,68,hair,ink,4);}
 if(k%3==1)for(int j=0;j<6;j++)dot(-38+19*j,-290-19*sin(.62*j),25,hair);
 line(38,-244,56,-244,ink,4);
 push(-3,-130,1,-25+24*a);rr(0,50,44,137,17,coat,ink,5);dot(0,124,18,skin,ink,4);end();
 end();end();
}
void horn(double x,double y,double s,double p){
 push(x,y,s);
 rr(-76,0,76,110,22,butter,ink,7);path(-63,-42);L(83,-98);L(83,98);L(-63,42);paint(cream,ink,7);
 oval(83,0,39,98,lav,ink,7);oval(80,0,17,51,ink);
 for(int i=0;i<3;i++){push();alpha(p*(.68+.32*sin(T*8-i)));path(136+i*32,-37-i*19);Q(173+i*40,0,136+i*32,37+i*19);stroke(butter,10);end();}end();
}
void hallway(bool live){
 bg(0x659597);rect(0,0,1280,114,0x284f68);
 for(int i=0;i<10;i++){double x=64+i*128;rr(x,388,124,543,8,i%2?0x7eb6aa:0x74adae,ink,3);
 for(int j=0;j<5;j++)rr(x,164+12*j,67,5,2,0x285365);
 rr(x+39,354,19,62,5,cream,ink,3);dot(x+39,337,4,ink);}
 rect(0,607,1280,80,0x496a77);line(0,607,1280,607,ink,6);
 if(live){poster(276,345,.68,-4);horn(730,134,.88,1);}
 else {
  double p=e(84.25,1.45);poster(636,357,.65+.56*p,-3+3*p);
 }
 for(int i=0;i<3;i++){
 double x=fmod(1800+347*(T-(live?119:83.9))+i*580,1820.)-244;
 walker(x,400+.05*i,1.01+.007*i,i+1);
 }
 if(!live&&T>=87.4){push();alpha(.78);rect(0,0,1280,664,ink);end();
 if(T<90.06){head("What if the problem",264,74);title("isn’t the poster?",640,382,82,butter,SERIF);}
 else{head("What if nobody has time",262,72);title("to stop and read it?",640,377,80,butter,SERIF);}}
}
void bubbles(){
 desk(indigo,1);
 double rise=e(76.75,.65);
 push(0,-119*rise);
 label(708,303,977,186,25,white,5);txt("How can we get more people",708,266,52,ink,HEAVY);txt("to come to our school play?",708,341,52,ink,HEAVY);
 end();
 if(T>76.88){enter(564,450,76.88,-1);label(0,0,991,191,25,mint,5);
 dot(-417,0,49,ink);txt("AI",-417,0,41,mint,HEAVY);
 txt("Make bigger posters and",58,-32,46,ink,HEAVY,801);txt("put them in the busiest hallway.",58,36,46,ink,HEAVY,815);end();}
}
void phantom(double x,double y,double z){
 push(x,y,z,-6+3*sin(T*3));path(-88,91);L(-88,-37);Q(-82,-151,16,-133);Q(89,-124,91,-39);L(90,93);
 for(int j=0;j<3;j++)Q(60-60*j,39,30-60*j,93);
 paint(white,ink,6);oval(-30,-43,12,25,ink);oval(30,-43,12,25,ink);
 oval(0,-2,9,14,ink);line(0,92,3,120,white,3);end();}
void generate(){
 desk(grape);numberedHeading(1,"Generate before you judge",88);
 double shift=e(104.35,.44);
 push(640,342-148*shift,1-.25*shift);
 title(T<100.55?"Think of a few ideas.":"What else could you try?",0,0,65,cream,SERIF,1095);end();
 if(T>=104.55){
  double x=640-260*e(106.22,.57);
  enter(x,386,104.55,-4);
  label(0,0,316,160,27,sky,6);rr(0,1,276,117,14,cream,ink,5);
  path(-96,29);L(-31,-41);L(10,29);paint(gold,ink,4);line(-81,18,-37,-29,mint,9);
  horn(61,0,.35,1);end();
  txt("A teaser at lunch",x,556,43,white,HEAVY,471);
 }
 if(T>=106.24){
  double p=e(106.24,1.27);phantom(906,422-p*28,.22+.87*p+.04*beat(107.43,.78));txt("A giant inflatable ghost",906,556,42,white,HEAVY,504);
  if(T>110.17){double u=e(110.17,.6);path(496,393);Q(627,383-u*109,780,346);stroke(butter,6);
   dot(495,393,9,butter);dot(780,346,9,butter);}}
}
void film(double x,double y,double z){
 push(x,y,z);label(0,32,346,224,14,ink,6);
 push(-173,-83,1,-22*(1-e(127.38,.23)));rr(173,-25,346,49,2,cream,ink,4);
 for(int i=0;i<5;i++){push(23+i*68,-25,1,26);rect(-15,-19,31,38,ink);end();}end();
 for(int k=0;k<5;k++){push(-132+k*65,-54,1,-27);rect(-16,-19,32,38,cream);end();}
 path(-31,-6);L(46,42);L(-31,89);paint(butter);end();
}
void connect(){
 desk(indigo,1);numberedHeading(3,"Connect unrelated things",88);
 double p=e(129.06,.74);double x=640-312*p;
 film(x,369,.9+.08*beat(127.4,.41));txt("Movie trailer",x,565,45,cream,HEAVY);
 if(p){enter(938,364,129.34);horn(-42,0,1.1,e(130,.45));end();
 title("+",640,360,98,butter,HEAVY);
 txt("Morning announcements",940,565,43,mint,HEAVY,557);}
}
void pad(double x,double y,double s,bool words){
 push(x,y,s,-4);label(0,0,625,352,8,cream);
 for(int j=0;j<6;j++)line(-287,-72+j*50,289,-72+j*50,0xbcc8dd,2);
 for(int j=0;j<13;j++)rr(-270+j*45,-171,11,39,5,ink);
 txt("Midnight Mystery",0,-109,44,ink,BOOK);
 if(words){for(int j=0;j<3;j++)if(T>=144.48+j*.48){
 push(-165+167*j,52,1,-10+j*10);txt("Knock",0,0,45,berry,HEAVY);end();}}
 else{txt("Come see our play…",0,9,41,ink,HAND);if(T>=136.93)line(-225,20, -225+450*e(136.93,.58),17-26*e(136.93,.58),brick,8);
 if(fmod(T,1)<.54)line(-216,69,-216,109,ink,5);}
 end();
}
void rest(){
 desk(pine);numberedHeading(4,"Step away, then return",89);
 if(T<139.5||T>141.81){pad(640,383,1.09,T>141.81);return;}
 push();clip(0,167,1280,496);rect(0,163,1280,502,sky);dot(979,277,65,butter);
 for(int j=0;j<8;j++){double x=j*231-126*e(139.5,2.36);rr(x,494,32,254,5,0x754032,ink,4);oval(x,332,114,147,j%2?sea:teal,ink,5);}
 rect(0,550,1280,144,mint);rect(0,607,1280,71,peach);
 walker(302+620*e(139.5,2.64),456,.82,3);end();
}
void theatre(){
 bg(midnight,1);
 double door=e(149.05,2.72);
 for(int j:{-1,1}){
  for(int i=0;i<5;i++){
   double x=640+j*(202+i*107+276*door);
   rr(x,231,153,688,65,i%2?0x872544:brick,ink,5);
   line(x-19*j,0,x-23*j,487,0xcb4762,9);
  }
 }
 rect(0,562,1280,112,0x5f3344);
 for(int j=0;j<11;j++)line(100+j*110,566,46+j*123,666,ink,3);
 if(T<152.05){
 double shake=beat(147.80,.19)+beat(148.10,.19)+beat(148.40,.19);
 push(640+9*shake,346,1);
 rr(0,0,233,434,3,cream,ink,6);rr(0,4,198,411,2,0x55407e,ink,6);
 rr(0,-107,149,143,4,0x403465,ink,4);rr(0,93,149,134,4,0x403465,ink,4);dot(60,3,15,butter,ink,3);
 if(shake)for(int j:{-1,1})for(int i=-1;i<=1;i++){push(j*128,-51,1,j*i*29);line(13*j,0,j*(13+53*shake),0,butter,9);end();}
 end();
 if(T>148.9){push();alpha(.18);path(640,0);L(345,562);L(935,562);paint(butter);end();}
 }else{
 push();alpha(.16);path(640,0);L(241,563);L(1039,563);paint(cream);end();
 dot(640,148,82,butter);dot(611,131,75,midnight);
 title("Midnight",640,279,85,cream,BOOK);title("Mystery",640,376,103,butter,SERIF);
 if(T>153.85)txt("Friday at seven",640,485,48,white,HEAVY);
 if(T>155.1)txt("School auditorium",640,541,43,mint,BOLD);}
 for(int j=0;j<13;j++)rr(13+j*106,662,99,104,33,j%2?berry:brick,ink,5);
}
void show(){
 if(T<7.5)idea();
 else if(T<19.84)wall();
 else if(T<28.18)artTools();
 else if(T<44.3)computer();
 else if(T<54.08)habit();
 else if(T<60.68)cafe();
 else if(T<66.82)bridge();
 else if(T<71.57){desk(teal);head("Creative thinking",276,82);title("with AI",640,395,101,butter,SERIF);}
 else if(T<83.89)bubbles();
 else if(T<94)hallway(false);
 else if(T<97.32){desk(berry,1);head("Four ways to",253,79);title("think creatively",640,380,98,butter,SERIF);}
 else if(T<113.5)generate();
 else if(T<122.42){desk(ocean);numberedHeading(2,"Ask “What if?”",86);
 if(T<119){poster(318,388,.99,-4);title("What could",880,317,61);title("they see?",880,416,73,butter,SERIF);}
 else {horn(271,372,1.18,1);title("What could",867,308,60);title("they hear?",867,414,77,butter,SERIF);}}
 else if(T<133.53)connect();
 else if(T<147.77)rest();
 else if(T<157)theatre();
 else if(T<160.58){desk(indigo);horn(231,330,1.04,1);title("Would you keep",843,262,61);title("listening? Why?",843,372,72,butter,SERIF);}
 else {desk(pine);title("AI widens the options.",640,253,74,cream,HEAVY,1160);if(T>=162.18)title("You still pick the better angle.",640,391,70,butter,SERIF,1160);}
}
}
void scene(){ct::show();}
