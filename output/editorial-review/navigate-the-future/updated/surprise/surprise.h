// Bring the opener's atlas back when the two forecasts miss the student's idea.
#include "atlas.h"
namespace land {
void chart(int phase){
 bg(chart35::sea,2,sky);
 push(0,56);chart35::shoreline();
 for(int k=0;k<42;k++){
  double x=330+jitter(k)*970,y=23+jitter(k+90)*611;
  path(x,y);Q(x+10,y-9,x+20,y);Q(x+30,y-9,x+40,y);stroke(0x285678,2.6);
 }
 chart35::rose(104,512,.51,0,false);
 const bool closing=phase==2;
 string s=phase==0?"Where will AI land?":phase==1?"What could both sides miss?":T<182.22?"What would AI do for you?":"What would you do with AI?";
 title(s,704,105,61,cream,BOOK,1010);
 double p=phase==0?e(8.81,3.5):closing?e(182.2,3.25):e(124.3,2.8);
 for(int j=0;j<3;j++){
  C c=j==0?mint:j==1?peach:butter;
  double a=j==2?p:phase==0?ramp(j?5.92:.32,j?2.29:3.85):1;
  auto xy=[j](double z){return pair<double,double>{289+492*z,370+(j==2?0:j?153:-143)*sin(z*pi*.5)+16*sin(z*8+j)*sin(pi*z)};};
  for(int k=0;k<28*a;k++){auto [x,y]=xy(k/28.);auto [u,v]=xy((k+.53)/28.);line(x,y,u,v,c,6);}
  auto [u,v]=xy(a);
  if(a>0)dot(u,v,10,c,ink,3);
  if(j!=2&&(phase||T>=(j?5.82:0))){
   push();alpha(phase?1:e(j?5.82:-.35,.42));
   lt(closing?(j?"Does the work":"Gives you help"):(j?"AI worriers":"AI optimists"),819,v+(j?153:-143)*(1-sin(a*pi*.5)),46,c,HEAVY,420);end();
  }
  if(j==2&&a>0){
   push(990,368,.78+.22*a);alpha(a);
   if(!closing)title("?",0,0,102,butter,BOOK);
   else {label(0,0,407,117,15,butter);thoughtLines({"You practice","spotting errors"},0,0,39,364,ink,HEAVY);}
   end();
  }
 }
 chart35::cutter(261+390*p,386+sin(p*2*pi)*11,.89);
 end();
}
void bounty(){
 if(T<37){
  street(e(17.36,3.32),0,0,false);
  if(T<24.35)tag("Hanoi, 1902",286,189,55,cream,-3);
  else if(T<30.61){
   label(640,247,954,245,16,cream);
   tailIcon(349,226,1.92);txt("1 tail",345,304,39,ink,HEAVY);
   arrow(526,241,203,0,ink,8);
   if(T<27.72){show(24.54);coin(921,216,1.52);txt("Cash reward",920,306,38,ink,HEAVY);end();}
   else {show(27.72);rat(894,225,1.56,1,true);line(815,260,970,169,warn,10);txt("1 dead rat",924,305,39,ink,HEAVY);end();}
  }else{
   label(640,242,839,238,13,cream);
   txt("Tails turned in",640,174,42,ink,BOOK);
   for(int j=0;j<35*e(30.68,3.05);j++){
    double x=287+j/5*105+(j%5)*18;
    if(j%5==4)line(x-79,308,x,234,warn,8);
    else line(x,237,x+6,301,ink,6);
   }
   if(T>34.68){show(34.68);tag("Thousands!",987,351,45,butter,-7);end();}
  }return;
 }
 if(T<42.81){
  photo("hanoi-street",640,360,1280,720);
  double x=-160+840*e(37,2.72)+985*e(42.02,1.54);
  oval(x,557,188,22,0x573929);rat(x,495,3.48,0,false);
  if(T>40.46){show(40.46);tag("No tail?",368,258,58,butter,-5);arrow(384,336,98,121,ink,11);arrow(384,336,98,121,butter,6);end();}return;
 }
 if(T<49.75){
  bg(0x382865,2,lav);
  if(T<45.64){
   title("What did the rat catchers",640,232,60,cream,BOOK,1130);
   title("figure out?",640,321,67,butter,SERIF);
   tailIcon(367,497,2.95,peach);arrow(551,496,168,0,cream,8);coin(903,497,2.33);
  }else{
   double d=e(47.12,.43);
   txt("A dead rat pays once.",511,367-d*107,57,cream,BOOK,787);coin(992,367-d*107,1.49);
   if(T>=47.36){show(47.36);txt("A live rat pays forever.",500,473,56,butter,SERIF,786);end();
    for(int i=0;i<3;i++){double t=47.68+i*.39;if(T>t)coin(938+76*i,474-17*beat(t),1.42*ramp(t));}}
  }return;
 }
 if(T<58.24){
  bg(0x104743,2);
  double p=e(50.16,.8),f=e(52.41,1.52);
  if(T<54.3){
   title(T<52.41?"Collect the reward":"Let the rat go",640,188,62,cream,HEAVY);
   tailIcon(356-89*p,407-59*p,2.4,peach);
   if(p>.5){arrow(268,427,0,64*e(50.92,.54),cream,6);coin(268,564,1.38*ramp(51.3));}
   rat(600+80*p+834*f,412,3.23,1,false);
  }else{
   title("Rat farms",640,173,70,cream,BOOK);
   for(int j=0;j<2;j++){
    int y=345+j*179;line(94,y+47,1185,y+47,cream,9);
    for(int i=0;i<5;i++){
     double t=54.32+.23*(i+5*j);
     if(T<t)continue;
     rat(140+231*i+30*ramp(t,.62),y,1.15*ramp(t),j+i,true);
     if(T>t+.25)coin(252+231*i,y-41,.81*ramp(t+.25));
    }
   }
  }return;
 }
 if(T<72.12){
  street(1,e(61.26,4),0,false);
  label(640,238,1130,246,15,cream);
  double p=e(60.75,.5);
  txt("The city wanted fewer rats.",640,238-51*p,55,ink,BOOK,1050);
  if(T>=60.99){show(60.99);txt("It gave people a reason to raise more.",640,288,53,warn,HEAVY,1052);end();}
  return;
 }
 bg(0x382865,1,lav);title("Sometimes the surprise",640,296,70,cream,HEAVY);title("works out well.",640,437,86,butter,SERIF);
}
void device(double x,double y,double scale,bool reply,bool early){
 push(x,y,scale,early?-4:reply?4:-4);
 label(0,0,295,490,49,lav,6,10);
 rr(0,-194,91,12,6,ink);rr(0,-62,248,190,13,0xc9e393,ink,6);
 for(int i=0;i<12;i++){
  int px=-84+84*(i%3),py=83+38*(i/3);
  rr(px,py,61,27,10,cream,ink,3);
  txt(i==9?"*":i==11?"#":to_string((i+1)%11),px,py,19,ink,MONO);
 }
 if(early){
  if(T<82.77){path(-79,-104);L(-79,-19);L(79,-19);L(79,-104);paint(cream,ink,6);path(-79,-104);L(0,-48);L(79,-104);stroke(ink,6);}
  else thoughtLines({"You have","a new","voicemail."},0,-59,35,225,ink,MONO);
 }else{
  if(T>=(reply?92.49:91.37))thoughtLines(reply?Lines{"Sure,","where?"}:Lines{"Meet","at 4?"},0,-60,39,219,ink,MONO);
  else for(int k=-1;k<=1;k++)dot(k*40,-61+sin(T*6+k)*6,8,ink);
 }
 end();
}
void texting(){
 bg(0x382865,2,lav);
 if(T<85.38){
  device(321+6*sin(T*28)*beat(82.71,.55),385,1.03,false,true);
  title("Early texting",851,249,72,cream,BOOK,654);
  if(T>=77.45){
   show(77.45);txt("One-way alerts",854,465,52,mint,HEAVY,631);
   arrow(1096,365,-485*e(77.45,.83),0,mint,7);end();
   double p=fmod(max(0.,T-78.41),2.35)/2.35;
   if(T>=78.41){push(1071-490*p,365,.92);label(0,0,91,64,5,butter);path(-44,-31);L(0,5);L(44,-31);stroke(ink,4);end();}
  }
 }else{
  device(269,390,.96,false,false);
  device(1011+450*(1-ramp(85.37,.71)),390,.96,true,false);
  bool both=T>=88.71;
  if(!both)thoughtLines({"One-way","alerts"},640,280,44,347,mint,HEAVY);
  else thoughtLines({"Everyday","conversation"},640,280,44,362,butter,HEAVY);
  arrow(491,399,289,0,mint,8);
  if(both)arrow(786,475,-289*e(88.71,.76),0,butter,8);
 }
}
void car(double x,double y,int i){
 push(x,y,.92);C c=vector<C>{butter,mint,peach,white,lav,coral,sky}[i%7];
 rr(0,0,94,45,13,c,ink,3);rr(0,0,61,38,7,navy);rr(-3,0,35,32,4,c);
 for(int s:{-1,1}){line(41,s*9,41,s*15,cream,4);line(-42,s*9,-42,s*15,coral,4);}
 end();
}
void freeway(){
 bg(0x125653,2,mint);
 if(T<112.72){
  double wide=e(97.57,2.28),crowd=e(105.22,6.82),travel=129*(T-96)+289*max(0.,T-100.)-381*max(0.,T-105.)+34*sin(T*.74);
  title("Katy Freeway",640,163,62,cream,HEAVY);
  int y=375;double r=80+72*wide;
  push();clip(0,y-r,1280,2*r);rect(0,y-r,1280,2*r,0x2f3043);
  for(int j=-1;j<=1;j++)for(int i=-1;i<=14;i++)line(92*i,y+72*j,92*i+46,y+72*j,cream,3);
  for(int j=0;j<4;j++)for(int i=0;i<14;i++){
   double u=(i%4==0?1:e(105.2+(i%4-1)*2.08+j*.27,.61));
   if(j==0||j==3)u*=e(99.83,1.1);
   if(!u)continue;
   double x=fmod(i*105+j*271+travel,1470.)-80;
   push(x,y+72*(j-1.5),u);car(0,0,j*19+i);end();
  }
  end();for(int j:{-1,1})line(0,y+j*r,1280,y+j*r,butter,6);
  if(T>=99.32)mid(T<102.37?"$2.8 billion":T<105.12?"Trips got faster.":"More people took the highway.",606,49,butter,BOOK);
  return;
 }
 title("One commute after widening",640,165,58,cream,HEAVY,1154);
 mid("2011 to 2014",249,43,butter,BOOK);
 for(int j=0;j<2;j++){
  double y=385+j*145,t=j?120.42:117.43,p=e(t,1.13);
  double x=700+(j?193:105)*p;
  txt(j?"Afternoon":"Morning",173,y,42,cream,HEAVY,261);
  rr(639,y,631,75,9,ink);
  for(int i=0;i<13;i++)line(340+i*48,y,359+i*48,y,cream,3);
  rr((343+x)/2,y,x-343,58,8,0x5e528d);
  if(p>0)rr((700+x)/2,y,x-700,58,5,j?peach:mint);
  car(x,y,j);
  if(T>t){show(t);txt(j?"55%":"30%",1100,y-23,55,j?peach:mint,HEAVY);txt("longer",1100,y+30,37,cream,BOLD);end();}
 }
 line(700,322,700,595,white,3);
}
void laptop(double x,double y,double z,C c){
 push(x,y,z);
 label(0,0,323,211,17,c,6,5);rr(0,0,289,178,6,ink);
 path(-160,108);L(-189,146);L(190,146);L(159,108);paint(cream,ink,6);
 rr(0,127,95,12,6,grey);
 txt("AI tutor",0,0,54,c,HEAVY,272);end();
}
void predictions(){
 bg(0x34276a,2,lav);
 if(T<135.09){
  double p=e(131.58,1.25);
  title("An AI tutor for every student",640,179,61,cream,BOOK,1153);
  for(int j=-1;j<=1;j++){
   if(j&&p<=0)continue;
   laptop(640+j*401,414,(j?p:1)*(1.38-.47*p),j==0?butter:j>0?peach:mint);
  }return;
 }
 if(T<145){
  double p=e(139.68,.56);
  for(int j=0;j<2;j++){
   if(j&&T<140.18)continue;
   push(j?943:640-310*p,384,j?.99:1.11-.12*p,j?2:-2);
   if(j)alpha(ramp(140.18));
   C c=j?peach:mint;label(0,6,545,319,32,c,5,9);
   path(-173,164);L(-193,212);L(-105,164);paint(c,ink,5);line(-170,165,-108,165,c,8);
   txt(j?"AI worrier":"AI optimist",0,-194,48,c,HEAVY);
   thoughtLines(j?Lines{"“Terrible, now everyone","just gets their homework","done for them.”"}:Lines{"“Great, now everyone","gets help when","they’re stuck.”"},0,7,42,490,ink,BOOK);
   end();
  }return;
 }
 title("Then a student tries",640,281,74,cream,HEAVY);
 title("something different.",640,425,83,butter,SERIF);
}
void jacket(double x,double y,double s){
 push(x,y,s,-6);
 path(-62,-180);L(-159,-126);L(-222,109);L(-158,133);L(-111,11);L(-118,170);L(118,170);L(111,11);L(158,133);L(222,109);L(159,-126);L(62,-180);paint(0x4375dd,ink,8);
 for(int j:{-1,1}){
  push(j*190,127,1,j*-19);rr(0,0,68,30,5,mint,ink,6);end();
  line(52*j,103,86*j,47,ink,16);line(52*j,103,86*j,47,cream,6);
  line(j*151,-89,j*117,-5,ink,5);
 }
 rr(0,165,229,29,3,mint,ink,6);
 line(0,-154,0,176,ink,11);line(0,-147,0,170,cream,4);
 path(-65,-182);Q(0,-229,65,-182);Q(54,-124,0,-108);Q(-59,-122,-65,-182);paint(mint,ink,7);
 path(-48,-179);Q(0,-193,48,-179);Q(25,-138,0,-138);Q(-33,-148,-48,-179);paint(ink);
 txt("A",60,-66,56,cream,ITAL);
 push(160,-134,1,17);line(-123,-13,-60,0,ink,6);label(0,0,158,88,9,cream);dot(-60,0,6,ink);txt("$80",11,0,52,ink,HEAVY);end();
 end();
}
void math(){
 bg(0x0a554e,2,sky);
 if(T<154.91){
  push(226,378,1,-5);
  label(0,0,320,225,12,lav);
  for(int k=-1;k<=1;k++)line(-134,59*k,134,59*k,0x9785e4,2);
  txt("Student",0,-14,59,ink,HEAVY);underMark(-111,35,222,147.95,ink);
  end();
  label(829,379,734,364,30,cream,6,9);
  path(465,335);L(395,366);L(465,412);paint(cream,ink,5);line(464,337,464,409,cream,9);
  thoughtLines({"Solve this math problem,","but intentionally make","one mistake. And don’t","tell me where it is."},830,380,46,657,ink,BOOK);
  return;
 }
 jacket(307,389,.99);
 if(T>=159.51){show(159.51);tag("25% off",322,505,51,butter,-6);end();}
 if(T<157.10){
  laptop(876,369,1.05,mint);
  for(int i=0;i<3;i++)dot(833+43*i,579+8*sin(T*7+i),10,cream);
  return;
 }
 bool answer=T>=166.52;
 title(answer?"Student":"AI tutor",884,187,54,answer?butter:mint,HEAVY,624);
 if(!answer){
  txt("$80",877,316,80,cream,BOOK);
  if(T>159.51){show(159.51);txt("25% off",884,417,57,butter,BOOK);line(703,484,1065,484,cream,5);end();}
  if(T>161.88){show(161.88);txt("$55",882,560,88,cream,HEAVY);end();}
 }else{
  txt("$80 − $25 = $55",888,298,56,cream,BOOK,620);
  sweep(829,324,942,272,168.13,coral,9,.3);
  if(T>=168.72){show(168.72);txt("25% of $80",886,422,51,butter,BOOK);end();}
  if(T>=170.43){
   rr(886,421,615,93,5,0x0a554e);txt("25% of $80 = $20",886,422,55,butter,BOOK,615);
  }
  if(T>171.59){show(171.59);label(887,560,605,109,14,mint);txt("$80 − $20 = $60",887,560,58,ink,HEAVY,566);end();}
 }
}
void reversal(){
 bg(0x35266c,1,lav);
 title("Who’s teaching whom?",640,194,71,cream,BOOK,1135);
 push(294,427,1,-4);label(0,0,340,208,12,cream);
 for(int k=-1;k<2;k++)line(-140,54*k,140,54*k,0xc9cff8,2);
 txt("Student",0,-18,62,ink,HEAVY);underMark(-113,37,226,174.12,teal);end();
 laptop(975,414,.97,mint);
 if(T<174.87)arrow(751,423,-229,0,cream,11);
 else arrow(516,423,240*ramp(174.86,.58),0,butter,11);
}
}
void scene(){
 if(T<13.94)land::chart(0);
 else if(T<74.66)land::bounty();
 else if(T<93.74)land::texting();
 else if(T<123.26)land::freeway();
 else if(T<129.32)land::chart(1);
 else if(T<147.72)land::predictions();
 else if(T<174.04)land::math();
 else if(T<177.09)land::reversal();
 else if(T<190.17)land::chart(2);
 else closeLesson({"Some of the biggest results","are the ones nobody predicted."},{"That’s the best reason to stay curious."},193.79);
}
