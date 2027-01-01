#include "numbered_heading.h"
namespace curious {
const C navy=0x16244a,red=0xb02542,wood=0xe8ac6e,orange=0xf27635;
void apple(double x,double y,double s,double a=0){
 push(x,y,s,a);
 path(0,-43);B(-82,-82,-79,24,-38,54);Q(-26,63,0,55);Q(26,63,38,54);B(79,24,82,-82,0,-43);paint(coral,ink,6);
 path(0,-38);Q(-3,-65,17,-81);stroke(ink,8);
 push(28,-61,1,-22);oval(0,0,25,11,mint,ink,4);end();
 path(-42,-9);Q(-40,-36,-23,-29);stroke(cream,8);end();
}
void burr(double x,double y,double s,double a){
 push(x,y,s,a);dot(0,0,51,0xb67b38,ink,5);
 for(int i=0;i<22;i++){push(0,0,1,i*360./22);double l=65+14*jitter(i);
 path(0,-37);L(0,-l);Q(5,-l-12,12,-l+1);stroke(ink,4);end();}
 for(int i=0;i<32;i++)dot(65*jitter(i)-32,61*jitter(i+105)-30,3.6,i%3?ink:butter);
 end();
}
void orbit(double x,double y,double s){
 push(x,y,s);
 oval(0,0,236,175,navy,lav,3);
 dot(0,0,102,blue,ink,7);push();CGContextAddEllipseInRect(g,CGRectMake(-99,-99,198,198));CGContextClip(g);
 push(36*sin(T*.5),0);
 path(-138,-92);L(14,-104);L(23,-73);L(-6,-63);L(-28,-20);L(-54,-22);L(-35,5);L(-44,19);L(-91,-22);L(-130,-24);paint(mint);
 path(-44,1);L(-18,1);L(15,33);L(-27,93);L(-30,53);L(-56,25);paint(mint);
 path(54,-88);L(131,-55);L(116,34);L(78,61);L(43,10);L(29,-18);L(78,-49);paint(mint);end();end();
 double r=(T-14.5)*1.12+2.9;
 push(236*cos(r),175*sin(r));dot(0,0,41,cream,ink,5);dot(-12,-8,11,0xc3b8a3);dot(10,20,7,0xc3b8a3);dot(17,-18,6,0xc3b8a3);end();end();
}
void hooks(double x,double y,double p,double z){
 push(x,y,z);
 rr(0,81,394,49,9,lav,ink,5);
 for(int i=-3;i<=3;i++){
  double a=i*53;
  path(a-18,57);B(a-28,-34,a+28,-34,a+18,57);stroke(ink,15);
  path(a-18,57);B(a-28,-34,a+28,-34,a+18,57);stroke(white,7);
 }
 push(0,-66+66*p);rr(0,-86,394,48,9,butter,ink,5);
 for(int i=-3;i<=3;i++){
  double a=i*53;
  path(a-13,-62);L(a-13,6);B(a-13,41,a+16,34,a+13,9);stroke(ink,16);
  path(a-13,-62);L(a-13,6);B(a-13,41,a+16,34,a+13,9);stroke(gold,7);
 }end();end();
}
void discovery(){
 if(T<6.93){
  bg(0x85d4e6,2);oval(320,696,1020,153,0x61b69a,ink,5);oval(1080,710,633,143,mint,ink,4);
  path(-18,-20);L(201,-20);Q(164,285,476,126);L(477,181);Q(112,242,226,510);Q(243,568,312,596);L(-22,612);paint(0xb6703e,ink,9);
  for(int i=0;i<3;i++){path(48+i*36,217);Q(28+i*38,444,80+i*54,555);stroke(0x85462a,8);}
  for(int i=0;i<8;i++)dot(i*82,20+36*sin(i*1.3),117-i*4,pine,ink,6);
  for(int i=0;i<13;i++)oval(i*46,25+29*sin(i*1.6),51,47,teal);
  line(442,176,442,201,ink,6);
  double t=T-1.25,k=sat(t/.77),dy=282*k*k;
  if(t>.77){double h=sat((t-.77)/.36);dy-=89*h*(1-h);}
  oval(442,596,60+20*k,13,0x33796c);
  if(T>3.9){for(int j=0;j<9*e(4,.6);j++)dot(441,224+26*j,6,navy);arrow(441,420,0,54,navy,6);}
  apple(442,254+dy,1,-10+20*k);
  apple(249,166,.59,15);apple(123,108,.67,-16);
  if(T>=2.91){
   tag("Isaac Newton",904,172,48,butter,-4);
   if(T>=4.18){enter(904,355,4.18);txt("Why does it",0,-42,65,ink,HEAVY);
    txt("fall down?",0,46,74,ink,SERIF);end();}
  }
 }else if(T<14.47){
  desk(indigo);push(285,341,1,-9);label(0,0,415,454,16,0x4271b3,7,9);
  for(int j=-9;j<=9;j++){line(-192,j*22,193,j*22,0x5287bd,2);line(j*20,-213,j*20,208,0x527ab7,2);}
  path(-146,-131);L(146,-131);L(146,94);L(0,162);L(-146,94);paint(0x355b9a,navy,5);
  for(int i=-6;i<=6;i++)line(i*21-6,-110,i*21+6,-110,butter,4);
  burr(-80,-108,.68,17);burr(67,38,1.16,-17);burr(-66,102,.48,8);end();
  double p=e(8.1,.58);
  if(p>0){line(427,379,826,347,butter,5);
   push(864,325,p);dot(0,0,236,cream,ink,9);hooks(0,16,e(11.95,.67),.89);
   txt("Hooks",0,-180,34,ink,HEAVY);txt("Loops",0,163,34,ink,HEAVY);end();}
  if(T>10.91)tag("George de Mestral",866,581,37,mint,-2);
 }else if(T<17.87){
  desk(navy);for(int i=0;i<70;i++)dot(jitter(i)*1280,jitter(i+98)*640,1+jitter(i+10)*2,cream);
  orbit(899,337,1.18);apple(313,154+100*e(14.6,.67),1.1,14);title("Gravity",320,416,89,butter,SERIF);
 }else if(T<20.93){
  desk(pine);hooks(881,354,e(18.62,.64),1.49);title("Velcro",293,337,88,cream,SERIF);
 }else if(T<32.6){
  desk(indigo,1);double p=e(23.26,.7),h=e(24.74,.63);
  push(640-358*h,276+53*h,1-.22*p+.26*h);
  apple(-165+52*h,0,1.33,10);burr(169-59*h,0,1.34,T*5);
  if(h){push(-127+232*e(25.7,2.4),-9,h);line(-69,76,-155,175,ink,46);line(-69,76,-155,175,butter,24);
  dot(0,0,105,sky,ink,8);push();CGContextAddEllipseInRect(g,CGRectMake(-100,-100,200,200));CGContextClip(g);
  if(T<27.5)apple(1-280*e(25.7,2.4),6,1.73,10);
  burr(285-280*e(25.7,2.4),0,1.54,T*5);end();end();}end();
  if(p){push(640+211*h,486-269*h,p);title("Curiosity",0,0,91,butter,HEAVY);end();}
  if(T>=24.95){enter(847,389,24.95);txt("The desire to learn more",0,-33,53,cream,BOLD,732);txt("or explore something new.",0,44,53,cream,BOLD,732);end();}
 }else{desk(pine);title("Four ways",640,260,107,butter,HEAVY);title("curiosity helps you",640,407,88,cream,SERIF);}
}
void bball(double x,double y,double r,double angle=0){
 push(x,y,r/50,angle);dot(0,0,50,orange,ink,4);line(-50,0,50,0,ink,3);line(0,-50,0,50,ink,3);
 for(int k:{-1,1}){path(k*30,-40);Q(k*7,0,k*30,40);stroke(ink,3);}end();
}
void floorboards(double y,double h){
 rect(0,y,1280,h,wood);
 for(int i=-18;i<=18;i++)line(640+i*53,y,640+i*84,y+h,0xb87c4a,1.8);
 for(int i=1;i<=3;i++)line(0,y+i*h/4,1280,y+i*h/4,0xd59154,2);
}
void protect(){
 desk(indigo);numberedHeading(1,"It protects you",86);
 if(T<39){
 push(640,329,1+.04*beat(31,.64),-3);
 label(0,0,915,262,26,cream);bball(-300,0,85,15*T);txt("“I doubled my",111,-45,61,ink,HEAVY);txt("shooting accuracy.”",111,37,57,ink,HEAVY);end();
 if(T>=36.3)title("But how many shots were they making before?",640,552,49,butter,SERIF,1150);
 }else{
 for(int j=0;j<2;j++){if(j&&T<41.98)continue;double y=269+j*158;
 enter(0,y,j?41.98:39);
 txt(j?"After":"Before",145,0,43,white,HEAVY);
 for(int i=0;i<10;i++){double x=296+74*i;if(i<=j)bball(x,0,30,-20);else{dot(x,0,29,0x494075,lav,3);line(x-10,-10,x+10,10,lav,4);line(x-10,10,x+10,-10,lav,4);}}
 txt(j?"2 / 10":"1 / 10",1106,0,47,mint,HEAVY);end();}
 if(T>=44.12)title("Still impressed?",640,566,59,butter,SERIF);
 }}
void cart(double x,double y,double size,int items){
 push(x,y,size);line(-127,-83,-89,-83,ink,12);line(-90,-83,-57,48,ink,10);line(-57,48,92,48,ink,9);
 for(int i=0;i<items;i++){
 double dx=-49+(i%4)*40,dy=-29-41*(i/4);
 push(dx,dy,1,-9+18*jitter(i));
 if(i%3==1){dot(0,-11,23,coral,ink,4);line(0,-30,7,-44,ink,5);oval(14,-43,11,5,mint,ink,3);}
 else {rr(0,-14,39,59,6,i%2?lav:butter,ink,4);rr(0,-18,34,16,3,cream);line(-10,-3,10,-3,ink,3);}end();}
 path(-80,-53);L(112,-53);L(94,25);L(-63,25);paint(0x8fcedf,ink,6);
 for(int i=0;i<7;i++)line(-58+24*i,-40,-53+23*i,14,navy,4);
 line(-65,-15,100,-15,navy,4);
 for(int i:{-43,76}){dot(i,68,19,ink);dot(i,68,8,cream);}end();}
void shelves(){
 desk(pine);numberedHeading(2,"It kills boredom",81);
 double z=e(52.8,.82);
 if(T<52.8)txt("Why is the longer line moving faster?",640,178,43,cream,BOLD,1140);
 else txt("Take a look at what’s in the carts.",640,178,45,cream,BOLD);
 for(int j=0;j<2;j++){
  double y=324+j*207;
  int n=j?5:2;
  double offset=j?e(48.5,.7)+e(49.8,.7)+e(51.1,.7):0;
  push();clip(90,203,1100,449);
  for(int i=0;i<n;i++){
   double x=989-(i-offset)*202;
   if(i==n-1||i==n-2)cart(x,y,.70+.075*z,j?1:10);
   else cart(x,y,.70,2);
  }end();
  rr(1178,y,88,152,10,navy,ink,4);rr(1178,y-31,62,38,5,mint);line(1158,y-31,1198,y-31,ink,4);
  if(j&&offset>0&&offset<3)line(1124,y+36,1223,y+36,butter,6);
 }
}
void feedback(){
 desk(ocean,1);numberedHeading(3,"It helps you grow",81);
 double shift=e(58.55,.72);
 push(640-322*shift,373,1,-4);label(0,0,421,420,9,cream);
 txt("First draft",0,-144,38,ink,BOOK);for(int i=0;i<8;i++){
 if(T>67.3&&i==4)rr(0,46,358*e(67.3,.46),29,4,butter);
 line(-164,-102+i*37,i==3?62:i==6?105:161,-102+i*37,ink,7);}
 end();
 if(T>58.6){enter(844,247,58.6,-2);balloon(0,0,470,"“You lost me.”",peach,48);end();}
 if(T>=63.85){enter(890,379,63.85,1);balloon(0,0,623,"“Where did I lose you?”",white,43);end();}
 if(T>67.15){enter(840,519,67.15,-1);balloon(0,0,574,"“The second example.”",mint,43);end();arrow(532,499,-81,-40,butter,7);}
}
void mixer(){
 desk(berry,1);numberedHeading(4,"You learn as you go",82);
 push(640,389,1,-3);label(0,0,850,363,21,navy,7,12);
 for(int i=0;i<7;i++){
 double x=-350+i*77;
 for(int k=0;k<2;k++){dot(x,-132+49*k,17,ink);dot(x,-135+49*k,14,k?lav:peach);line(x,-135+k*49,x+10*sin(i),-145+k*49,ink,4);}
 line(x,-26,x,129,ink,15);for(int j=0;j<9;j++)line(x-22,-25+j*19,x-13,-25+j*19,cream,2);
 double yy=100-106*e(72+i*.34,1.3)*(.65+.3*sin(i*1.56));
 rr(x,yy,55,31,5,cream,ink,5);line(x-22,yy,x+22,yy,berry,4);
 }
 rr(263,-12,232,214,12,ink);for(int j=0;j<9;j++)for(int k=0;k<10;k++)if(k<e(73,2)*(5.5+4*sin(j*1.66+T*5)))rr(175+22*j,68-k*18,15,12,2,k>7?peach:mint);
 txt("SCHOOL THEATER",267,130,24,white,MONO);
 end();
 if(T>=78.85){enter(890,537,78.85,-6);tag("I love doing this.",0,0,43,butter,0);end();}
}
void gym(bool diagram){
 double crowd=e(90.4,2.34);
 bg(0x466282,2);
 rect(0,0,1280,135,navy);
 for(int i=0;i<9;i++){double x=i*160;line(x,12,x+80,112,0x2f4164,13);line(x+80,112,x+160,12,0x2f4164,13);}
 for(int i:{135,1145}){rr(i,99,162,17,8,white);push();alpha(.09);path(i-78,106);L(i+78,106);L(i+244,482);L(i-244,482);paint(cream);end();}
 for(int i:{85,265,1015,1195}){rr(i,190,106,136,4,sky,navy,9);line(i,127,i,252,navy,6);line(i-52,188,i+52,188,navy,6);}
 for(int i:{411,869}){
 path(i-54,130);L(i+54,130);L(i+54,245);L(i,219);L(i-54,245);paint(0x96384e,navy,5);
 line(i-48,151,i+48,151,butter,6);txt(i==411?"21":"24",i,187,43,cream,COND);}
 rect(0,443,1280,58,navy);floorboards(489,180);
 for(int side=0;side<2;side++){
  for(int j=0;j<4;j++){
   double y=288+j*54,dx=396+j*39,left=side?1280-dx:0;
   rect(left,y,dx,55,navy);rect(left,y,dx,14,0xb4624f);rect(left,y,dx,4,peach);
   for(int i=0;i<8+j;i++){
    int k=i+19*j+50*side;
    double u=q((crowd-jitter(k+50)*.78)*4.5);if(u==0)continue;
    double xx=left+25+i*(dx-41)/(7+j);
    push(xx,y+17,.83+.17*jitter(k));alpha(u);
    double yy=-(64+13*jitter(k+1))*u;
    C shirt=(C[]){0x2b4365,0x7e3750,0x374985,0x2c7069,0xd38f50,0x776999}[k%6];
    rr(0,yy+30,46,53,16,shirt,navy,3);dot(0,yy-4,16,navy);line(-17,yy+48,16,yy+48,navy,4);end();
   }
  }
 }
 line(640,120,640,172,ink,15);rr(640,194,207,119,6,white,navy,7);rr(640,217,85,58,0,cream,red,5);
 for(int i=-3;i<=3;i++){line(640+i*15,243,640+i*7,285,cream,3);line(640+i*15,243,640-i*7,285,cream,2);}
 line(585,241,695,241,red,10);
 oval(640,590,290,51,0xc37b4e,cream,6);oval(640,590,157,28,wood,cream,5);
 double start=T<89.86?87.3:93.9;
 double dt=T-start;
 // Three contacts, two free-flight arcs and a short rolling exit.
 if(!diagram&&dt>-.48&&dt<2.05){
  double bx=640+552*(dt-.75),u=dt<0?dt+.75:fmod(dt,.75);
  double ht=1540*u*(.75-u),hit=exp(-pow(min(u,.75-u)/.034,2));
  oval(bx,589,72-ht*.154,14-ht*.035,0x874831);
  push(bx,533-ht+5*hit,1+.09*hit,0,1-.09*hit);bball(0,0,55,dt*305);end();
 }
 if(!diagram){
  for(int j=0;j<3;j++){
   double k=(dt-j*.75)/(T<89.86?1.19:.36);
   if(k>0&&k<1){push();alpha(1-k);CGContextAddEllipseInRect(g,CGRectMake(226+414*j-37-368*k,590-10-67*k,74+736*k,20+134*k));stroke(cream,6);end();}
  }
  head(T<89.86?"Empty gym":"Full bleachers",62,51);
 }else{
  bball(640,435,56,-15);
  for(int k:{-1,1})for(int i=0;i<4;i++){
   double u=fmod((T-105.5)*.65+i/4.,1.);
   push();alpha(1-u*u);path(640+k*(90+238*u),482-117*u);Q(640+k*(122+238*u),435-117*u,640+k*(90+238*u),388-117*u);stroke(butter,8);end();
  }
  head("People and clothing absorb sound.",62,46);
 }
}
void waveforms(){
 desk(navy);
 head(T<101.17?"Hear the difference?":"What happened to the echo?",104,61);
 for(int i=0;i<2;i++){
  double y=279+187*i;
  txt(i?"Full gym":"Empty gym",204,y,44,cream,HEAVY);
  double t=e(96.7+.38*i,1.23);
  for(int j=0;j<int(114*t);j++){
   int k=j%38;
   double a=2+76*exp(-k*(i?.29:.064))*(.54+.46*jitter(k+71));
   rr(397+7.1*j,y,5,2*a,2,i?mint:butter);}
 }
}
void ask(bool more){
 desk(ocean,1);double up=more?1:0;
 push(688,331-213*up,1-.19*up);
 label(0,0,945,120,34,cream);txt("What happened to the echo?",0,0,55,ink,HEAVY);end();
 if(!more){tag("Ask AI",640,153,46,butter,-3);for(int j=0;j<3;j++)dot(441+54*j,485,13+3*sin(T*7-j),mint);}
 else {
  if(up){push(523,280,up);label(0,0,902,146,33,mint);txt("People and their clothing absorb",0,-30,43,ink,BOLD);txt("some of the sound.",0,29,44,ink,BOLD);end();}
  if(T>=115.06){enter(755,493,115.06);label(0,0,895,172,32,cream);txt("Is that why movie theatres",0,-35,49,ink,HEAVY);txt("have so much carpet?",0,33,49,ink,HEAVY);end();}
 }
}
void cinema(){
 bg(0x151932);rect(0,0,1280,117,navy);
 for(int i=0;i<16;i++){rr(38+i*80,239,85,277,37,0x8c2744,ink,4);}
 label(640,270,707,261,6,cream,10);
 for(int j=0;j<3;j++)for(int k:{-1,1}){
 double x=640+k*(175+98*j);rr(x,264,70,224,5,0xf1d4ac);}
 path(516,314);L(765,314);L(950,680);L(326,680);paint(0xb8234a,gold,8);
 push();clip(0,279,1280,390);
 for(int j=0;j<6;j++){
 double y=310+67*j;for(int i=-2;i<=2;i++){double x=640+i*(48+8*j);push(x,y,1+j*.07,45);rr(0,0,11,11,1,0xe56466);end();}}
 end();
 for(int j=0;j<4;j++)for(int k:{-1,1})for(int i=0;i<6;i++){
 double x=640+k*(202+47*j+i*(99+16*j)),y=360+93*j;
 push(x,y,.86+j*.15);rr(0,5,119,109,34,0x512354,ink,6);rr(0,-18,105,68,31,0x803561,ink,4);line(-33,-41,33,-41,0xaa5280,4);end();}
 if(T>=119.6){txt("Is that why movie theatres",640,207,45,ink,HEAVY,648);txt("have so much carpet?",640,272,48,ink,BOOK,638);}
}
void question(){
 desk(grape,1);
 if(T<128.7){
 double p=e(125.9,.6);
 push(640-324*p,282,1,-4);bball(0,0,94,-15+T*3);end();
 if(p>0){arrow(473,281,327*p,0,butter,9);push(942,282,p,6);label(0,0,266,155,14,cream);for(int h:{-1,1})for(int i=-3;i<=3;i++)rr(i*33,h*59,17,16,3,ink);txt("?",0,0,66,berry,HEAVY);end();}
 head("One question leads to another.",510,60);}
 else {double p=e(132,.5);
 if(T<134){title("What else is worth",640,186,67);title("being curious about?",640,290,72,butter,SERIF);
 if(p){push(640,468,p,-4);balloon(0,0,392,"AI itself.",mint,67);end();}}
 else{
  double p=e(137.12,.46);
  title("What can AI do today",640,266-99*p,64,cream,HEAVY);
  txt("that it couldn’t do six months ago?",640,359-99*p,54,white,BOLD,1150);
  if(T>=137.42){
   enter(640,471,137.42);
   title("What will AI do",0,-37,64,butter,HEAVY);
   title("six months from now?",0,51,62,butter,SERIF);end();}
 }}
}
void phone(double x,double y,double a){
 push(x,y,1,a);
 label(0,0,336,553,49,navy,7,9);rr(0,0,308,522,37,white);rr(0,-233,92,21,11,ink);rr(0,244,86,7,4,ink);
}
void examples(){
 if(T<136.30){
  desk(pine);head("What does this button do?",128,60);
  label(640,387,961,294,30,cream);txt("Ask a question",390,319,43,0x5e5a6a,BOLD);
  rr(365,436,296,87,39,blue);txt("+  Upload",365,434,43,white,HEAVY);
  push(830-385*e(133.3,1.48),494-65*e(133.3,1.48),1-.22*beat(135,.41),-14);
  path(0,0);L(53,52);L(27,53);L(35,90);L(13,94);L(5,57);L(-12,77);paint(white,ink,5);end();
  if(T>=135){push();alpha(1-e(135,1.1));double r=30+79*e(135,.91);CGContextAddEllipseInRect(g,CGRectMake(443-r,440-r,2*r,2*r));stroke(white,5);end();}
 }else if(T<141.33){
  desk(berry,1);phone(317,326,-6+4*e(136.3,.6));
  txt("TikTok",0,-185,36,ink,HEAVY);
  push();clip(-145,-149,290,303);rect(-145,-150,290,310,sky);
  dot(74,-75,42,butter);
  for(int i=0;i<4;i++){double x=175-fmod((T-136.29)*74+i*108,413.),y=-104+61*i;
   oval(x,y,55,13,white);dot(x-15,y-11,18,white);dot(x+10,y-9,12,white);}
  path(-150,154);L(-29,69);L(68,128);L(155,49);L(155,160);L(-150,160);paint(pine);
  push(25*sin((T-137)*2),10+34*sin((T-137)*2),1.14,-12+6*cos(3*T));
  path(-76,-34);L(80,0);L(-67,36);L(-44,1);paint(cream,ink,4);line(-44,1,73,0,ink,4);end();end();
  line(-121,192,121,192,lav,9);line(-121,192,-121+242*e(136.3,4.97),192,berry,9);end();
  title("A new video tool",857,268,70,cream,HEAVY,705);title("in ChatGPT",854,392,83,butter,SERIF,665);
 }else{
  desk(indigo);
  double p=e(145.13,.64);
  title("A friend builds",423,251,74,cream,HEAVY,692);title("an app with AI",418,368,76,mint,SERIF,705);
  phone(967,328,6-4*p);
  txt("Pixel Orbit",0,-182,38,ink,HEAVY);
  push();clip(-144,-149,288,307);rect(-145,-149,290,313,ink);
  for(int i=0;i<43;i++)dot(-134+266*jitter(i),fmod(320*jitter(i+48)+(T-141.3)*80,320.)-150,2,white);
  for(int j=0;j<3;j++){
   double u=(T-141.3)*.72-.35*j;
   if(u<0||u>1)continue;
   double y=-130+265*u;push(82*sin((T+(82-y)/265/.72)*3),y,1,T*70);
   for(int k=0;k<4;k++){push(0,0,1,90*k);path(0,-25);L(6,-5);L(-6,-5);paint(butter);end();}dot(0,0,7,butter);end();}
  push(82*sin(T*3),82);path(-17,17);L(0,45+7*sin(T*18));L(17,17);paint(coral);
  path(0,-38);L(33,26);L(0,13);L(-33,26);paint(mint);end();end();
  txt("★  "+to_string(min(3,int(max(0.,(T-142.4)*2.06+1))))+" / 3",0,199,32,ink,HEAVY);end();
  if(p)tag("Now you’re curious.",412,508,44,butter,-3);
 }
}
void wonder(){
 desk(pine,1);
 if(T<153.98){
  double p=e(149.08,.47),u=e(150.78,.46);
  title("How did they do that?",640,324-82*p-79*u,68,cream,HEAVY);
  if(T>=149.08){enter(640,401-87*u,149.08);title("Could I do that?",0,0,71,mint,SERIF);end();}
  if(T>=150.78){enter(640,483,150.78);title("What else can AI do",0,-34,60,butter,HEAVY);title("that I don’t know about?",0,41,60,butter,HEAVY);end();}
 }else{
  double x=e(155.76,.75);
  for(int j=0;j<4;j++){
   push(650-344*x,325+11*j-19*j,1,(-13+j*9)*(1-x));label(0,0,378,237,17,j==3?butter:lav);
   txt("Update",0,-18,56,ink,HEAVY);line(-70,52,70,52,ink,6);end();}
  if(x){enter(885,321,155.76);title("What might be",0,-49,66,cream,HEAVY,623);title("useful to you?",0,49,74,butter,SERIF,632);end();}
 }
}
void show(){
 if(T<35.13)discovery();
 else if(T<51.33){
  if(T<42.77)T=mix(29,36.29,(T-35.13)/7.64);
  else if(T<45.6)T=mix(36.3,38.99,(T-42.77)/2.83);
  else if(T<48.04)T=mix(39,41.97,(T-45.6)/2.44);
  else if(T<49.83)T=mix(41.98,44.11,(T-48.04)/1.79);
  else T=mix(44.12,45.98,(T-49.83)/1.5);
  protect();
 }else if(T<60.27){T=46+(T-51.33)*.96;shelves();}
 else if(T<72.33){if(T<64.25)T=56.3+(T-60.27)*.578;else if(T<68.78)T=58.61+(T-64.25)*1.15;else if(T<70.52)T=63.85+(T-68.78)*1.88;else T=67.16+(T-70.52)*1.82;feedback();}
 else if(T<83.06){T=70.5+(T-72.33)*1.21;mixer();}
 else if(T<96.7)gym(false);
 else if(T<103.13)waveforms();
 else if(T<105.5)ask(false);
 else if(T<110.3)gym(true);
 else if(T<114.83){T=117.6+(T-110.3)*1.3;cinema();}
 else if(T<116.56)ask(true);
 else if(T<132.8){
  if(T<120.4)T=124+(T-116.56)*1.22;
  else if(T<125)T=128.7+(T-120.4)*1.12;
  else if(T<129.18)T=134+(T-125)*.746;
  else T=137.12+(T-129.18)*.89;
  question();
 }
 else if(T<147.68)examples();
 else if(T<159.24)wonder();
 else{desk(indigo);title("Curiosity keeps you growing.",640,221,69);if(T>=161.45)title("Keep asking questions.",640,347,62,butter,SERIF);if(T>=163.14)title("Keep learning as you live.",640,455,61,mint,SERIF);}
}
}
void scene(){curious::show();}
