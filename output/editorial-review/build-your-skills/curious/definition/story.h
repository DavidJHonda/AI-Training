#include "numbered_heading.h"
namespace curious {
const C navy=0x16244a,red=0xb02542,wood=0xe8ac6e,orange=0xf27635;
void bball(double x,double y,double r,double angle=0){
 push(x,y,r/50,angle);dot(0,0,50,orange,ink,4);line(-50,0,50,0,ink,3);line(0,-50,0,50,ink,3);
 for(int k:{-1,1}){path(k*30,-40);Q(k*7,0,k*30,40);stroke(ink,3);}end();
}
void floorboards(double y,double h){
 rect(0,y,1280,h,wood);
 for(int i=-18;i<=18;i++)line(640+i*53,y,640+i*84,y+h,0xb87c4a,1.8);
 for(int i=1;i<=3;i++)line(0,y+i*h/4,1280,y+i*h/4,0xd59154,2);
}
void court(){
 desk(navy);
 head(T<6.5?"A play that works":T<10.7?"The defense adjusts":T<14?"Watch the defense":T<16.5?"Replay":T<19.46?"Which defender moved?":T<20.85?"Where’s the new opening?":"Blue 2 is open.",72,54);
 push(640,380,1.055);push(-640,-400);
 label(640,400,978,474,5,wood,5,9);
 for(int i=1;i<31;i++)line(153+i*31.5,166,153+i*31.5,632,0xce8c51,2);
 push();clip(153,166,974,467);path(273,166);L(273,265);B(273,692,1007,692,1007,265);L(1007,166);stroke(white,5);end();
 rr(640,266,253,201,0,0xb45c38,white,4);dot(640,366,62,0xb45c38,white,4);
 line(579,192,701,192,ink,9);dot(640,219,20,wood,white,6);
 double reset=e(5.97,.53),drive=e(3.4,1.27)-reset;
 double p=e(7,.97)-e(13.8,.62)+e(15.36,1.32);
 double h=e(3.53,1.24)-reset+e(7.09,.85)-e(13.86,.6)+e(15.36,1.22);
 double d=e(7,.86)-e(13.86,.6)+e(15.34,1.14);
 double xp=640+103*drive+31*d,yp=555-219*drive-54*d;
 if(T>=20.85){dot(927,376,59+5*beat(20.85,.6),butter);arrow(737,468,133,-66,navy,6);}
 auto player=[](double x,double y,C c,string a){dot(x+4,y+5,36,ink);dot(x,y,35,c,white,4);txt(a,x,y,34,white,HEAVY);};
 player(355,376,blue,"7"); player(xp,yp,blue,"4");player(927,376,blue,"2");
 player(355,271,red,"9");player(621-21*h,405-32*h,red,"5");player(927-185*p,271+146*p,red,"8");
 double u=e(4.73,.89),v=e(20.93,.51);
 if(T<6.5){double fade=e(5.83,.14);push();alpha(1-fade);bball(mix(xp+48,640,u),mix(yp-7,219,u)-79*sin(pi*u),17,T*70);end();if(T>5.55&&T<6.12)tick(719,211,1.2,pine);}
 else bball(mix(xp+46,896,v),mix(yp+12,415,v)-23*sin(pi*v),17,T*34);
 end();end();
}
void protect(){
 desk(indigo);numberedHeading(1,"It protects you",86);
 if(T<39){
 push(640,329,1+.04*beat(31,.64),-3);
 label(0,0,915,262,26,cream);bball(-300,0,85,15*T);txt("“I doubled my",111,-45,61,ink,HEAVY);txt("shooting accuracy.”",111,37,57,ink,HEAVY);end();
 if(T>=36.3)title("But what were they shooting before?",640,552,49,butter,SERIF,1150);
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
 double crowd=e(91.5,2.45);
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
 double delta=T-(T<91?88.46:95.76);
 // The same chest pass travels into the floor and back up in both gyms.
 double bx=640+delta*1190,ht=delta<0?-delta*(780+delta*560):delta*(704-delta*560);
 if(abs(delta)<.62){
  double impact=exp(-pow(delta/.036,2));
  oval(bx,589,74-ht*.135,14-ht*.03,0x874831);
  push(bx,533-ht+5*impact,1+.1*impact,0,1-.1*impact);bball(0,0,55,delta*420);end();
 }
 if(diagram){
  bball(640,427,55,-15);
  for(int k=0;k<2;k++){
   double x=k?961:319;
   if(T<110.4)continue;
   for(int i=0;i<3;i++){
    double u=fmod((T-110.4)*.56+i/3.,1.);
    push();alpha(1-u*u);path(640+(x-640)*(.22+.76*u),471-117*u);Q(640+(x-640)*(.31+.76*u),427-117*u,640+(x-640)*(.22+.76*u),383-117*u);stroke(butter,8);end();
   }
  }
 }else if(delta>0&&delta<2.2){
  for(int j=0;j<3;j++){double u=(delta-j*.1)/(T<91?1.6:.61);if(u<=0||u>=1)continue;
   push();alpha(1-u);CGContextAddEllipseInRect(g,CGRectMake(640-82-485*u,590-16-68*u,164+970*u,32+136*u));stroke(cream,6);end();}
 }
 if(T<91)head("Empty gym",62,51);else if(T<98.2)head("Full bleachers",62,51);
 else if(T<105.2)head("What happened to the echo?",62,50);
 else if(T<110.4)head("Why does a full gym sound different?",62,48);
 else head("People absorb some of the sound.",62,48);
}
void soundcheck(){
 desk(navy);
 if(T<105.2){
  head("What happened to the echo?",108,61);
  for(int i=0;i<2;i++){
   double y=277+187*i;
   txt(i?"Full gym":"Empty gym",221,y,44,cream,HEAVY);
   double t=e(98.2+.5*i,1.33);
   for(int j=0;j<int(109*t);j++){
    double a=2+75*exp(-j*(i?.19:.032))*(.46+.54*jitter(j+71));
    rr(400+7.1*j,y,5,2*a,2,i?mint:butter);}
  }
 }else{
  head("Ask AI",159,62);
  push(640,360,1,-2);label(0,0,961,205,26,cream);
  txt("Why does a full gym sound",0,-36,54,ink,HEAVY);
  txt("different from an empty one?",0,38,54,ink,HEAVY);end();
  if(T>108.1)for(int j=0;j<3;j++)dot(586+54*j,548,13+3*sin(T*7-j),mint);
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
 if(T>=119.6){txt("Is that why movie theaters",640,207,45,ink,HEAVY,648);txt("have so much carpet?",640,272,48,ink,BOOK,638);}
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
void upload(){
 desk(pine);
 double u=e(142.6,.77);
 head(T<142.6?"What does this button do?":T<153.5?"Try it with a practice schedule.":"What might be useful to you?",91,54);
 if(T<142.6){
 label(640,372,995,297,30,cream);txt("Ask a question",396,310,43,0x5e5a6a,BOLD);
 rr(362,432,300,87,39,blue);txt("+  Upload",362,430,43,white,HEAVY);
 push(835-375*e(139.1,1.5),540-99*e(139.1,1.5),1-.19*beat(141.3,.45),-14);
 path(0,0);L(53,52);L(27,53);L(35,90);L(13,94);L(5,57);L(-12,77);paint(white,ink,5);end();
 if(T>=141.3){push();alpha(1-e(141.3,1.25));oval(459,442,43+85*e(141.3,1),43+85*e(141.3,1),blue,white,4);end();}
 }else{
 double v=e(145.25,.73);
 push(640-295*v,400-19*v,.74+.26*u,-3);
 label(0,0,536,385,12,white);for(int i=-3;i<=3;i++)rr(i*60,-193,15,45,7,butter,ink,4);
 txt("Team practice",0,-104,47,ink,HEAVY);line(-224,-54,224,-54,ink,4);
 if(T>149.45)rr(0,100,457*e(149.45,.58),69,9,mint);
 txt("Tue   4 pm   Main gym",0,3,37,ink,BOLD);txt("Thu   5 pm   East gym",0,99,37,ink,BOLD);end();
 if(T>=146.3){enter(924,296,146.3,1);label(0,0,507,167,23,cream);txt("Where do we meet",0,-30,44,ink,HEAVY);txt("Thursday?",0,33,46,ink,HEAVY);end();}
 if(T>=149.19){enter(936,480,149.19,-2);balloon(0,0,484,"East gym at 5 pm.",mint,44);end();}
 }}
void show(){
 if(T<24.5)court();
 else if(T<29){
  desk(indigo,1);
  double p=e(24.5,.68);
  push(273,310,1,-8);
  bball(0,0,112,16+36*p);
  double x=-50+85*p,y=-34+27*p;
  line(x-63,y+68,x-152,y+180,ink,49);
  line(x-67,y+72,x-152,y+180,butter,29);
  dot(x,y,100,cream,ink,8);dot(x,y,81,sky,ink,6);
  push();CGContextAddEllipseInRect(g,CGRectMake(x-78,y-78,156,156));CGContextClip(g);
  bball(-x*.23,-y*.23,145,16+36*p);end();
  line(x-42,y-38,x-22,y-52,white,9);end();
  title("Curiosity",830,212,96,butter,HEAVY,706);
  txt("The desire to learn more",830,365,56,white,BOLD,736);
  txt("or explore something new.",830,445,56,white,BOLD,736);
 }
 else if(T<46)protect();else if(T<56.3)shelves();else if(T<70.5)feedback();else if(T<84)mixer();
 else if(T>=98.2&&T<110.4)soundcheck();else if(T<117.6)gym(T>=110.4);else if(T<124)cinema();else if(T<138.6)question();else if(T<157.88)upload();
 else {desk(indigo);title("Curiosity keeps you growing.",640,221,69);if(T>=160.07)title("Keep asking questions.",640,347,62,butter,SERIF);if(T>=161.3)title("Keep learning as you live.",640,455,61,mint,SERIF);}
}
}
void scene(){curious::show();}
