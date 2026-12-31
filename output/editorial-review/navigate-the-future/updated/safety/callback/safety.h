// Big Downside. The scene clock follows the previous review, including the donor ranges.
namespace safety {
const C iris=0x392675, sea=0x075452, dusk=0x172e4f, red=0xf96853, lime=0xc1e886, night=0x152341;
const Lines headings={"Hard to Control","Bad Actors Cause Harm","AI Can Miss the Intent"};
void checkmark(double x,double y,C col=ink,double z=1){
 push(x,y,z);path(-21,-1);L(-6,15);L(22,-16);stroke(col,10);end();
}
void cross(double x,double y,C c,double z=18){line(x-z,y-z,x+z,y+z,c,9);line(x-z,y+z,x+z,y-z,c,9);}
void bars(double x,double y,double w,double h,C c,double start,int n=25,int seed=1){
 push(x,y);
 for(int i=0;i<n;i++){
  double phase=(i+.5)/n;
  double level=(.18+.82*jitter(seed*27+i))*(.71+.29*sin(i*.65+T*6))*(.55+.45*sin(phase*pi));
  rr((phase-.5)*w,0,.61*w/n,8+h*level,8,phase<sat((T-start)/2.4)?c:lav);
 }end();
}
void shell(double x,double y,double scale,double a,C screen=cream){
 push(x,y,scale,a);
 rr(8,11,315,524,51,ink,ink,6);rr(0,0,315,524,51,0x626587,ink,7);
 rr(0,0,292,502,42,screen,ink,6);rr(0,-224,87,18,9,ink);
 dot(27,-224,4,0x587093);rr(0,226,110,8,4,ink);
 rr(-160,-94,8,57,3,ink);rr(160,-64,8,79,3,ink);
}
void mic(double x,double y,double z,C c){
 push(x,y,z);rr(0,-17,48,84,24,c,ink,5);
 path(-40,-14);L(-40,0);B(-40,53,40,53,40,0);L(40,-14);stroke(ink,8);
 line(0,40,0,57,ink,8);line(-21,57,21,57,ink,8);
 for(int j=-1;j<=1;j++)line(-22,-18+j*12,-9,-18+j*12,ink,4);end();
}
void phoneIcon(double x,double y,C c,double angle){
 push(x,y,1,angle);dot(0,0,44,c,ink,4);
 path(-24,8);Q(-25,-15,0,-15);Q(25,-15,24,8);L(12,8);L(9,-2);L(-9,-2);L(-12,8);paint(ink);end();
}
void accent(double x,double y,double z,C c){
 push(x,y,z);path(0,-26);Q(1,-2,22,0);Q(2,2,0,26);Q(-2,1,-22,0);Q(-1,-2,0,-26);paint(c);end();
}
void stamp(string s,double x,double y,double size,C c,double angle=0){
 push(x,y,1,angle);label(0,0,tw(s,size,HEAVY)+54,size+35,15,c,4,6);txt(s,0,0,size,ink,HEAVY);end();
}
void opening(){
 bg(T<5?sea:T<9.45?iris:dusk,1);
 double u=e(1,2.1);
 shell(908+20*sin(T*.9),384,1,-5+10*e(4.93,.65));
 txt("Voice update",0,-156,34,ink,HEAVY,248);
 if(T<5){
  dot(0,-14,92,mint,ink,5);mic(0,-13,1,butter);
  rr(0,125,221,23,11,ink);
  rr(-104+104*u,125,208*u+.1,13,7,butter);
  txt(T<3.1?"Installing…":"Ready!",0,172,32,ink,HEAVY);
 }else{
  bars(0,-29,242,154,T<9.45?teal:berry,5,21);
  txt("Your voice",0,77,36,ink,HEAVY);
  txt(T<9.45?"New words":"Fake call",0,133,34,T<9.45?teal:berry,HEAVY);
 }
 end();
 if(T<5){
  title("A new feature",355,338,68,cream,HEAVY,610);if(T>2.85){show(2.85);title("Exciting, right?",355,450,62,butter,SERIF,594);end();}
  if(T>3)for(int i=0;i<3;i++)accent(1100+i*44,226-53*i,ramp(3+i*.12)*(.9+.18*sin(4*T+i)),butter);
 }else if(T<9.45){
  title("What if AI",342,310,72);title("could sound",342,399,71);title("just like you?",342,492,71,butter,SERIF,605);
 }else{
  title("More capability",361,319,65,cream,HEAVY,642);
  if(T>11){show(11);title("can mean",361,406,57);title("more risk.",361,495,77,butter,SERIF);end();}
 }
}
void overview(){
 bg(iris,2,lav);
 for(int i=0;i<3;i++){
  double u=e(13.34+.73*i,.53);double y=240+149*i;
  push(65*(1-u),0);alpha(u);
  pointNumber(i+1,215,y,44);txt(headings[i],303,y,58,cream,HEAVY,895,0);
  end();
 }
}
void chip(double x,double y,double z,C c,bool tick=false){
 push(x,y,z);
 for(int i=-1;i<=1;i++){
  line(i*26,-63,i*26,63,ink,13);line(-63,i*26,63,i*26,ink,13);
  line(i*26,-61,i*26,61,butter,7);line(-61,i*26,61,i*26,butter,7);
 }
 label(0,0,96,96,17,c,5,5);if(tick)checkmark(0,0);else txt("AI",0,0,44,ink,HEAVY);end();
}
void shield(double x,double y,double z,C c,bool locked=true){
 push(x,y,z);path(-79,-76);Q(-30,-76,0,-98);Q(30,-76,79,-76);
 B(79,19,82,53,0,100);B(-82,53,-79,19,-79,-76);paint(c,ink,7);
 if(locked)checkmark(0,-3,ink,1.8);else txt("?",0,-6,90,ink,HEAVY);end();
}
void chapter(int j){
 bg(j==0?dusk:j==1?iris:sea,2);
 numberedHeading(j+1,headings[j],171);
 if(j==0){
  for(int i=-1;i<=1;i++){
   double k=e(19.1+(i+1)*.53,.65);path(640,387);Q(640,387+92*i,812,387+92*i);stroke(lav,6);
   dot(812,387+92*i,11,lav);dot(640+172*k*k,387+92*i*(2*k-k*k),12,butter);
   txt(i==1?"Yes":i==0?"Maybe":"No",903,387+92*i,40,i?cream:butter,HEAVY);
  }
  chip(520,387,2,mint);
 }else if(j==1){
  shell(635,381,.66,4);
  bars(0,-44,244,181,teal,79.4,17);txt("Voice AI",0,105,49,ink,HEAVY,238);end();
  for(int i:{-1,1}){
   double p=e(80+(i+1)*.65,.66);if(p<.001)continue;
   push(640+326*i*p,382,1,-6*i*p);alpha(p);stamp(i<0?"Voice-over":"Fake call",0,0,37,i<0?mint:peach);end();
  }
 }else{
  for(int i=4;i>0;i--)dot(640,385,i*42,i%2?red:cream,ink,5);
  double d=1-e(166.8,.58);
  push(640+255*d,385-42*d,1,-29);
  line(3,0,218,0,ink,13);line(3,0,218,0,butter,6);
  path(175,0);L(205,-27);L(253,-27);L(230,0);L(253,27);L(205,27);paint(butter,ink,5);end();
 }
 mid(Lines{"Can we explain every answer?","Who is using the tool?","Did AI respect the limits of the task?"}[j],625,45,cream,BOOK);
}
void program(){
 bg(dusk,2,sky);
 mid("Traditional software",160,55,cream);
 double t=e(23.3,1.18),k=e(25.2,1.15);
 line(253,411,555,411,cream,9);line(683,411,1011,411,cream,9);
 dot(253+285*t,411,18,butter,ink,4);if(T>25)dot(680+342*k,411,18,mint,ink,4);
 push(200,410,1,-5);label(0,0,218,192,14,cream);txt("4 + 3",0,-39,49,ink,BOOK);line(-81,0,81,0,ink,4);txt("7",0,48,55,teal,HEAVY);end();
 push(625,411,1+.05*beat(24.5));path(-171,0);L(0,-141);L(171,0);L(0,141);paint(T<24.53?lav:butter,ink,6);txt("Correct?",0,0,42,ink,HEAVY);end();
 if(T>26.08){show(26.08);dot(1061,411,112,mint,ink,6);txt("+1",1061,411,81,ink,HEAVY);end();}
 if(T>24.7){show(24.7);mid("If the answer is correct, add one point.",620,45,cream,BOOK);end();}
}
void network(){
 bg(iris,2,lav);
 bool inspect=T>=38.14;
 mid(inspect?"Engineers can inspect the parts.":"AI learns patterns.",157,53,cream);
 double x=640,y=398,spread=e(30.1,2.2);
 push(x,y,1);rr(0,0,306+596*spread,302,26,night,ink,6);
 if(T<31.24){push();alpha(1-e(30.1,1.07));txt("?",0,0,160,butter,HEAVY);end();}
 if(T>30.1){
 push(0,0,.26+.74*spread);alpha(spread);
 for(int j=0;j<5;j++)for(int a=0;a<4;a++)for(int b=0;b<4;b++){
   double l=(j-2.5)*149,h=(a-1.5)*76,u=fmod((T-30.1)*.42+j*.8+1,1.);
   line(l,h,l+149,(b-1.5)*76,0x534f7c,2.6);
   if(b==(j+a)%4)dot(l+149*u,h+u*(b-a)*76,6,butter);
 }
 for(int j=0;j<6;j++)for(int a=0;a<4;a++)dot((j-2.5)*149,(a-1.5)*76,15+3*sin(T*5+j+a),a%2?lav:mint,ink,3);
 if(inspect){
  double u=e(38.3,2.12);
  push(-223+298*u,-39+77*u);
  line(54,56,122,120,ink,32);line(54,56,122,120,butter,19);dot(0,0,78,ink);dot(0,0,70,butter);dot(0,0,58,night);
  for(int a:{-1,1}){line(-56,-24*a,56,24*a,lav,6);}dot(0,0,31,mint,ink,4);end();
 }
 end();}
 end();
 if(T<32)mid("A “black box”",623,48,butter,SERIF);
 else if(T<38.14)mid("Billions of learned values",624,46,butter,BOOK);
 else if(T>=40.28){show(40.28);mid("Why this answer? That’s harder to explain.",633,42,butter,BOOK);end();}
}
void refusal(){
 bg(iris,2);mid("Same dangerous request",155,56,cream);
 for(int i=0;i<2;i++){
  double t=i?47.84:44.42;if(T<t)continue;
  show(t);double y=327+i*185;
  txt(i?"Reworded":"Original",243,y,46,cream,HEAVY);
  double f=e(t,.78);
  line(401,y,844,y,cream,5);dot(403+434*f,y,14,butter,ink,4);chip(625,y,.98,lav);
  if(f>.98){push(997,y,1+.08*beat(t+.75));stamp(i?"Answered":"Refused",0,0,42,i?peach:mint,i?-3:2);end();}
  end();
 }
}
void guards(){
 bg(sea,2);
 if(T<54.1){
  title("How do we make",399,324,60,cream,HEAVY,659);title("AI safer?",399,429,79,butter,SERIF);
  shield(951,384,1.76+.08*beat(51.3),mint);return;
 }
 if(T<58.32){
  numberedHeading(1,"Train for safety",159);
  push(0,32);chip(640,394,1.41,butter);
  stamp("Harmful request",290,287,38,cream,-3);
  double f=e(54.9,.9);if(f>.01)arrow(408,351,140*f,50*f,cream,6);
  if(T>56){show(56);arrow(752,398,120,45,cream,6);stamp("“I can’t help with that.”",974,524,36,mint,-2);end();}end();
 }else if(T<63.46){
  numberedHeading(2,"Screen for harm",159);
  for(int i:{-1,1})rr(640+33*i,427,14,367,7,butter);
  for(int j=0;j<2;j++){
   double y=338+j*184,t=58.5+1.85*j,p=e(t,1.62);
   line(161,y,1119,y,lav,5);double x=j?1090-900*p:190+900*p;
   push(x,y);label(0,0,246,90,18,p>.6?mint:cream);
   txt(j?"Reply":"Request",0,0,40,ink,HEAVY);end();
  }

  for(int j=0;j<2;j++)if(T>59.62+j*1.85){push(640,338+j*184,1+.2*beat(59.62+j*1.85));dot(0,0,38,mint,ink,5);checkmark(0,0);end();}
 }else if(T<72.22){
  numberedHeading(3,"Limit what AI can do",159);
  chip(196,421,1.44,lav);

  line(300,421,960,421,cream,6);
  for(int j=0;j<3;j++){
   double p=e(64.1+j*.48,1.63);
   if(T>=64.1+j*.48){push(311+(422-91*j)*p,421,1,-5+5*p);label(0,0,119,76,6,mint,4,3);txt("$",0,0,44,teal,HEAVY);end();}
  }
  rr(841,421,20,228,9,butter,ink,5);
  if(T>66.4){show(66.4);shield(841,421,.77,butter,false);end();}
  shell(1073,421,.78,2);
  txt("Transfer",0,-144,46,ink,HEAVY);
  txt("$50",0,-27,77,teal,HEAVY);
  if(T>=67.27){show(67.27);rr(0,116,235,85,20,butter,ink,5);txt("Approve?",0,116,39,ink,HEAVY);end();}end();
  if(T>67.4){show(67.4);txt("Waiting for human approval",482,601,42,cream,BOOK,827);end();}
 }else{
  shield(301,389,1.85,mint);
  title("Safeguards help.",836,328,60,cream,HEAVY,682);
  if(T>73.78){show(73.78);title("Some risk remains.",836,431,56,butter,SERIF,713);end();}
 }
}
void perimeter(){
 bg(dusk,2,sky);
 if(T<92.57){
  mid(T<88.4?"Who’s behind the request?":"Trying to get past a safeguard",159,52,cream);
  push(313,417,1,-6);label(0,0,395,187,20,cream);
  for(int j=0;j<3;j++)for(int i=0;i<9;i++){
   int k=(int)((T-85)*8)%27;
   rr(-154+38*i,-56+39*j,30,32,6,(k==j*9+i)?butter:ink);
  }
  rr(0,59,195,32,6,lav,ink,4);end();
  shield(929,412,1.6,mint);
  for(int i=0;i<3;i++){
   double t=85.4+2.08*i;double p=e(t,1.19);
   if(T<t)continue;
   double y=411+135*(i-1);
   push(485+321*p,y,1,0);alpha(1-e(t+1.27,.6));rr(0,0,131,66,14,cream,ink,5);
   for(int j=-1;j<2;j++)dot(j*25,0,7,ink);end();
   if(p>.99){push(806,y,1+.16*beat(t+1.17));dot(0,0,34,red,ink,5);cross(0,0,ink,12);end();}
  }
 }else{
  mid(T<94.3?"Jailbreaking":"One opening is enough",154,56,cream);
  push(640,439,.91);chip(0,0,1.21,lav);
  for(int i=0;i<8;i++){
   double p=e(94.1+i*.19,.34);
   push(0,0,1,i*45);line(-91,-214,91,-214,cream,10);
   if(i!=2){
    rr(0,-214,64,50,8,night);if(p>.001){push(0,-214,p,-i*45);shield(0,0,.43,mint);end();}
   }else {rr(0,-214,72,63,9,dusk);}
   end();
  }
  if(T>96.3){
   double u=e(96.45,2.22);for(int j=0;j<14;j++)if(u>j/14.)dot(466-j*26,0,6,peach);
   dot(479-374*u,0,19,butter,ink,5);
  }
  end();
 }
}
void portrait(double x,double y,double z){
 push(x,y,z);dot(0,0,65,lav,ink,5);dot(0,-17,22,ink);
 path(-40,36);B(-40,-2,40,-2,40,36);Q(0,63,-40,36);paint(ink);end();
}
void videoTile(double x,double y,double z){
 push(x,y,z);label(0,0,486,295,19,cream,5,7);
 push();clip(-230,-132,460,243);rect(-230,-132,460,260,sky);dot(128,-61,49,butter);
 path(-260,65);L(-85,-102);L(20,8);L(105,-55);L(253,57);L(250,152);L(-260,145);paint(0x405e86);
 path(-132,-57);L(-85,-102);L(-35,-50);L(-74,-62);L(-99,-48);L(-108,-62);paint(cream);
 path(-235,21);Q(-108,83,232,-5);L(240,132);L(-239,145);paint(teal);
 for(int j=0;j<5;j++){
  push(-212+98*j,88,.75+.4*jitter(j));
  for(int k=0;k<3;k++){path(-32,-14-26*k);L(0,-82-26*k);L(32,-14-26*k);paint(0x15384b);}end();
 }
 push(55,48);path(-70,52);L(0,-60);L(66,52);paint(butter,ink,5);path(0,-60);L(90,-56);L(164,49);L(66,52);paint(peach,ink,5);
 path(-33,52);L(0,-16);L(31,52);paint(ink);end();end();
 line(-209,127,212,127,ink,5);dot(-195+383*e(112.34,5.7),127,11,red,ink,3);end();
}
void turn(){
 bg(iris,1);
 double p=e(104.67,1.3);
 shell(935-17*p,381,1,-5+8*p);
 txt("Voice AI",0,-157,39,ink,HEAVY);
 mic(0,-26,1.3,butter);
 bars(0,136,218,94,101,19);end();
 if(T<104.61){
  title("No jailbreak",357,339,74,cream,HEAVY,620);title("needed.",357,448,82,butter,SERIF);
 }else{
  title("An ordinary tool",361,313,60,cream,HEAVY,645);
  if(T>106.7){show(106.7);title("can be",361,396,57);title("misused.",361,486,75,butter,SERIF);end();}
 }
}
void callScreen(double x,double y,double z,bool incoming,double r=0){
 shell(x,y,z,r,incoming?cream:mint);
 txt(incoming?"Incoming call":"Calling…",0,-158,32,ink,HEAVY,251);
 portrait(0,-32,1);
 txt(incoming?"Unknown":"Mom",0,76,40,ink,HEAVY);
 phoneIcon(0,161,incoming?red:cream,incoming?0:43);end();
}
void scam(){
 if(T<112.32){
  bg(iris,1);title("A voice",352,319,86);title("cloning scam",352,433,73,butter,SERIF,610);
  callScreen(913,379,1,true,4+3*sin(T*29));return;
 }
 if(T<119.83){
  bg(sea,2);numberedHeading(1,"A voice clip",157);
  double u=e(114.7,1.16);
  videoTile(640-303*u,398,1.24-.17*u);
  if(T>114.7){
   push(937,396);alpha(u);bars(0,10,445,193,butter,115.41);
   txt("“We made it to camp!”",0,173,39,cream,BOOK,519);end();
   if(u>.8)arrow(631,401,56,0,cream,6);
  }
  return;
 }
 if(T<130.48){
  bg(iris,2);numberedHeading(2,"A cloned voice",157);
  double u=e(121.25,1);
  push(330,405);bars(0,-26,443,162,butter,119.86,23);txt("“We made it to camp!”",0,124,40,cream,BOOK,500);end();
  chip(640,378,1.03,mint);
  if(T>121.25){
   push(955,405);alpha(u);bars(0,-26,436,164,peach,122.57,23,5);
   if(T>123.6){show(123.6);txt("“I need help!”",0,124,44,cream,BOOK);end();}end();
  }
  if(T>125.12){show(125.12);mid("A familiar voice. Words they never said.",635,43,butter,SERIF);end();}
  return;
 }
 if(T<142.8){
  bg(0x382049,1,peach);numberedHeading(3,"A fake call",154);
  double u=e(132.42,1.08);
  callScreen(640-317*u,441,.85,true,(-5+3*sin(T*25))*(1-e(132.93,1)));
  if(T>133.23){
   bars(833,310,514,122,peach,133.52);
   if(T>134.5){show(134.5);title("“I need help!",829,429,52);end();}
   if(T>136.55){show(136.55);title("Send money",829,505,54);end();}
   if(T>139.16){show(139.16);title("right now!”",829,594,65,butter,SERIF);end();}
  }return;
 }
 bg(sea,2);double s=e(146.5,.57);
 if(T<146.62)callScreen(935,386,1-.24*s,true,-4);
 else callScreen(935,386,.76+.24*s,false,3);
 if(T<146.06) {title("What would",359,339,73);title("you do?",359,452,85,butter,SERIF);}
 else{
  title("Hang up.",355,265,76,butter,HEAVY);
  if(T>146.74){show(146.74);thoughtLines({"Call back using","the number you","already have."},355,458,54,568,cream,BOOK);end();}
 }
}
void spread(){
 bg(dusk,2);
 for(int i=0;i<3;i++) {
  double t=158.42+i*.99;
  if(T>=t){show(t);title(Lines{"Faster","Cheaper","Easier"}[i],280,267+124*i,63,i==1?butter:cream,i==1?SERIF:HEAVY);end();}
 }
 double f=e(155.61,2.64);
 for(int i=0;i<15;i++){
  int dx=(i%5-2),dy=i/5-1;double d=abs(dx)+abs(dy);
  double a=i==7?1:e(158.6+d*.98+.43*jitter(i),.45);
  if(a<=.001)continue;
  double z=i==7?.96-.695*f:.265*a;
  push(640+250*f+dx*132,384+dy*177,z,4*sin(T*12+i));shell(0,0,1,0);phoneIcon(0,0,red,0);
  for(int j:{-1,1})for(int k=1;k<=2;k++){push(0,0,1,j==1?0:180);path(42+k*20,-46);Q(72+k*20,0,42+k*20,46);stroke(ink,10);end();}
  end();end();
 }
}
void globe(double x,double y,double z){
 push(x,y,z);dot(0,0,81,sky,ink,6);oval(0,0,36,81,sky,ink,5);
 for(int i=-1;i<=1;i++)line(-78+11*abs(i),i*39,78-11*abs(i),i*39,ink,5);end();
}
void file(double x,double y,double z,C c){
 push(x,y,z);
 path(-51,-67);L(17,-67);L(51,-34);L(51,67);L(-51,67);paint(c,ink,5);
 path(17,-67);L(17,-34);L(51,-34);stroke(ink,4);
 for(int a=-1;a<=1;a++)line(-30,15+21*a,a==1?10:30,15+21*a,ink,6);end();
}
void lens(double x,double y,double z){
 push(x,y,z);line(51,51,112,112,ink,35);line(51,51,112,112,red,20);
 push();alpha(.15);dot(0,0,84,sky);end();
 for(int k=0;k<2;k++){pen(k?butter:ink,k?10:19);CGContextStrokeEllipseInRect(g,CGRectMake(-83,-83,166,166));}
 path(-45,-27);Q(-38,-46,-12,-50);stroke(cream,8);end();
}
void test(){
 bool review=T>=211.75;
 bg(night,2,sky);

 if(!review){
  title("OpenAI safety test",640,141,50);
  if(T<179) {
   title("July 2026",640,310,74,butter,SERIF);
   for(int j=0;j<3;j++)chip(640+197*(j-1),494,1.12+.07*beat(175.27+.31*j),j==1?mint:lav);return;
  }
  txt("Solve the challenges inside the test area.",640,220,41,cream,BOOK,1165);
 }else{
  mid("Red teams",145,57,cream);
  if(T>214.1)txt(T<220.2?"Find problems before release.":T<224.34?"Look for dangerous behavior.":T<226.87?"Test for weak spots.":"Check how agents work together.",640,226,44,butter,BOOK,1130);
 }
 double open=review?1-e(224.35,1.2):e(197.18,1.4);
 // A persistent fence encloses the simulated test area. The second site stays outside.
 double x0=89,x1=748,top=284,low=594,yy=439;
 rr((x0+x1)/2,yy,x1-x0,low-top,18,0x143d51);
 C edge=review&&T>=225.5?mint:sky;
 for(int i=0;i<18;i++){line(96+36*i,top,116+i*36,top,edge,5);line(96+36*i,low,116+i*36,low,edge,5);}
 for(int i=0;i<9;i++)for(int side=0;side<2;side++){
  double y=299+i*33,x=side?x1:x0;
  if(side&&i>=3&&i<=5&&open>.45)continue;
  line(x,y,x,y+17,edge,5);
 }
 if(!review && T<194.0){
  txt(T<184.33?"Test area":"Reduced safeguards",418,333,36,butter,HEAVY);
 }else if(!review&&T<198.25){
  txt("They tried to boost their scores.",418,333,37,butter,HEAVY,596);
 }else if(review)txt("Test area",418,333,36,sky,HEAVY);

 // Agents share a signal. No operational technical detail is shown.
 for(int i=0;i<3;i++){
  double x=219+197*i;
  if(i<2&&(T>194.25&&T<211.75||T>226.9)){
   double p=fmod((T+2.44)*1.22,1.0);
   line(x+50,455,x+148,455,peach,5);dot(x+50+98*p,455,10,butter);
  }
  double p=review?1:e(180.8+.25*i,.61);
  if(p>.001)chip(x,455,p*.86,i==1?mint:lav);
 }
 if(!review&&T<194.0){
  if(T>182.24){
   show(182.24);for(int i=0;i<3;i++)file(256+197*i,503,.42,cream);end();
  }
  if(T>185){show(185);shield(748,441,.59,peach,false);end();}
 }
 if(T<202.9||review){
  globe(1015,419,1.07);
  txt("Internet",1015,554,39,cream,HEAVY);
 }else{
  file(1015,414,1.08,cream);dot(1056,449,43,peach,ink,4);txt("!",1056,449,52,ink,HEAVY);
  txt("Hugging Face",1015,538,40,cream,HEAVY,398);
  txt("Private information",1015,587,33,peach,BOOK,430);
 }
 if(!review){
  if(T>198.12){
   double p=e(198.12,2.43);
   for(int i=0;i<12;i++)if(p>=i/12.)dot(674+i*22,453-32*i/12.,6,peach);
   if(p<.99)dot(674+264*p,453-32*p,15,butter,ink,4);
   else {push(748,439,1+.11*beat(200.52));dot(0,0,30,red,ink,4);txt("!",0,0,40,ink,HEAVY);end();}
  }
  if(T>=198.25){txt(T<206?"They looked online for answers.":"Nobody asked them to leave.",421,333,36,peach,HEAVY,575);}
  txt("Source · OpenAI, The Hugging Face incident and the road ahead",640,653,30,lav,BOOK,1122);
 }else{
  double a=e(216.90,2.60),b=e(219.61,3.96),c=e(226.72,2.7);
  double xx=218+194*a+336*b-227*c, yy2=443+11*sin(T*1.8);
  if(T>=225.4)shield(748,438,.52,mint);
  lens(xx,yy2,1.10);
 }
}
void retest(){
 bg(sea,2);
 mid("Safety testing never ends",159,55,cream);
 const Lines labels={"New ability","Test again","Improve safety"};
 for(int j=0;j<3;j++){
  double t=229.1+j*2.68,x=238+j*402;
  if(T<t)continue;
  show(t);
  if(j==0){chip(x,370,1.37,butter);accent(x+100,300,1,mint);}
  if(j==1)lens(x-22,350,.93);
  if(j==2)shield(x,372,.94,mint);
  txt(labels[j],x,543,43,cream,HEAVY,360);end();
  if(j&&T>t+.27)arrow(x-258,371,97,0,butter,7);
 }
 if(T>236.72){
  double p=e(236.72,1.7);path(1040,596);Q(640,742,238,596);
  push();alpha(p);stroke(butter,7);path(283,590);L(238,596);L(259,632);stroke(butter,7);end();
 }
}
}
void scene(){
 using namespace safety;
 if(T<13.43)return opening();
 if(T<18.53)return overview();
 if(T<22.94)return chapter(0);
 if(T<28.50)return program();
 if(T<44.36)return network();
 if(T<50.24)return refusal();
 if(T<79.20)return guards();
 if(T<85.35)return chapter(1);
 if(T<99.70)return perimeter();
 if(T<110.15)return turn();
 if(T<149.65)return scam();
 if(T<166.33)return spread();
 if(T<174.23)return chapter(2);
 if(T<229.1)return test();
 if(T<240.16)return retest();
 return closeLesson({"More powerful AI. Higher stakes."},{"Safety has to keep up."},242.8);
}
