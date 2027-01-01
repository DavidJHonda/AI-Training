#include "numbered_heading.h"
namespace nextLesson {
const C navy=0x172b54,clay=0xa92a45,azure=0x246c99,denim=0x204a85,sand=0xf7d398,grass=0x439277,skin=0xc88254;
void rays(double x,double y,double r,double t,C c=butter){
 push(x,y,1,T*3);for(int i=0;i<12;i++){
 push(0,0,1,i*30);double p=beat(t,.75);if(p>0)line(r,0,r+35*p,0,c,8);end();}end();}
void skyway(double x,double y,double z,C c){
 push(x,y,z);dot(-49,0,32,c);dot(0,-20,49,c);dot(54,-4,36,c);rr(0,16,190,38,19,c);end();}
void cap(double x,double y,double z,double a){
 push(x,y,z,a);path(-118,-12);L(-118,92);Q(0,47,118,92);L(118,-12);paint(blue,ink,7);
 path(0,-119);L(215,-28);L(0,61);L(-215,-28);paint(azure,ink,8);line(-154,-30,-12,-90,sky,6);
 line(0,-28,160,0,butter,8);dot(0,-28,13,butter,ink,4);
 push(160,1,1,9*sin(3.2*T));line(0,0,0,95,ink,12);line(0,0,0,95,butter,6);
 path(0,88);Q(-24,116,-19,161);L(19,161);Q(24,119,0,88);paint(butter,ink);
 for(int i=-1;i<2;i++)line(i*6,125,i*7,157,gold,4);
 dot(0,88,13,gold,ink);end();end();
}
void sign(string s,double x,double y,C c,bool left,double t){
 if(T<t)return;push(x,y+110*(1-ramp(t)),1,(left?-3:3)*(1+beat(t,.42)));
 int d=left?-1:1;path(-d*185,-49);L(d*145,-49);L(d*198,0);L(d*145,49);L(-d*185,49);paint(c,ink,6);dot(-d*163,0,6,ink);txt(s,-d*6,0,43,ink,HEAVY,272);end();
}
void intro(){
 if(T<10.6){
  bg(indigo,1);
  if(T<4.25){
   cap(930,296+12*sin(2*T)-100*(1-e(0,.64)),1.16,-12+7*sin(2*T));
   title("What do you",349,199,79,cream,HEAVY,595);
   title("want to be",349,305,87,butter,SERIF,600);
   title("when you grow up?",349,414,63,cream,HEAVY,598);
   if(T>2.26){enter(947,510,2.26,4);tag("Again?",0,0,48,mint);end();}
  }else{
   double p=e(4.25,1.4);cap(940,325,1.08-.25*p,8-14*p);
   if(T<6.57){title("One more",340,263,84);title("question…",340,382,95,butter,SERIF,580);}
   else {title("Will that job",342,201,76);title("even exist",342,310,94,butter,SERIF,580);
   title("by the time you’re",342,420,53);title("ready for it?",342,496,57);
   push(941,138+9*sin(T*4),1,9);title("?",0,0,136,mint);end();}
  }
 }else{
  bg(sky);dot(1074,145,86,butter);skyway(945-9*(T-11),144,1,white);skyway(156+10*(T-11),115,.72,white);
  oval(241,718,750,244,grass,ink,5);oval(1010,764,840,339,mint,ink,5);
  path(356,690);Q(279,506,887,456);Q(582,548,760,690);paint(cream,ink);
  rr(925,374,34,465,7,peach,ink,6);line(933,229,933,586,0xbb6742,4);
  sign("Teacher",896,185,butter,true,10.6);sign("Electrician",973,324,white,false,11.04);sign("Designer",891,464,lav,true,11.48);
  title("How will AI",357,240,75,white,HEAVY,610);title("change each",357,340,78,white,HEAVY,605);title("career?",357,439,92,butter,SERIF);
 }
}
void classroom(){
 bg(0xf2bb74,3);rr(640,235,1060,364,10,0xcd7740,ink,6);rr(640,231,1024,329,2,pine,ink,5);
 txt("Fractions",385,197,73,cream,SERIF);line(221,261,221+333*ramp(16.5,.72),261,butter,6);
 push(774,231);dot(0,0,113,cream,ink,5);for(int j=0;j<8;j++){push(0,0,1,45*j);
 path(0,0);L(0,-112);Q(46,-112,79,-79);paint(j<3&&T>16.52+j*.4?butter:white,pine,4);end();}end();
 txt("3",1000,166,72,white,HEAVY);line(954,230,1046,230,white,6);txt("8",1000,291,72,white,HEAVY);rr(398,393,103,16,5,white,ink,3);
 for(int j=0;j<4;j++){
  double x=166+316*j;C c=accents[j];rr(x,632,255,138,55,c,ink,7);dot(x,530,64,j==0||j==2?0x4d2f28:navy,ink,6);
  if(j==2){dot(x-37,495,34,0x4d2f28);dot(x+30,500,33,0x4d2f28);}
  rr(x,669,284,95,25,denim,ink,6);
  if((j==1||j==3)&&T>18.72+j*.21){
   enter(x,418,18.72+j*.21,j==1?-9:8);dot(0,0,52,cream,ink,6);txt("?",0,0,65,clay,HEAVY);end();
  }
 }
}
void circuit(){
 bg(denim,2);
 push(311,324,1,-7);label(0,0,397,476,12,butter,6,10);rr(-166,0,35,474,6,gold,ink);txt("MANUAL",14,-143,61,ink,HEAVY,287);
 rr(12,28,271,201,11,navy,ink);
 path(38,-59);L(-52,46);L(13,46);L(-7,114);L(81,0);L(22,0);paint(butter,ink);
 line(-104,183,130,183,ink,7);end();
 double p=e(24.28,1.02);push(849,332);
 label(0,0,556,433,19,cream,6,10);
 for(int j:{-1,1})for(int i:{-1,1}){dot(i*249,j*187,10,sky,ink,3);line(i*249-4,j*187-4,i*249+4,j*187+4,ink,3);}
 for(int k=-1;k<=1;k++){
  int y=k*107;rr(0,y,420,72,14,0xd7dfe7,ink,4);C c=k==0?coral:k>0?teal:blue;
  line(-208,y,k?195:-41,y,ink,22);line(-208,y,k?195:-41,y,c,12);
  if(!k){line(42,y,208,y,ink,22);line(42,y,208,y,c,12);rr(-43,y,29,25,4,gold,ink,4);rr(43,y,29,25,4,gold,ink,4);}
  for(int i:{-1,1})rr(184*i,y,26,51,6,white,ink,4);
 }
 if(p>.96){rays(0,0,99,25.32,clay);tag("Loose connection",-47,178,30,butter,-2);}
 if(T>=24.24){push(-403+403*p,-179+179*p,1.18*ramp(24.24,.33),-57);
 rr(0,154,42,125,17,mint,ink,6);dot(0,0,98,butter,ink,6);dot(0,0,83,white,ink,5);
 push();CGContextAddEllipseInRect(g,CGRectMake(-80,-80,160,160));CGContextClip(g);push(403*(1-p),179*(1-p),1,57);
 for(int i:{-1,1}){line(i*40,0,i*115,0,ink,30);line(i*40,0,i*115,0,coral,19);rr(i*40,0,34,34,4,gold,ink);line(i*19,0,i*27,0,ink,8);}end();end();end();}
 end();
}
void printArt(double x,double y,double z,int j,double a){
 push(x,y,z,a);C c=accents[j%6];label(0,0,280,364,3,cream,5,10);rect(-127,-168,254,336,c);
 txt("AFTER",0,-119,56,ink,FAT,226);txt("HOURS",0,-61,56,ink,FAT,226);
 push();clip(-127,-23,254,191);dot(45*sin(j*2),68,75,j%3?coral:butter);
 for(int i=0;i<4;i++){double h=65+31*i;path(-128,h);Q(-75,h+43*sin(i+j),-3,h);Q(55,h-49*cos(i+j),128,h-12);L(128,170);L(-128,170);paint(i==3?ink:i==2?navy:i?blue:lav,ink,3);}end();end();
}
void posters(){
 bg(clay,1);
 double p=e(31.22,.85);
 for(int j=0;j<20;j++)if(j!=8){
  double s=.38*(.87+.13*e(28.16+.075*j,.25))*(1-.34*p);
  push();alpha((1-.78*p)*e(28.12+.072*j,.22));printArt(263+188*(j%5),98+155*(j/5),s,j,jitter(j)*6-3);end();}
 printArt(mix(827,640,p),mix(253,330,p),mix(.38,1.46,p),8,-3*p);
 if(T>30.26)cursor(1100-290*e(30.26,1.1)+30*p,550-280*e(30.26,1.1)+195*p,1.5-.3*beat(31.2));
}
void stackBooks(double x,double y,double z,double t){
 push(x,y,z);for(int j=0;j<3;j++){
  double k=e(t+j*.24,.39);
  push((j==1?-1:1)*14,90-j*90-90*(1-k),1,j==1?-3:1);
  label(0,0,380-j*15,87,15,accents[j],6,7);rr(10,0,339-j*15,55,8,white,ink,4);
  for(int i=-1;i<=1;i++)line(-123,i*11,143,i*11,sand,3);
  if(j!=1){path(-92,-6);L(-92,69);L(-71,51);L(-50,69);L(-50,-6);paint(j?blue:coral,ink,4);}end();
 }end();
}
void bridge(){
 if(T<44.66){
  bg(teal,2);double p=e(37.3,.75);
  if(T<37.6){
   push(640,331,1-0.1*p,-2);alpha(1-e(37.4,.24));title("AI will change",0,-69,92);title("how people do their jobs.",0,62,74,butter,SERIF,1126);end();
  }
  for(int j=0;j<3;j++){
   double t=37.51+j*.75;if(T<t)continue;
   enter(244+397*j,294-41*e(41.8,.61),t);
   if(j==0)stackBooks(0,0,.72,t);
   if(j==1){rr(0,-87,106,78,15,butter,ink,6);label(0,16,276,185,20,peach,6,8);
    rr(0,-27,278,106,22,coral,ink,6);for(int i:{-1,1})rr(i*79,27,39,60,5,butter,ink,5);
    push(15,4,1,-12);rr(0,0,72,50,8,white,ink,3);tick(0,0,1.14);end();}
   if(j==2){push(-16,-25,1.31,0);glass(0,0,1.1);tick(0,0,1.79,navy);end();}
   title(vector<string>{"Knowledge","Experience","Judgment"}[j],0,193,49,cream,HEAVY,357);end();
  }
  if(T>41.91){enter(640,566,41.91);title("You can start developing them now.",0,0,52,butter,SERIF,1145);end();}
 }else{
  bg(grape,1);
  if(T<50.24){
   double p=e(47.9,.98);
   push(640,324,1-.31*p,-3+3*p);
   title("What do you want to do",0,-74,74,white,HEAVY,1144);title("for the rest of your life?",0,48,81,butter,SERIF,1161);
   end();
  }else{
   title("What would I like",640,248,91,cream,HEAVY,1140);title("to try next?",640,380,114,butter,SERIF,1070);
   if(T>52.67){enter(640,545,52.67,-1);tag("Four moves you could make",0,0,38,mint);end();}
  }
 }
}
// An afternoon in the clinic. Each extra step extends the trail.
void footprint(double x,double y,double z,double a,C c){
 push(x,y,z,a);path(-26,-1);B(-27,-67,39,-63,26,-4);L(14,20);L(-16,20);paint(c,ink,4);
 rr(-1,39,34,23,9,c,ink,4);for(int i=0;i<3;i++)line(-14,-20+11*i,15,-19+11*i,ink,3);end();
}
void clinic(){
 bg(indigo,2);numberedHeading(1,"Learn from people in the field",88);
 if(T<62.88){
  push(321,391+7*sin(2.5*T),1,-6);
  for(int j:{-1,1}){line(j*54,-127,j*107,-216,ink,33);line(j*54,-127,j*107,-216,mint,23);}
  label(0,19,376,355,23,cream,6,11);rr(0,-151,86,34,6,ink);rr(0,-163,55,56,10,sky,ink,5);
  rr(0,-45,106,38,6,coral);rr(0,-45,38,106,6,coral);
  txt("Maya",0,61,70,ink,HEAVY);rr(0,139,323,70,11,navy);txt("VISITOR",0,138,38,mint,MONO);end();
  if(T<59.6){title("A career",866,331,73);title("in medicine",866,433,71,butter,SERIF);}
  else {title("Shadowing",867,275,69);title("a physical",867,367,69,butter,SERIF);title("therapist",867,457,69,butter,SERIF);}
 }else if(T<66.4){
  label(640,360,990,273,43,cream,6,12);path(200,485);L(176,567);L(318,490);paint(cream);path(196,497);L(176,567);L(300,497);stroke(ink,6);
  txt("“What’s the hardest part",640,302,63,ink,HEAVY,935);
  txt("of your job?”",640,412,78,teal,SERIF);
 }else {
  title("“Keeping someone motivated",640,221,54,cream,HEAVY,1170);
  title("when they can’t see how much",640,300,53,cream,HEAVY,1160);
  title("progress they’ve made.”",640,386,62,butter,SERIF,1110);
  for(int i=0;i<10;i++){double k=e(66.51+.34*i,.24);if(k)footprint(157+i*108,536+(i%2?30:-30),.76*k,i%2?83:97,i<3?lav:mint);}
 }
}
void bedroom(){
 bg(denim,2);numberedHeading(2,"Build real depth",88);
 if(T<75.42){
  push(323,388,1,-4);label(0,0,430,319,4,cream,6,9);
  for(int j=-2;j<=2;j++)line(74*j,-130,74*j,130,0xb9cee0,2);
  for(int i=-2;i<=2;i++)line(-190,i*55,190,i*55,0xb9cee0,2);
  path(-144,94);L(-144,-32);L(-40,-110);L(128,-25);L(128,94);L(-144,94);stroke(navy,7);
  path(-188,-6);L(-40,-116);L(169,-7);stroke(blue,9);rr(48,23,83,59,2,sky,navy,5);
  rr(-69,41,62,101,2,butter,navy,5);pencil(-24+124*e(71.9,2),95,1.44,33);end();
  title("Ben",882,315,96);if(T>73.7)title("Architecture",882,447,70,butter,SERIF,640);
  return;
 }
 // Room scale is 1 px per unit. Door swings in from its bottom hinge.
 double a=41*e(84.34,2.73)-11*beat(87.08,.34)-41*e(87.69,.94)+90*e(89.34,.92);
 double move=e(88.63,.67);
 push(170,183);
 rr(325,208,666,425,5,ice,navy,9);
 push();alpha(.21);for(int i=1;i<16;i++)line(i*41,0,i*41,417,azure,2);for(int i=1;i<10;i++)line(-3,42*i,653,42*i,azure,2);end();
 line(-4,0,-4,425,ink,13);line(-4,0,654,0,ink,13);line(654,0,654,425,ink,13);line(-4,420,131,420,ink,13);line(339,420,654,420,ink,13);
 rr(549,153,167,282,13,cream,ink,5);rr(549,53,128,55,14,white,ink,4);
 rr(549,201,163,180,9,lav,ink,5);line(476,144,623,144,grape,7);
 rr(165,41,195,81,7,sand,ink,5);line(165,0,165,81,ink,4);
 double x=331-228*move,y=239-71*move;
 push(x,y,1,0);rr(0,0,158,93,7,butter,ink,6);txt("Desk",0,0,38,ink,HEAVY);end();
 for(int i=0;i<19;i++){double th=-i*pi/36;dot(132+204*cos(th),420+204*sin(th),3.6,azure);}
 push(132,420,1,-a);rr(102,0,204,15,3,teal,ink,4);dot(184,-6,9,gold,ink,4);end();dot(132,420,10,ink);
 if(T>86.96&&T<88.65){rays(275,282,24,86.99,clay);dot(275,282,30,coral,ink,4);cross(275,282,.9,white);}
 end();
 if(T<79.94){title("Draw rooms",1045,324,53,cream,HEAVY,398);title("to scale",1045,410,62,butter,SERIF,352);double u=e(75.47,2.44);line(166,156,166+659*u,156,mint,4);pencil(166+659*u,157,.62,74);}
 else if(T<86.96){title("AI’s layout",1040,322,54,cream,HEAVY,370);if(T>83)title("Looks great…",1040,408,47,butter,SERIF,376);}
 else if(T<89.4){title("The door",1040,321,54);title("hits the desk.",1040,407,49,butter,SERIF,392);}
 else {title("Try again",1040,323,55);if(T>90.08){dot(1040,448,57,mint,ink,5);tick(1040,448,2,ink);}}
}
void can(double x,double y,C c,string s,double a=0){
 push(x,y,1,a);rr(0,0,142,182,19,white,ink,6);rr(0,0,141,140,6,c,ink,4);
 for(int j:{-1,1})rr(0,j*88,149,16,7,ice,ink,4);
 txt(s,0,0,33,ink,HEAVY,102);end();
}
void volunteer(double x,double y){
 push(x,y,1,-4);label(0,0,466,229,25,white,6,11);
 rr(0,-67,458,89,18,clay);txt("VOLUNTEER",0,-68,39,white,HEAVY);
 txt("Luis",0,43,85,ink,SERIF);end();
}
void raisedHand(double x,double y,double z){
 push(x,y,z,-5);
 path(-80,260);L(-75,103);Q(-159,34,-178,-57);
 B(-184,-83,-149,-93,-130,-64);L(-96,-15);
 L(-103,-176);B(-104,-218,-60,-219,-56,-181);
 L(-47,-70);L(-43,-225);B(-38,-257,6,-256,6,-216);L(8,-75);
 L(20,-193);B(23,-230,66,-229,65,-189);L(59,-60);
 L(76,-149);B(81,-180,122,-177,119,-140);L(111,-1);
 Q(109,62,73,104);L(77,260);paint(skin,ink,7);
 path(-98,-13);Q(-37,-18,-12,44);stroke(0x814633,6);
 rr(-3,311,215,316,15,blue,ink,7);rr(-3,162,218,62,8,butter,ink,7);dot(71,162,10,cream,ink,4);
 end();
}
void food(){
 bg(teal,1);numberedHeading(3,"Step into responsibility",88);
 if(T<98.72){
  double p=e(93.4,.8);
  volunteer(321,318);if(T>94.33)title("Two years",321,519,57,butter,SERIF);
  push(885,424);path(-226,-71);L(-152,-172);L(159,-172);L(232,-71);paint(sand,ink);
  can(-126,-87-82*p,peach,"BEANS",-13);can(133,-84-72*e(93.9,.88),mint,"SOUP",11);can(0,-86-48*e(94.33,.72),butter,"CORN");
  label(0,46,453,226,6,0xd99556,6,9);rr(0,54,380,111,4,cream,ink,4);txt("FOOD DRIVE",0,54,48,ink,HEAVY,353);
  path(-228,-70);L(-288,2);L(-62,2);L(0,-70);paint(sand,ink);path(0,-70);L(67,2);L(284,2);L(228,-70);paint(sand,ink);end();
 }else{
  title("“Who’s willing",372,285,74,cream,HEAVY,648);title("to take the lead?”",362,397,65,butter,SERIF,613);
  double p=e(105.88,.85);
  volunteer(941,376+444*p);raisedHand(991,935-543*p,.9);
  if(T>=106.56&&T<107.4)for(int j=-2;j<=2;j++){push(983,340,1,j*40);line(0,-202,0,-201-36*beat(106.56,.85),butter,7);end();}
 }
}
void mark(double x,double y,double width){
 static CGImageRef logo=[](){auto p=CGDataProviderCreateWithFilename("mark.png");auto l=CGImageCreateWithPNGDataProvider(p,nullptr,false,kCGRenderingIntentDefault);CGDataProviderRelease(p);return l;}();
 push(x,y);CGContextScaleCTM(g,1,-1);CGContextDrawImage(g,CGRectMake(-width/2,-width*.378,width,width*.756),logo);end();
}
void pointerName(double x,double y,string s,C c){
 push(x,y,1,-5);path(0,0);L(20,70);L(33,37);L(67,28);paint(c,ink,4);
 rr(92,72,134,59,20,c,ink,4);txt(s,92,72,35,ink,HEAVY);end();
}
void twins(){
 bg(grape,2);numberedHeading(4,"Make something real",88);
 if(T<119.96){
  label(636,367,899,413,29,navy,7,10);rr(636,362,851,354,10,T<117.92?cream:0x113382);
  rr(636,594,1026,42,15,ice,ink,6);rr(636,584,166,16,6,navy);
  if(T<117.92){
   if(T<112.74){
    txt("Learn about AI",636,315,76,ink,HEAVY,758);
    line(391,380,391+487*e(110.8,1.7),380,teal,11);
   }else{
    rr(636,250,733,77,36,white,ink,4);txt("AI course for high schoolers",662,249,38,ink,HEAVY,596);
    push(314,243,1);dot(0,0,15,white,ink,5);line(11,11,25,25,ink,6);end();
    for(int j=0;j<3;j++){double offset=127*e(113.4+j*.79,.62);push();clip(248,300,775,224);
     for(int i=0;i<3;i++){double y=354+i*137-offset;double x=395+243*j;
      rr(x,y,196,104,6,accents[(i*2+j)%6],ink,4);for(int k=-1;k<=1;k++)line(x-71,y+k*19,x+53-k*18,y+k*19,ink,6);}
     end();}
    if(T>115.45)stamp("No good fit",634,405,115.45,clay,.88);
   }
  }else{
   for(int j=0;j<3;j++){double p=e(117.92+.14*j,.53);push(390+j*242,651-298*p,.95,j*3-3);alpha(p);page(0,0,1.41,accents[j],0,p);end();}
  }
  pointerName(128+224*e(110.77,1.7)+32*sin(T*2.1),462-72*e(110.77,1.9)+38*cos(T*2.1),"Luke",butter);
  pointerName(958-85*e(110.77,2)+25*sin(1.73*T),453-34*e(110.77,1.5)+48*sin(T*1.5),"Nate",mint);
 }else{
  double p=e(119.96,.47);rr(640,381,873+149*p,421,22,0x0f2e7a,ink,7);
  push(640,369,.9+.1*p);mark(0,-52,248);txt("Be Smarter", -213,110,69,white,HEAVY,359);txt("Than the Tool",187,110,61,white,SERIF,392);end();
 }
}
void closing(){
 if(T<132.4){
  bg(clay,2);
  if(T<125.28){title("So, what’s",640,248,102);title("your move?",640,407,125,butter,SERIF);}
  else{
   title("One thing",298,256,82,cream,HEAVY,515);title("this week.",298,377,85,butter,SERIF,526);
   push(896,328,1,3);notebook(0,0,562,398);
   txt("This week",0,-105,51,ink,HEAVY);line(-241,-58,241,-58,teal,5);
   for(int j=0;j<7;j++){double a=(j-3)*70;txt(vector<string>{"M","T","W","T","F","S","S"}[j],a,-14,33,navy,HEAVY);dot(a,49,28,ice,ink,3);}
   double p=e(128.5,.52);dot(0,49,29*p,mint,ink,3);if(T>=128.96)tick(0,49,.94,ink);
   if(T>129.29)txt("Talk to a physical therapist",0,130,32,teal,HEAVY,508);end();
  }
 }else{
  bg(indigo,1);title("You know how to be",640,159,74);title("smarter than the tool.",640,266,84,butter,SERIF,1144);
  if(T>134.77)title("Keep learning.",T<135.94?640:640-233*e(135.59,.35),406,55);
  if(T>135.94){enter(865,406,135.94);title("Keep building.",0,0,55);end();}
  if(T>137.26){enter(640,526,137.26);title("Make your move.",0,0,83,mint,HEAVY,1024);end();}
 }
}
}
void scene(){
 using namespace nextLesson;
 if(T<16.3)intro();else if(T<21.65)classroom();else if(T<28.15)circuit();else if(T<35.17)posters();
 else if(T<54.78)bridge();else if(T<71.07)clinic();else if(T<91.23)bedroom();else if(T<108.07)food();
 else if(T<123.13)twins();else closing();
}
