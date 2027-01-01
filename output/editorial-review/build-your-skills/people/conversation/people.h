#include "numbered_heading.h"
namespace team {
constexpr C tan=0xce784c,warm=0xf9b682,wood=0xe79a64,blonde=0xa24e36,wall=0x175779;
void surface(double y){
 rect(0,y,1280,720-y,wood);line(0,y,1280,y,ink,7);
 for(int i=0;i<13;i++){double x=100*i+17;line(x,y+14+int(133*jitter(i)),x+75,y+14+int(133*jitter(i)),0xc57850,2);}
}
void room(C c=wall){
 desk(c);push();alpha(.15);path(0,0);L(314,0);L(13,603);L(0,603);paint(sky);
 path(354,0);L(432,0);L(131,603);L(53,603);paint(sky);end();
}
// Three-quarter side profiles. The head rotates at the neck, with a separate
// shoulder movement, gaze, eyebrow and hand following the sheet of paper.
void student(double x,double y,double s,bool maya,double quiet,double talk=0,double nod=0){
 C skin=maya?tan:warm,shadow=maya?0xad503b:0xd58159,hair=maya?ink:blonde,coat=maya?mint:lav;
 push(x,y,s);if(!maya)CGContextScaleCTM(g,-1,1);
 double breath=2*sin(T*2.8+(maya?0:2)),slump=quiet*17;
 rr(-92,-67,89,144,36,0xe96c4e,ink,6);
 push(-slump*.55,slump+breath);
 if(maya){path(-69,-221);Q(-93,-100,-123,-74);Q(-37,-42,-7,-123);L(-16,-223);paint(ink);}
 path(-90,20);Q(-91,-112,-39,-130);L(6,-129);Q(61,-119,67,22);paint(coat,ink,6);
 path(-52,-131);Q(-128,-160,-95,-97);L(-48,-67);L(-4,-104);paint(maya?teal:grape,ink,5);
 path(-32,-179);L(16,-157);L(14,-120);Q(-2,-99,-40,-129);paint(skin,ink,5);
 path(-31,-171);L(19,-161);L(14,-133);Q(-19,-140,-31,-158);paint(shadow);
 path(-42,-133);Q(-9,-114,17,-125);L(35,-113);Q(6,-86,-48,-118);paint(coat,ink,5);
 line(-14,-101,-13,-65,ink,4);line(20,-102,28,-72,ink,4);
 push(0,-168,1,quiet*14+nod);
 // Profile contour and hair.
 path(-59,-56);Q(-28,-135,38,-85);Q(62,-74,57,-39);L(71,-13);Q(74,-8,57,-7);L(54,17);Q(53,31,37,30);Q(0,25,-20,4);L(-49,-13);paint(skin,ink,5);
 if(maya){
  path(-70,52);Q(-106,-101,-39,-102);Q(34,-134,65,-74);Q(47,-58,17,-65);Q(9,-43,-11,-31);L(-20,-1);Q(-27,30,-53,64);paint(ink);
  path(-59,-73);Q(-19,-106,32,-88);stroke(0x57426a,6);
  line(-42,-51,-15,-66,butter,6);line(-38,-42,-11,-57,butter,5);
 }else{
  path(-54,12);L(-76,-18);L(-65,-18);Q(-94,-65,-55,-88);Q(-59,-111,-28,-104);Q(4,-127,28,-101);Q(64,-113,67,-88);Q(88,-54,35,-63);L(14,-72);L(-4,-40);L(-7,-15);L(-34,-13);paint(hair,ink,6);
  path(-37,-88);Q(-21,-104,2,-89);stroke(peach,5);
 }
 oval(-15,-14,14,18,skin,ink,4);path(-20,-17);Q(-10,-25,-9,-9);stroke(shadow,4);
 if(maya)dot(-15,2,5,butter,ink,2);
 double blink=beat((maya?1.8:2.6)+floor((T-(maya?1.8:2.6))/4.3)*4.3,.17);
 push(40,-29,1,quiet*6,max(.08,1-blink));
 path(-12,0);Q(-4,-8,9,-2);Q(2,6,-12,0);paint(white,ink,2.5);
 oval(3-quiet,0,3.8,4.4,ink);end();
 line(26,-44+quiet*4,49,-45-quiet*6,ink,4);
 if(!maya){rr(38,-29,42,30,10,0xffffff);rr(38,-29,35,23,8,skin);line(-3,-27,17,-28,ink,4);path(26,-29);Q(36,-36,48,-29);stroke(ink,3);oval(41,-28,4,5,ink);path(17,-29);Q(19,-45,59,-43);L(56,-20);Q(53,-11,23,-15);L(17,-29);stroke(ink,4);}
 double open=talk*(.5+.5*sin(24*T));
 path(31,3+quiet*8);Q(43,9-quiet*5,55,2);Q(46,8+10*open,31,3+quiet*8);paint(ink,ink,2.3);
 end();end();
 // Resting arm and a hand in the foreground.
 if(maya){
  path(-66,-85);Q(-95,-69,-73,4);Q(-57,20,21,14);L(80,9);L(77,-35);L(-26,-33);Q(-26,-63,-39,-74);paint(mint,ink,5);
  path(-27,-33);L(-42,-26);stroke(ink,4);rr(67,-14,24,48,8,teal,ink,4);
  path(79,-28);L(105,-28);Q(121,-26,137,-7);Q(145,6,132,7);L(79,5);paint(tan,ink,4);
  line(117,-9,127,5,ink,3);line(103,-8,114,4,ink,3);
 }else{path(-61,-86);Q(-94,-82,-75,-12);Q(-69,8,-39,9);L(69,7);L(63,-42);L(-24,-49);Q(-20,-73,-32,-82);paint(coat,ink,6);
 path(-22,-48);L(-39,-40);stroke(ink,4);
 rr(59,-17,26,52,7,maya?teal:grape,ink,5);
 path(72,-32);L(98,-34);Q(118,-33,132,-13);Q(143,2,128,0);L(72,-1);paint(skin,ink,5);
 line(107,-16,124,-2,ink,3);line(98,-12,107,-2,ink,3);}end();
}
void speech(double x,double y,double width,Words lines,double z,C c=white,int dir=0,string who=""){
 int n=lines.size();double step=z*1.28,h=step*n+45;
 push(x,y);label(0,0,width,h,21,c,5,7);
 if(dir){push(0,h*.5);if(dir<0)CGContextScaleCTM(g,-1,1);
 double p=width*.33;path(p-27,-5);L(p+49,32);L(p+22,-5);stroke(ink,8);
 path(p-30,-8);L(p+44,26);L(p+19,-8);paint(c);end();}
 for(int i=0;i<n;i++)txt(lines[i],0,step*(i-(n-1)*.5),z,ink,BOLD,width-48);
 if(!who.empty())tag(who,dir*width*.28,-h*.5-2,28,dir<0?mint:butter,dir*3);
 end();
}
// A table by the window. The two people, the mugs and the empty place
// appear again when an apology becomes a kept promise.
void glint(double x,double y,double size,C color=butter){
 push(x,y,size);path(0,-29);Q(3,-2,21,0);Q(3,1,0,29);Q(-3,2,-21,0);Q(-3,-2,0,-29);paint(color);end();
}
void cup(double x,double y,double size,C color){
 push(x,y,size);
 oval(0,4,72,13,ink);oval(0,-1,69,12,cream,ink,4);
 oval(49,-41,21,19,color,ink,5);oval(50,-41,11,9,ink);
 path(-48,-65);L(-42,-14);Q(-35,9,24,-3);Q(42,-4,44,-32);L(47,-65);paint(color,ink,5);
 oval(0,-64,48,10,white,ink,5);oval(0,-62,39,5,0x763e34);
 path(-33,-45);L(-30,-25);stroke(white,6);
 for(int k=0;k<2;k++){
  double a=sin(T*3+k+.03*x)*9;
  push();alpha(.55);path(22*k-12,-85);Q(22*k-12+a,-99,22*k-14,-111);Q(22*k-14-a,-126,22*k-11,-135);stroke(cream,4);end();}
 end();
}
void booth(double y,bool two=true){
 bg(0x164b56,3);
 push(640,0);clip(-442,0,884,y-70);rect(-446,0,892,y,0xf99c6c);dot(233,174,99,0xffda87);
 for(int j=0;j<2;j++)for(int i=0;i<11;i++){
  int h=(j?291:193)+int(jitter(i*19+j*35)*123);
  double x=-500+i*108+14*j+9*sin(T*.32);
  rect(x,h,118,407,j?0x355376:0xc76659);
  for(int k=0;k<4;k++)for(int m=0;m<3;m++)if(jitter(i*7+k+5*m)>.36)rect(x+12+27*m,h+22+43*k,13,20,j?0xffc473:0xee9560);
 }
 for(int i:{-1,1}){rect(i*340-12,0,24,y,ink);path(i*300,0);L(i*254,0);L(i*(254-166),500);L(i*(300-166),500);push();alpha(.12);paint(white);end();}
 end();
 for(int i:{-1,1}){line(640+i*445,0,640+i*445,y-70,ink,12);
  push(640+i*513,104);line(0,-120,0,0,ink,7);dot(0,18,26,butter,ink,4);path(-64,14);Q(-58,-29,0,-36);Q(55,-33,64,14);paint(coral,ink,6);end();}
 rr(640,y-61,1360,180,60,0x9e3444,ink,8);
 if(!two)rr(1040,y-60,253,154,30,0xbe4b48,ink,8);
 surface(y);
}
void twoFriends(double y,double s,double quiet,double l,double r,double when){
 student(241,y,s,true,quiet,l,2*sin(T*3)*l);
 student(1033,y,s,false,0,r,2*sin(T*3)*r-7*beat(when,.72)-4*beat(when+.76,.62));
 cup(428,y+23,.93,butter);cup(772,y+21,.98,white);
}
void chatScene(){
 if(T<5.48){
  booth(544);twoFriends(544,1.19,0,T<2.48,T>3,1.74);
  if(T<2.86){push(640,103,1+.02*e(0,2),-1);rr(0,0,820,177,30,ink);title("Think of someone",0,-34,65);title("you enjoy being with.",0,42,61,butter,SERIF,762);end();}
  else speech(640,110,716,{"What makes you feel","comfortable around them?"},47,white);
  return;
 }
 if(T<10.34){
  desk(indigo);double t=T-5.48;
  // Three weeks pass on a tear-off desk calendar.
  push(282,330,1,-6);
  label(0,0,310,323,21,cream,5,9);
  int n=min(3,int(t/.67));double v=e(5.48+n*.67+.17,.49);
  rr(0,-107,309,108,19,coral,ink,5);txt("MAY",0,-104,50,white,HEAVY);
  for(int x:{-88,88})rr(x,-161,22,54,11,white,ink,5);
  txt(to_string(3+min(n+1,3)*7),0,54,116,ink,HEAVY);
  if(n<3){push(-560*v,48-235*v,1,-65*v);rr(0,0,302,213,12,cream,ink,3);txt(to_string(3+n*7),0,3,116,ink,HEAVY);end();}end();
  speech(853,256,625,{"I’ve got an interview","in a few weeks."},48,lav,1);
  if(T>=8.01){enter(822,446,8.01);speech(0,0,637,{"How did it go?"},54,mint,-1);end();}
  return;
 }
 booth(546);twoFriends(546,1.16,0,T<12,T>12,11.55);
 speech(480,87,539,{"I see it differently."},47,cream,-1);
 if(T>11.98){enter(720,220,11.98);speech(0,0,375,{"Tell me more."},46,mint,1);end();}
}
void bridge(){
 if(T<23.4){
  desk(pine);
  double d=e(16,1);push(640,321-166*d,1-.27*d,-3+3*d);title("People skills",0,0,111,cream,HEAVY);end();
  // A single thread joins two separate voices, crosses a disagreement and reconnects.
  double a=e(16.35,1.9),b=beat(18.96,1.75);
  for(int i:{-1,1}){
   double x=640+i*(455-153*a+64*b);
   push(x,361+27*(1-a),a,i*(6+8*b));label(0,0,246,153,59,i<0?mint:lav,6,8);
   path(34*i,62);L(84*i,111);L(82*i,62);paint(i<0?mint:lav,ink,6);
   for(int j=-1;j<2;j++)dot(j*46,-2-10*sin(T*6+j),12,ink);end();
  }
  if(T>17.21){
   double u=e(17.21,.86);
   push(640,362,u);path(-162-60*b,0);B(-64,-130*b,64,130*b,162+60*b,0);stroke(butter,9);
   glint(0,0,1.42+.32*sin(5*T),butter);end();}
  if(T>=16.35){string caption=T<19?"Friends and family":T<20.48?"Working through disagreements":"Working together again";
  title(caption,640,530,55,butter,SERIF,1090);}
 }else if(T<28.12){
  desk(berry,1);
  if(T<25.42){
   double a=e(23.52,1.58);push(640,325,1,180*a);
   for(int i=0;i<2;i++){push(0,0,1,180*i);path(-272,0);Q(-271,-200,0,-200);Q(151,-198,208,-119);stroke(butter,14);path(171,-116);L(232,-90);L(221,-155);paint(butter);end();}end();
   title("Turn the question",640,280,60);title("around.",640,367,76,cream,SERIF);
  }else{
   title("What’s it like to",640,209,73);title("spend time with",640,308,75);
   push(640,448,1+.09*beat(26.91,.54),-4);title("you?",0,0,126,butter,SERIF);end();}
 }else{
  desk(ocean);title("Where does",640,251,78);title("AI fit in?",640,384,111,butter,SERIF);
  for(int i:{-1,1})glint(640+i*342,371,1.25+.28*sin(T*5),mint);
 }
}
void apology(double s){
 push(640,324,s,-2);
 label(0,0,910,291,34,cream,5,9);
 tag("AI draft",-301,-143,39,mint,2);
 txt("I’m sorry I kept you waiting.",0,-39,56,ink,BOLD,825);
 txt("I’ll be on time tomorrow.",0,58,54,ink,SERIF,810);
 end();
}
void tomorrow(){
 if(T<33.27){desk(indigo);apology(1+.034*e(30.65,2.6));return;}
 booth(541,false);student(241,541,1.31,true,1-e(35.03,.82),0,-4*beat(35.75,.65));cup(421,570,1,butter);
 double u=e(34.64,.89);
 student(1484-u*451,541,1.31,false,0,T>35.5,-7*beat(35.5,.8));
 cup(772,560,.98,white);
 label(640,118,462,110,20,ink);txt(T<35.26?"Meet at 4:00":"3:59",640,118,55,T<35.26?white:mint,HEAVY,403);
 if(T>35.26){enter(779,118,35.26);dot(0,0,32,mint);tick(0,0,1,ink);end();}
}
void gig(double x,double y,double s,double rot,int variant,bool credit=false){
 C c=variant==0?butter:variant==1?lav:mint;
 push(x,y,s,rot);label(0,0,304,351,6,c,5,7);rect(-137,-159,274,320,ink);
 for(int i=0;i<3;i++)line(-136,118-i*25,136,-32-i*25,i==0?coral:i==1?c:cream,15);
 dot(0,-3,88,ink,c,4);
 for(int i=0;i<5;i++)oval(0,-3,76-i*8,76-i*8,ink,0x594e77,2);
 dot(0,-3,31,c);dot(0,-3,9,ink);
 txt("LIVE MUSIC",0,-121,44,c,COND,247);
 txt(credit?"Art by Sam":"FRIDAY",0,127,38,white,HEAVY,237);end();
}
void reasons(){
 if(T<43.87){
  desk(pine);double h=e(40.07,1.2);
  title("As AI gets better,",640,208,74);if(T>=38.96){enter(640,324,38.96,-2);
  title("people skills could",0,-4,69,cream);title("matter even more.",0,92,78,butter,SERIF);end();}
  if(T>40.07&&T<42.02)line(402,494,402+471*h,484,mint,9);
  if(T>42.02){enter(640,502,42.02);tag("Three reasons",0,0,40,mint,-2);end();}
 }else if(T<54.7){
  desk(indigo);numberedHeading(1,"You’ll stand out",94);
  double u=e(48.73,.83);
  for(int j=2;j>=0;j--){
   double k=e(45.64+j*.56,.64);
   if(j>0&&k==0)continue;
   double x[]={640,256,1024};
   gig(mix(640,x[j],k)-u*(j==0?355:810),361+480*u*(j>0),1.04-.2*u,(j==1?-6:j==2?6:-2)-6*u,j);
  }
  if(T>49.1){enter(879,326,49.1);speech(0,0,635,{"What would you","change?"},54,white,-1);end();}
  if(T>51.63){enter(837,491,51.63);speech(0,0,681,{"I’ve got an idea."},51,mint,1);end();}
 }else if(T<62.97){
  desk(pine);numberedHeading(2,"Trust still matters",95);
  // A message arrives while there is still time to change plans.
  push(309,365,1,-5);dot(6,9,164,ink,ink,6);dot(0,0,164,cream,ink,6);
  for(int i=0;i<12;i++){push(0,0,1,i*30);line(0,-143,0,-126,ink,6);end();}
  double v=e(56.4,3.06);
  for(int j=0;j<2;j++){push(0,0,1,j?60.+150*v:95.+12.5*v);line(0,0,0,j?-108:-71,ink,11);end();}
  dot(0,0,12,coral,ink,3);end();
  speech(877,266,598,{"See you at four."},51,cream,1);
  if(T>59.30){enter(869,437,59.30);speech(0,0,647,{"My bus is late.","Can we meet at 4:15?"},48,mint,-1);end();}
  if(T>59.78){enter(297,525,59.78);tag("3:35",0,0,39,butter,-4);end();}
 }else{
  room(ocean);numberedHeading(3,"Connection matters",90);
  surface(553);student(213,553,1.28,true,.53-.46*e(68,1.48),T<67.6);
  student(1066,553,1.27,false,0,0,-8*beat(67.8,.8)-6*beat(68.68,.91));
  cup(422,575,.87,butter);cup(807,566,.88,white);
  if(T<67.48)speech(628,289,554,{"I know what","I need to do."},47,white,-1);
  else speech(649,290,542,{"I’m listening."},51,mint,1);
 }
}
void intro(){
 if(T<74.7){
  desk(grape);
  student(1010,549,1.51,false,0,0,-6*beat(72.6,1.11));surface(548);cup(706,571,.9,white);
  title("You can be quiet",437,207,65,cream,HEAVY,728);
  if(T>72.23){enter(418,337,72.23,-2);title("and still be great",0,-27,61,butter,SERIF,712);title("with people.",0,65,68,butter,SERIF);end();}
 }else{
  desk(berry);title("Four ways",640,220,90);title("to practice",640,335,101,butter,SERIF);
  if(T>=76.52){enter(640,488,76.52);tag("Pick one to try.",0,0,45,mint,-2);end();}
 }
}
void listening(){
 room(pine);numberedHeading(1,"Listen to understand",94);
 surface(550);student(1035,550,1.38,false,0,T>86.04,-6*beat(84.34,.72));cup(761,574,.93,white);
 if(T<86.04){
  double k=1-e(83.54,1.17);push(457,329,.17+.83*k,-3);alpha(k);
  label(0,0,569,136,65,cream);txt("I’d just tell them…",0,0,49,ink,SERIF,517);
  dot(311,45,22,cream,ink);dot(364,64,11,cream,ink);end();
  if(T>=84.11){push(376,344,.26+.74*e(84.11,.55));for(int i=-8;i<=8;i++){
    double h=9+abs(sin(4.73*i+T*4))*77*(1-abs(i)/10.);
    rr(i*29,0,16,h*2,8,mint);}end();}
 }else speech(440,334,713,{"What happened","after that?"},57,white,1);
}
void notice(){
 room(indigo);numberedHeading(2,"Notice what isn’t being said",92);
 double k=e(92.44,1.84)-e(100.23,1.41);
 surface(554);student(247,554,1.4,true,k,T<93.15);cup(452,584,.93,butter);
 if(T<97.55){
  double fall=1-e(92.24,1.85);
  for(int i=-10;i<=10;i++){
   double h=6+fall*abs(sin(i*.32+1.53))*(50+38*sin(2.3*i+T*6));
   rr(850+29*i,328,16,h*2,8,i<0?lav:mint);
  }
  if(T>94.46){enter(856,440,94.46);title("What changed?",0,0,57,butter,SERIF);end();}
 }else speech(849,334,697,{"You got quiet just now.","What’s on your mind?"},51,white,0);
}
void recognition(){
 desk(ocean);numberedHeading(3,"Show people they matter",90);
 double u=e(105.95,.87);
 gig(328+u*5,354,1.01+.07*u,-6+u*9,0,T>=109.87);
 if(T<106.39){speech(872,333,582,{"How did the","show go?"},55,white,-1);}
 else if(T<109.87)speech(874,338,619,{"Thanks for the poster.","It brought in a crowd!"},48,white,-1);
 else{
  push(874,330,1,-4);title("Art by Sam",0,0,68,butter,SERIF,526);end();
  path(729,411);Q(660,506,507,506);stroke(cream,7);
  path(533,484);L(507,506);L(538,524);stroke(cream,7);
 }
}
// A marker approaches a fork, pauses, and tests the alternative path.
void challenge(){
 desk(berry);numberedHeading(4,"Challenge ideas, not people",91);
 double k=e(117.75,.74);
 push(622-325*k,363,1-.43*k);
 double u=e(112.68,2.8),v=e(116.23,1.6);
 for(int j=0;j<2;j++){
  C c=j?cream:ink;double z=j?39:53;
  path(-450,0);L(-86,0);Q(-28,0,28,-56);Q(105,-140,160,-140);L(405,-140);stroke(c,z);
  if(v>0){path(-86,0);Q(-28,0,28,56);Q(105,140,160,140);L(405,140);stroke(j?mint:ink,z*v);}
 }
 for(int i=0;i<10;i++){line(-442+34*i,0,-428+34*i,0,ink,4);}
 for(int j:{-1,1}){if(j>0&&!v)continue;
  push(418,j*140,j<0?1:v);path(-31,-56);L(61,0);L(-31,56);paint(j<0?cream:mint,ink,6);end();}
 push(-402+319*u,0);dot(0,0,39,butter,ink,6);
 if(T<115.25){path(-9,-15);L(14,0);L(-9,15);stroke(ink,8);}
 else for(int i:{-1,1})line(i*10,-13,i*10,13,ink,8);end();
 end();
 if(T>118.38){
  enter(914,330,118.38);
  speech(0,0,657,{"I’m worried we’re","rushing this decision.","Could we talk through","one more option?"},48,white);end();}
}
void finalWords(){
 if(T<125.65){desk(indigo);apology(1);}
 else if(T<130.17){
  desk(grape);title("AI can write it.",640,212,77);if(T>=127.13){title("It can’t be the person",640,334,74,butter,SERIF);title("in the room.",640,435,74,butter,SERIF);}
 }else{
  desk(pine);title("Listen well, speak clearly,",640,222,71,cream,HEAVY,1130);
  if(T>=132.48){title("and be someone people",640,340,69,butter,SERIF);title("want to work with.",640,434,76,butter,SERIF);}
 }
}
}
void scene(){
 using namespace team;
 if(T<14.65)chatScene();
 else if(T<30.6)bridge();
 else if(T<37.77)tomorrow();
 else if(T<70.98)reasons();
 else if(T<79.02)intro();
 else if(T<89.22)listening();
 else if(T<101.77)notice();
 else if(T<112.17)recognition();
 else if(T<124.32)challenge();
 else finalWords();
}
