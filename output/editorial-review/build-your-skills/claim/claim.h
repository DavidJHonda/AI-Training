// Critical Thinking. The story the student is about to send stays recognizable throughout.
namespace cacao {
const C purple=0x31235e,seaGreen=0x075948,red=0xad303f,cocoa=0x51251d;
void sparkle(double x,double y,double r,C c=butter){
 push(x,y,r);path(0,-33);Q(3,-4,25,0);Q(3,4,0,33);Q(-3,4,-25,0);Q(-3,-4,0,-33);paint(c);end();
}
void candy(double x,double y,double size,double tilt){
 push(x,y,size,tilt);label(0,0,201,326,9,cocoa,7,9);
 for(int i=0;i<4;i++)for(int j=-1;j<=1;j++){
  push(j*63,-127+64*i);rr(0,0,59,60,5,0x723421,ink,3);
  path(-27,-26);L(27,-26);L(18,-17);L(-17,-17);L(-17,16);L(-27,27);paint(0xbc7150);
  path(27,26);L(27,-26);L(18,-17);L(18,18);L(-17,18);L(-27,27);paint(cocoa);end();
 }
 path(-108,6);L(-88,-10);L(-59,7);L(-32,-9);L(10,9);L(38,-12);L(68,0);L(108,-21);L(108,162);L(-108,162);paint(0xf0d09a,ink,5);
 rr(0,98,224,150,4,berry,ink,6);line(-105,40,105,40,butter,5);line(-105,154,105,154,butter,5);
 txt("DARK",0,93,46,cream,HEAVY,185);end();
}
void cover(int i,double x,double y,double s,double rot){
 push(x,y,s,rot);
 label(0,0,365,409,8,white,5,7);
 C c= i==0?teal:i==1?berry:plum;
 line(-155,-167,155,-167,c,10);line(-155,-149,155,-149,c,3);
 thoughtLines(i==0?Lines{"Slim by","Chocolate"}:i==1?Lines{"Has the World","Gone Coco?"}:Lines{"Why You Must","Eat Chocolate Daily"},0,-75,39,329,ink,BOOK);
 if(i==2){
  rr(0,65,296,109,4,lav);candy(0,65,.29,23);txt("Shape",0,153,35,c,SERIF);
 }else{
  rr(-75,83,153,158,2,i==0?mint:rose);candy(-75,80,.4,i?12:-12);
  for(int j=0;j<7;j++)rr(j==6?54:87,13+23*j,j==6?69:128,9,4,0x999297);
 }
 end();
}
void headlines(double p){
 for(int j=0;j<3;j++){
 double st[]={11.48,15.22,19.7};
 if(T<st[j]&&T<64)continue;
 double x0=j==0?640-239*e(15.15,.51)-146*e(19.61,.5):j==1?879-239*e(19.61,.5):1025;
 double x=mix(x0,258+382*j,p);
 if(T>64)x=258+382*j;
 double size=1.17-.27*e(19.61,.54);
 push();if(T<64)alpha(.14+.86*ramp(st[j],.24));
 cover(j,x,mix(387,221,p)+28*(1-e(st[j],.32)),mix(size,.62,p),mix((j-1)*4.,0.,p));end();
 }
}
void source(){
 bg(purple,2,lav);
 double p=e(24.12,.72);
 headlines(p);
 if(T<24.62)return;
 for(int j=0;j<3;j++){
  double u=e(24.62+.24*j,.64),x=258+j*382;
  line(x,362,mix(x,640,u),mix(362,436,u),butter,7);
  dot(x,362,7,butter);
 }
 if(T>25.43){
 show(25.43);label(640,488,857,105,14,mint,5,6);
 txt(T<27.16?"One study":"Institute of Diet and Health",640,488,50,ink,HEAVY,796);end();}
 if(T>=30.40){
 show(30.4);mid("Could dark chocolate help you lose weight faster?",614,44,cream,BOOK,1172);end();}
}
void mobile(double x,double y,double a,double s){
 push(x,y,s,a);
 label(0,0,356,551,44,ink,6,9);rr(0,0,332,526,32,ice);
 rr(0,-241,105,16,8,ink);rr(0,241,117,8,4,ink);
}
void feed(bool later){
 bg(later?purple:red,2,peach);
 double a=later?101.67:0;
 double u=e(a+.5,.58);
 mobile(932,388,-6+5*u+sin(T*2),1);
 rr(0,-152,288,108,12,white,ink,4);
 thoughtLines(later?Lines{"It worked for me.","Try it today!"}:Lines{"Eat your favorite","food every day!"},0,-152,29,267,ink,HEAVY);
 rr(0,23,287,208,7,butter);
 if(later||T>=7.4)candy(0,22,.49,12);
 else txt("?",0,27,164,ink,HEAVY);
 for(int j=0;j<3;j++){
 double t=T-a-.65*j;if(t<=.24)continue;
 push(-83+j*83,177,1+.13*sin(t*5));dot(0,0,26,j==1?lav:mint,ink,3);
 if(j==0){path(0,13);B(-31,-6,-11,-24,0,-10);B(11,-24,31,-6,0,13);paint(berry);}
 if(j==1){rr(0,-1,29,20,5,cream,ink,3);line(-5,7,-10,13,ink,4);}
 if(j==2)arrow(-9,10,19,-20,ink,4);end();}
 end();
 for(int j=0;j<4;j++)sparkle(708+(j%2)*459,206+(j/2)*324+17*sin(T+j),.75+.15*sin(j+T*4));
 if(!later){
  title("Your favorite",353,287,71,cream,HEAVY,607);
  title("food.",353,393,108,butter,SERIF);
  if(T>4.14){show(4.14);title("Every single day?",353,525,57,white,HEAVY,581);end();}
 }else{
  thoughtLines({"Would you trust it","in your feed?"},361,370,60,609,cream,HEAVY);
 }
}
void globeNews(){
 bg(0x283462,2,sky);push(359,388);
 dot(7,9,224,ink);dot(0,0,224,sky,ink,8);
 for(double z:{.36,.74}){CGContextAddEllipseInRect(g,CGRectMake(-222*z,-219,444*z,438));stroke(navy,4);}
 for(int j=-2;j<=2;j++){double u=217*sqrt(1-j*j*.14);line(-u,78*j,u,78*j,navy,4);}
 for(int j=0;j<7;j++){
  double st=7.56+.41*j;if(T<st)continue;
  double x=265*(jitter(45+j)-.5),y=260*(jitter(j+4)-.5);
  dot(x,y,13+18*beat(st),butter,ink,4);
  if(j){double px=265*(jitter(44+j)-.5),py=260*(jitter(j+3)-.5);
  line(px,py,mix(px,x,e(st,.32)),mix(py,y,e(st,.32)),butter,5);}
 }
 end();title("2015",918,322,135,butter,HEAVY);
 if(T>8.34){show(8.34);thoughtLines({"A story","goes global."},920,483,52,504,white,HEAVY);end();}
}
void sendIcon(double x,double y,double scale,bool active=true){
 push(x,y,scale,-7);C color=active?ink:0x929cae;dot(0,0,43,active?mint:0xd8dce3,color,4);
 path(-21,-16);L(26,-3);L(-16,21);L(-9,3);paint(color);line(-16,4,4,0,active?mint:0xd8dce3,3);end();
}
// Keep the original line origins and baselines fixed while the caret backs up.
void draftLine(string full,int count,double x,double y,bool caret){
 auto [l,b]=typeset(full,BOLD);
 double z=min(.38,728./b.size.width);
 double left=x-z*b.origin.x,base=y+z*(b.origin.y+b.size.height*.5);
 double advance=0;
 if(count>0){
  auto part=typeset(full.substr(0,count),BOLD).l;
  push(left,base,z);CGContextScaleCTM(g,1,-1);fill(ink);CGContextSetTextMatrix(g,CGAffineTransformIdentity);
  CGContextSetTextPosition(g,0,0);CTLineDraw(part,g);end();
  advance=z*CTLineGetTypographicBounds(part,nullptr,nullptr,nullptr);
 }
 if(caret)line(left+advance+4,y-22,left+advance+4,y+22,teal,5);
}
void draft(bool last){
 string top="Chocolate helps you lose weight!",bottom="It must be true.";
 int n=top.size()+bottom.size();
 int remaining=last?0:max(0,n-int(max(0.,T-46.69)*18.0));
 bool blink=remaining>0||fmod(T-(last?187.23:49.34),.88)<.55;
 double left=-413;
 if(remaining){
  draftLine(top,min((int)top.size(),remaining),left,13,remaining<=top.size()&&T>46.52);
  draftLine(bottom,max(0,remaining-(int)top.size()),left,62,remaining>top.size());
 }else if(blink)line(left,15,left,59,teal,5);
 sendIcon(387,36,1,remaining>0);
}
void chat(bool last){
 bg(seaGreen,2,sky);
 double flip=last?e(189.12,.36):0;
 if(!last&&T>=50.97){
  candy(297,383,1.18,-11+4*e(51.0,1.0));
  title("Does the evidence",839,316,60,cream,HEAVY,730);
  title("back it up?",839,439,93,butter,SERIF,726);
  return;
 }
 double stretch=last?e(192.38,.55):0;
 double x=640,y=390;
 if(last&&T<189.2)title("So, what do you send instead?",640,151,58,cream,HEAVY,1130);
 if(!last){
  string q=T<46.95?"Take it at face value?":"Or question the claim?";
  title(q,640,155,58,cream,HEAVY);
 }
 push(x,y);
 label(0,0,1030,315+144*stretch,47,ink,6,7);rr(0,0,1004,290+144*stretch,35,white);
 push(0,-72*stretch);
 txt("Group chat",-350,-100,33,teal,HEAVY,325);
 for(int j=0;j<3;j++)dot(364+36*j,-98,17,accents[j],ink,3);
 line(-467,-63,467,-63,ink,3);
 if(!last||T<189.48){
 push();alpha(1-flip);
 rr(-65,37,782,142,24,pale);
 if(T<42.48){
  thoughtLines({"I love chocolate. It’s all","over the news!"},-65,37,38,735,ink,BOLD);
  sendIcon(387,36,1);
 }else draft(last);
 end();}
 if(last&&T>=189.48){
 show(189.48);
 rr(-5,38,914,149,22,mint);
 thoughtLines({"Wait. All three articles are","reporting the same study."},-5,37,43,872,ink,BOLD);
 end();}
 end();end();
 if(!last){
  double a=e(43.37,2.71),b=e(46.42,.51);
  if(b<1){push();alpha(1-b);cursor(1136-97*a+96*b,612-173*a+135*b,1.18);end();}
 }else if(T>=192.97){
 show(192.97);rr(635,495,914,112,22,mint);
 mid("And the study only involved 15 people.",495,41,ink,BOLD,869);end();}
}
void reaction(){
 bg(purple,2,lav);candy(311,383,1.2,-10+sin(T*2)*3);
 title("Your first",842,287,80,cream);title("reaction?",842,399,99,butter,SERIF);
 for(int j=0;j<3;j++){double t=36.32+.81*j;dot(775+69*j,539,17+5*beat(t),T>t?mint:ink,ink,4);}
}
void website(){
 bg(0x213664,2,sky);
 if(T<69.28){
  cover(0,310,387,1.15,-8);
  title("The story",845,286,78,cream);
  title("behind it?",845,386,87,butter,SERIF);
  if(T>67.52){enter(851,544,67.52,-4);label(0,0,516,92,9,coral);txt("A STING",0,0,57,white,HEAVY);end();}
  return;
 }
 if(T<76.16){
  cover(0,941,373,.92,8);cover(1,848,414,.90,-5);
  push(752+112*e(69.37,2.4),305,1,-8);
  glass(0,0,1.22);txt("?",0,0,74,ink,HEAVY);end();
  title("John Bohannon",345,290,64,cream,HEAVY,608);
  if(T>=71.5){show(71.5);thoughtLines({"Could a flawed study","make the news?"},343,432,46,583,mint,BOOK);end();}
  return;
 }
 label(640,383,1005,436,17,white,5,8);
 for(int j=0;j<3;j++)dot(180+j*31,204,10,accents[j+1],ink,3);
 rr(669,204,769,34,16,fog,ink,2);line(140,239,1140,239,ink,4);
 dot(640,305,45,teal);line(618,306,662,306,cream,9);line(640,282,640,328,cream,9);
 mid("Institute of Diet and Health",407,55,ink,BOOK,929);
 line(218,463,1062,463,teal,4);
 mid("Research           Publications           About us",523,29,teal,BOLD);
 if(T>79.96){enter(698,457,79.96,-9,1+.28*(1-ramp(79.96,.29)));
  rr(0,0,737,102,7,white,red,10);txt("INVENTED FOR THE STING",0,0,47,red,HEAVY,695);end();}
}
void study(){
 bg(purple,2,lav);
 double k=e(84.43,2.34);
 double x=415,y=242;
 double hi=e(92.16,1.8);
 txt("18 measurements per person",771,148,49,cream,HEAVY,840);
 txt("15",215,347,135,butter,HEAVY);
 txt("people",215,463,55,cream,HEAVY);
 for(int j=0;j<18;j++){
  double pos=x+42*j;
  for(int i=0;i<15;i++){
   double v=q((k*25-j-i*.34)*.94);
   if(v>0)rr(pos,y+20*i,33*v,14*v,3,(hi>0&&j==12)?butter:mint);
  }
 }
 if(T<92.25){
  for(int j=0;j<3;j++){double x0=x+42*(2+6*j);if(T<86.37+j*.72)continue;
   show(86.37+j*.72);line(x0,542,x0,584,cream,4);dot(x0,542,6,butter);
   txt(Lines{"Weight","Cholesterol","Sleep"}[j],x0,617,34,cream,BOLD,226);end();}
 }else{
  double xx=415+42*12;
  if(hi>0){push();alpha(hi);pen(butter,4);CGContextStrokeRectWithWidth(g,CGRectMake(xx-22,y-18,44,318),5);end();}
  if(T>=92.5){show(92.5);
  mid(T<96.03?"One result stands out.":"It could have happened by chance.",622,49,butter,HEAVY,1146);end();}
 }
}
void definition(){
 bg(purple,2,lav);title("Critical thinking",640,300,81,butter,HEAVY,1150);
 mid("Looking deeper for the truth.",458,65,cream,BOOK,1146);
}
void why(){
 bg(red,2,cream);
 candy(310,371,1.16,-10);sparkle(473,229,1.1);sparkle(187,487,.8);
 thoughtLines({"Why do I want","to believe it?"},852,306,62,664,cream,HEAVY);
 if(T>=112.67){show(112.67);thoughtLines({"It fits what I already","want to believe."},855,509,45,626,butter,SERIF);end();}
}
void checkSource(){
 bg(seaGreen,2,mint);
 double a=e(117.87,.77);
 for(int i=0;i<3;i++){
  double x=640+(i-1)*(369-310*a)-375*a;
  cover(i,x,374+27*a,.90-.30*a,(i-1)*(3+10*a));
 }
 if(T<119.10){if(T<118.55)mid("Think back to those chocolate headlines.",635,43,cream,BOOK);return;}
 double b=e(121.37,.46);
 double y=374-110*b;
 txt("Who’s making the claim?",863,y-30,45,cream,HEAVY,672);
 txt("The Institute of Diet and Health",863,y+46,39,butter,BOOK,660);
 if(T>=121.79){
  show(121.79);
  txt("How do they know?",863,464,45,cream,HEAVY,670);
  txt("One study of 15 people",863,539,40,butter,BOOK,660);end();}
}
void hold(){
 bg(purple,2,lav);
 double a=e(129.33,.75);
 title("Is the evidence strong enough?",640,344-97*a,60,cream,HEAVY,1159);
 if(T<130.15){for(int j=0;j<3;j++)dot(571+69*j,480-12*beat(125.2+j*.75),14,T>125.2+j*.75?mint:ink);return;}
 show(130.15);title("I don’t know yet.",640,441,96,mint,SERIF,1107);end();
}
void knowledge(){
 bg(0x203865,2,sky);
 if(T<137.1){
  cover(0,340,387,1.05,-8);
  title("What I know",876,290,60,cream);
  if(T>134.63){show(134.63);title("What I want",877,419,63,butter,SERIF);title("to believe",877,508,63,butter,SERIF);end();}
  return;}
}
// The clock is local to the recorded passage. Keep the question visible as the reply arrives.
void trustAnswer(){
 double s=T-137.1;
 if(s<12.55){
  bg(0x203865,2,sky);
  double turn=e(142.31,.67);
  mobile(316,391,-5+turn*5,1);
  txt("AI",0,-186,36,teal,HEAVY,288);
  rr(6,-83,290,128,17,lav,ink,4);
  thoughtLines({"What do these","articles say?"},6,-83,31,266,ink,BOLD);
  if(s<1.81){
   rr(-78,72,135,74,26,white,ink,4);
   for(int j=0;j<3;j++)dot(-110+32*j,72-8*sin(8*s-1.35*j),8,teal);
  }else{
   show(138.9);rr(-5,96,294,178,19,white,ink,4);
   thoughtLines({"Chocolate","helps people","lose weight."},-5,95,32,272,ink,BOLD);end();
  }
  end();
  if(s<5.29){
   // Stopwatch sweeps to a stop the moment the answer arrives.
   push(861,281,1,-9+9*e(137.1,1.82));
   rr(0,-131,54,41,8,butter,ink,6);rr(0,-154,76,22,5,butter,ink,5);
   push(96,-105,1,42);rr(0,0,41,28,5,mint,ink,5);end();
   dot(5,7,125,ink);dot(0,0,125,butter,ink,7);dot(0,0,104,cream,ink,6);
   for(int i=0;i<12;i++){push(0,0,1,i*30);line(0,-89,0,-77,ink,5);end();}
   push(0,0,1,437*e(137.12,1.78));line(0,16,0,-74,berry,11);end();
   dot(0,0,12,berry,ink,4);end();
   title("An answer",861,494,69,cream,HEAVY,670);
   if(s>1.82){show(138.92);title("in seconds.",861,592,82,butter,SERIF,665);end();}
  }else{
   // The watch becomes a lens. A question mark settles into focus.
   double b=e(142.39,.66);
   push(861-38*b,280-12*b,.92,-16*(1-b));
   line(75,75,164,164,ink,46);line(75,75,164,164,butter,28);
   dot(0,0,125,ink);dot(-4,-4,118,butter,ink,6);dot(-4,-4,96,mint,ink,7);
   path(-76,-28);Q(-68,-59,-35,-71);stroke(white,9);
   txt("?",-3,-4,126,ink,HEAVY);end();
   if(s<9.12){
    title("Can I trust it?",850,529,82,cream,HEAVY,699);
   }else{
    title("Critical thinking",850,516,63,mint,HEAVY,694);
    title("What’s the evidence?",850,608,58,cream,BOOK,688);
   }
  }
  return;
 }
 bg(purple,2,lav);
 if(s<18.62){
  title("Suppose AI says…",640,170,72,mint,HEAVY,1140);
  label(640,415,1070,316,31,white,6,8);
  mid("Three studies found that",361,63,ink,BOOK,1000);
  mid("chocolate helps people lose weight.",465,58,ink,BOOK,970);
  double x=640-.5*tw("Three studies found that",63,BOOK);
  double a=ramp(137.1+17.6,.58);
  if(a>0)line(x,407,x+tw("Three studies",63,BOOK)*a,403,berry,10);
  return;
 }
 double k=e(137.1+19.53,.82);
 for(int i=0;i<3;i++){
  double x=263+377*i;
  cover(i,x,mix(377,222,k),mix(.88,.60,k),(i-1)*4*(1-k));
  if(s>20.14){
   double f=e(137.1+20.14+.06*i,.35);
   line(x,362,mix(x,640,f),mix(362,444,f),butter,7);
   dot(x,362,7,butter);
  }
 }
 if(s<20.29){push();alpha(1-e(137.1+19.86,.41));title("Three articles",640,636,61,cream,HEAVY,1040);end();}
 if(s>=20.52){
  show(137.1+20.52);label(640,530,718,136,13,mint,6,7);
  mid("One study",530,76,ink,HEAVY,690);end();
 }
}
void guideChecks(){
 bg(seaGreen,2,mint);
 if(T<171.14){
  title("Before you hit send,",640,303,78,cream,HEAVY,1120);
  title("try these three checks.",640,449,84,butter,SERIF,1120);return;
 }
 int k=T<176.36?0:T<181.38?1:2;
 string headings[]={"The question","The evidence","The alternatives"};
 string h=headings[k];double x=640-(tw(h,59,HEAVY)+102)/2;
 dot(x+37,159,39,butter,ink,5);txt(to_string(k+1),x+37,159,51,ink,HEAVY);
 txt(h,x+106,159,59,cream,HEAVY,870,0);
 Lines q=k==0?Lines{"What am I trying to","understand or decide?"}:k==1?Lines{"What am I basing this on?","What am I assuming?"}:Lines{"What else could explain this?","What else could I try?"};
 label(640,343,1124,210,21,white,5,8);thoughtLines(q,640,342,53,1085,ink,BOOK);
 double s=k==0?173.2:k==1?177.54:183.08;
 if(T>=s){
 show(s);thoughtLines(k==0?Lines{"Should I share this","with my friends?"}:k==1?Lines{"I assumed three stories meant","three separate studies."}:Lines{"Could it be chance?","I could look for another study."},640,564,46,1124,mint,HEAVY);end();}
}
void run(){
 if(T<7.46)return feed(false);
 if(T<11.48)return globeNews();
 if(T<35.01)return source();
 if(T<39.37)return reaction();
 if(T<55.51)return chat(false);
 if(T<84.38)return website();
 if(T<99.45)return study();
 if(T<102.2)return definition();
 if(T<108.99)return feed(true);
 if(T<116.7)return why();
 if(T<124.29)return checkSource();
 if(T<132.81)return hold();
 if(T<137.1)return knowledge();
 if(T<159.26)return trustAnswer();
 if(T<187.25)return guideChecks();
 if(T<196.25)return chat(true);
 closeLesson({"Knowledge + Critical Thinking"},{"AI answers. You decide what to trust."},198.62);
}
}
void scene(){cacao::run();}
