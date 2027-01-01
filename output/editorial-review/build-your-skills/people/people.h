#include "numbered_heading.h"
namespace team {
constexpr C tan=0xce784c,warm=0xf9b682,wood=0xe79a64,blonde=0xa24e36,wall=0x175779;
void letterArt(double x,double y,double s,double angle){
 push(x,y,s,angle);label(0,0,164,200,3,0xffe6ae,4,5);
 path(54,-100);L(82,-72);L(54,-72);paint(white,ink,3);
 txt("Dear Mom,",-16,-62,21,ink,SERIF,116);
 for(int i=0;i<5;i++){double yy=-30+17*i;path(-61,yy);for(int j=0;j<(i==4?4:10);j++)Q(-57+12*j,yy-9,-49+12*j,yy);stroke(blonde,3);}
 path(10,72);Q(45,38,25,71);Q(46,61,57,70);stroke(ink,3);end();
}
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
 if(!maya){path(-61,-86);Q(-94,-82,-75,-12);Q(-69,8,-39,9);L(69,7);L(63,-42);L(-24,-49);Q(-20,-73,-32,-82);paint(coat,ink,6);
 path(-22,-48);L(-39,-40);stroke(ink,4);
 rr(59,-17,26,52,7,maya?teal:grape,ink,5);
 path(72,-32);L(98,-34);Q(118,-33,132,-13);Q(143,2,128,0);L(72,-1);paint(skin,ink,5);
 line(107,-16,124,-2,ink,3);line(98,-12,107,-2,ink,3);}end();
}
void offer(double x,double y,double s,double pull){
 push(x,y,s);double u=1-pull;
 double xx=128+71*u,yy=-45-57*u,ang=(16+19*pull)*pi/180;
 double hx=xx-60*cos(ang)-50*sin(ang),hy=yy-60*sin(ang)+50*cos(ang);
 for(int i=0;i<2;i++){
  path(-47,-76);Q(-64,5,11,-11);Q(48,-17,hx,hy);stroke(i?mint:ink,i?41:51);
 }
 push(hx-9,hy+1,1,-13-19*u);rr(-3,0,18,46,5,teal,ink,4);end();
 push(xx,yy,1,16+19*pull);
 letterArt(0,-24,.79,0);
 path(-78,45);L(-64,8);Q(-56,-3,-49,7);L(-49,24);L(-29,10);Q(-14,4,-16,17);L(-35,47);L(-59,60);paint(tan,ink,4);
 end();end();
}
void group(double y,double quiet,double speaking=0,double reply=0,double s=1.36,double close=0){
 surface(y);
 student(211,y,s,true,quiet,speaking,-5*beat(33.4,.7)-6*beat(136.4,.7));
 student(1069,y,s,false,0,reply,3*sin(3*T)*reply-5*beat(79.9,.6));
 offer(211,y,s,quiet);
 push(760,y+6,.91);rr(0,0,321,13,6,ink);push(135,-4);CGContextScaleCTM(g,1,1-.96*close);path(0,0);L(-32,-155);Q(-35,-161,-41,-161);L(-285,-161);Q(-294,-161,-291,-151);L(-257,0);paint(0x9996ca,ink,6);dot(-150,-76,17,white);end();end();
 push(485,y+48,.64,4);label(0,0,281,64,4,white);line(-109,-12,84,-12,ink,5);line(-109,9,12,9,ink,5);end();pencil(777,y+42,.67,87);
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
void opening(){
 if(T<3.18){desk(pine);folder(327,376,1.18,"Final draft",0);title("History",909,277,90);title("project",909,388,94,butter,SERIF);return;}
 room();double pull=1-e(3.45,1.38)+e(12.75,1.5);
 if(T<17.23){
  group(545,pull,T>5.28&&T<9,T>10.85&&T<13.22,1.37,e(13.7,1.34));
  if(T<5.3){tag("Maya",202,95,32,mint,-3);}else if(T<10.73)speech(640,141,634,{"I think we need a different","source for example three…"},41,cream,-1,"Maya");
  else if(T<14.52)speech(640,145,581,{"We are done.","No more suggestions."},46,white,1,"Jordan");
 }else if(T<28.18){
  surface(558);double m=e(17.23,3.2);
  student(207,558,1.77+.08*m,true,.84+.16*m,0,2*m);offer(207,558,1.77+.08*m,1);
  if(T<22){title("Maya goes",898,268,71);title("quiet.",898,367,87,butter,SERIF);}
  else{title("What would you",917,245,59,cream,HEAVY,677);title("say or do next?",917,331,63,butter,SERIF,650);}
 }else{
  group(551,1-e(31.9,2.7),0,0,1.28,1-e(33.4,2.3));
  speech(640,130,744,{"Maya, we didn’t hear the rest","of your idea. Do you want to finish?"},40,white,0,"You");
 }
}
}

namespace team {
void book(double x,double y,double scale,double angle=0){
 push(x,y,scale,angle);label(0,8,188,215,8,peach);rr(0,5,179,201,6,cream,ink,4);
 rr(0,-9,188,208,8,coral,ink,5);line(-68,-111,-68,92,ink,4);rr(12,-59,131,43,4,cream);
 txt("HISTORY",12,-60,25,ink,HEAVY,113);
 path(-41,4);L(10,-19);L(61,4);paint(white,ink,4);
 for(int j=-1;j<=1;j++)rr(10+j*34,31,14,47,1,cream,ink,3);
 line(-45,58,65,58,cream,7);line(-51,70,71,70,cream,7);end();
}
void document(double x,double y,double sc,double swap){
 push(x,y,sc,-2);
 label(0,0,540,339,13,white);txt("Example three",0,-114,46,ink,HEAVY);
 line(-225,-72,225,-72,ink,3);
 if(swap<1){push(-830*swap,30,1,-8*swap);book(-149,10,.72,-6);txt("Textbook",75,-17,44,russet,HEAVY);txt("summary",75,40,44,russet,HEAVY);end();}
 if(swap>0){push(800*(1-swap),36,1,9*(1-swap));letterArt(-149,6,.8,4);txt("A soldier’s",78,-22,44,teal,HEAVY);txt("letter",78,36,44,teal,HEAVY);end();}
 end();
}
void example(){
 if(T<39.06){
  room(pine);surface(541);student(182,541,1.30,true,0,T<38.55);offer(182,541,1.30,0);
  speech(922,228,628,{"We used a summary.","We need a primary source."},44,cream,-1,"Maya");
 }else{
  desk(indigo);
  push(317,350,1,3);label(0,0,498,335,6,cream);rr(0,-166,138,43,4,lav,ink,4);
  txt("Assignment",0,-105,48,ink,HEAVY);
  txt("Use a primary source",0,-4,42,ink,BOOK,456);txt("for each example.",0,57,42,ink,BOOK);
  line(-77,26,-77+283*e(40,.5),26,teal,6);end();
  document(931,352,.99,0);
 }
}
void polished(double x,double y,double s,bool alt){
 push(x,y,s,alt?3:-3);label(0,0,428,273,12,white);
 rect(-198,-122,396,244,alt?teal:blue);
 for(int i=0;i<6;i++){push();alpha(.08);rect(-196+i*66,-122,33,244,white);end();}
 letterArt(119,0,.73,9);txt("Letters",-81,-51,45,cream,HEAVY,184);txt("from home",-81,0,39,butter,SERIF,198);txt("Made with AI",-81,76,26,white,BOLD,191);end();
}
void reasons(){
 if(T<58.86){
  desk(grape);title("Who would you want",640,121,62);
  title("on your next team?",640,208,67,butter,SERIF);
  for(int j=0;j<2;j++){double t=52.53+.43*j;polished(358+562*j,430+390*(1-ramp(t,.64)),1.05,j);}
 }else if(T<67.76){
  desk(indigo);numberedHeading(1,"You’ll stand out",98);
  double z=e(63.65,.75);
  for(int j=0;j<2;j++){
   double X=329+622*j;
   polished(X,346-110*z,1.22-.65*z,j);
   if(z>0){push(X,497+305*(1-z),.43);clip(-680,-402,1360,507);push(-640,-550);room(j?pine:berry);group(570,j?1-e(64.7,1.4):e(64.7,1.4),0,0,1.31,j?1-e(64.7,1.4):e(64.7,1.4));end();end();
    title(j?"“Go on, Maya.”":"“We’re done.”",X,577+275*(1-z),43,j?mint:cream,HEAVY);}
  }
 }else if(T<75.23){
  desk(pine);numberedHeading(2,"Trust still matters",104);
  double at=e(72.05,.8);
  push(306,376,1,-5);label(0,0,404,329,19,cream);rr(0,-121,402,90,14,coral,ink,5);
  for(int x:{-119,119})rr(x,-159,19,60,9,ink);
  txt("TODAY",0,-119,37,white,HEAVY);txt("4:00",0,31,114,ink,HEAVY);end();
  if(T<72.24)speech(885,364,583,{"I’ll send the letter","by four."},48,mint,-1);
  else{push(885,374+246*(1-at),1,4*(1-at));
   letterArt(0,-83+35*at,.89,-7);label(0,30,330,140,8,white);path(-160,-38);L(0,59);L(160,-38);stroke(ink,5);
   if(T>73.13){enter(153,63,73.13);dot(0,0,40,mint,ink);tick(0,0,1.4,ink);end();}
   title("Sent at 3:52",0,166,47,mint);end();}
 }else{
  room();numberedHeading(3,"Connection matters",86);
  group(565,1-e(78.4,1.8),T>79.7,0,1.25,1-e(78.6,1.5));
  if(T>77.41)speech(640,220,521,{"I’d like to hear","the rest, Maya."},44,cream,1);
 }
}
void practice(){
 if(T<87.07){
  desk(berry);title("Four ways",640,271,94);title("to practice",640,389,97,butter,SERIF);
  double k=e(84.56,1.5);if(k)line(379,466,379+523*k,455,mint,9);
 }else if(T<96.65){
  room(pine);numberedHeading(1,"Listen to understand",98);surface(557);
  student(1035,557,1.38,false,0,T>92.8&&T<95.38,-6*beat(91.7,.85));
  if(T<92.31){
   double k=1-e(90.92,1.17);push(455,344,.15+.85*k,-3);alpha(k);label(0,0,592,147,68,cream);
   txt("But we already…",0,0,51,ink,SERIF);dot(310,41,21,cream,ink);dot(358,53,10,cream,ink);end();
  }else speech(460,340,703,{"What did you notice","about example three?"},51,white,1);
 }else if(T<107.43){
  room(indigo);numberedHeading(2,"Notice what isn’t being said",97);
  double k=e(99.3,1.87)-e(105.6,1.5);
  surface(556);student(218,556,1.29,true,k,T<99.3);offer(218,556,1.29,k);
  if(T<104.1){
   if(T<101) speech(902,317,579,{"I was going to…"},52,cream,-1);
   else{title("She went quiet.",860,332,57,white,HEAVY,677);title("What changed?",860,417,54,butter,SERIF);}
  }else speech(901,346,618,{"You got quiet.","Is everything okay?"},51,white,0);
 }else if(T<115.34){
  desk(pine);numberedHeading(3,"Show people they matter",98);
  push(287,385,1+.05*e(107.53,4),-7);
  page(-61,13,1.7,white,-8);book(60,12,1.16,9);
  if(T>=109.1){enter(-60,22,109.1,-13,1.61);letterArt(0,0,1,0);end();}end();
  if(T<110.7){title("“I’ll look for",855,328,63,cream,HEAVY);title("the original.”",855,412,66,butter,SERIF);}
  else speech(846,361,684,{"Thanks for tracking down","the letter. Now we can","read it ourselves."},47,cream);
 }else{
  desk(berry);numberedHeading(4,"Challenge ideas, not people",96);
  double k=e(119.81,.8);
  document(640-334*k,378,1.15-.25*k,0);
  if(T>=119.81){
   push(0,0);alpha(k);
   speech(899+700*(1-k),364,633,{"This example doesn’t","match the instructions.","Could we try another?"},45,white);end();
  }
 }
}
void credit(){
 if(T<129.25){
  desk(ocean);document(640,326,1.28,e(126.92,.9));
 }else if(T<134.93){
  room();group(541,0,0,0,1.28);
  title("What could you say to give her credit?",640,124,55,cream,HEAVY,1165);
 }else{
  room(pine);group(554,0,0,T<138.22,1.26);
  speech(640,136,696,{"Maya, you caught what we missed.","Thanks for speaking up."},40,white,1,"Jordan");
 }
}
void closeFilm(){
 if(T<142.52){
  desk(grape);title("AI can write it.",640,212,77);if(T>=140.38){title("It can’t be the person",640,334,74,butter,SERIF);title("in the room.",640,435,74,butter,SERIF);}
 }else{
  desk(pine);title("Listen well, speak clearly,",640,222,71,cream,HEAVY,1130);
  if(T>=144.48){title("and be someone people",640,340,69,butter,SERIF);title("want to work with.",640,434,76,butter,SERIF);}
 }
}
}
void scene(){
 using namespace team;
 if(T<36.65)opening();
 else if(T<48.31)example();
 else if(T<52.53){room(pine);group(552,0,1,0,1.24);title("Hear her out.",640,104,68);if(T>50.13)title("Decide together.",640,189,58,butter,SERIF);}
 else if(T<82.24)reasons();
 else if(T<126.65)practice();
 else if(T<138.78)credit();
 else closeFilm();
}
