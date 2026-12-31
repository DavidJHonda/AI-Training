// A print-style atlas. The two forecasts occupy the very same water.
namespace chart35 {
const C sea=0x102952, aqua=0x4bc4ba, orange=0xf67046;
void rose(double x,double y,double scale,double angle,bool face){
 push(x,y,scale);
 if(face){
  dot(10,12,233,ink);dot(0,0,231,butter,ink,8);dot(0,0,204,cream,ink,6);
  for(int i=0;i<60;i++){
   push(0,0,1,i*6);line(0,193,0,i%5?187:175,ink,i%5?2:5);end();
  }
  dot(0,0,129,lav,ink,4);
 }
 for(int i=0;i<8;i++){
  push(0,0,1,i*45);double len=i%2?85:125;
  path(0,-len);L(23,0);L(-23,0);paint(i%2?lav:mint,ink,3);
  path(0,-len);L(0,0);L(-23,0);paint(ink);
  if(i%2==0){push(0,-151,1,-i*45);txt(Lines{"N","E","S","W"}[i/2],0,0,39,face?ink:cream,HEAVY);end();}
  end();
 }
 if(face){
  push(0,0,1,angle);
  for(int j=0;j<2;j++){push(0,0,1,180*j);path(0,-145);L(31,0);L(-31,0);paint(j?sky:coral,ink,6);end();}
  dot(0,0,20,butter,ink,6);end();
 }end();
}
void opening(){
 bg(0x392273,1,lav);
 double p=e(1.6,1.2);
 rose(640+307*p,325,1.13-.2*p,410*(1-exp(-T*1.3))+42*sin(T*6)*exp(-T*.58),true);
 show(2.42);title("Where does all",362,252,76,cream,HEAVY,607);end();
 show(3.12);title("this actually land?",362,388,77,butter,SERIF,626);end();
}
void city(bool bad){
 bg(bad?0x443879:teal,2,lav);
 double h=bad?40:0;
 dot(968,253+h,112,bad?lav:butter,ink,6);
 for(int j=0;j<19;j++){
  double ht=74+115*jitter(j+39);rect(j*76-30,460-ht,73,ht,bad?0x7867a1:0x47ab9b);
 }
 if(bad)for(int j=0;j<110;j++){
  double y=fmod(jitter(j+3)*500+T*282,500.);
  line(jitter(j)*1320-y*.12,y,jitter(j)*1320-y*.12-5,y+17,lav,2);
 }
 for(int j=0;j<10;j++){
  double x=j*141-8,ht=144+jitter(j+129)*144+((j==2||j==4)?93:0);
  C tint=bad?(j%2?0x45426e:0x585485):vector<C>{peach,sky,mint,cream,butter}[j%5];
  push(x,502);rect(-62,-ht,130,ht,ink);rect(-56,6-ht,95,ht-6,tint);
  if(j==2||j==4){line(-9,-ht,-9,-ht-62,ink,6);dot(-9,-ht-63,7,coral,ink,3);}
  for(int a=0;a<3;a++)for(int b=0;b<(ht-58)/38;b++){
   rr(-35+a*27,-ht+29+b*38,15,22,2,bad&&jitter(j+a*6+b)>.82?butter:ink);
  }
  if(j==4){rr(-8,-ht+51,69,69,12,cream,ink,4);rect(-33,-ht+43,50,17,coral);rect(-16,-ht+68,17,50,coral);}
  end();
 }
 for(int j=0;j<5;j++)rect(108+j*277,456,23,102,ink);
 rect(0,425,1280,35,ink);rect(0,430,1280,10,bad?lav:butter);
 if(!bad)for(int i=0;i<4;i++){
  push(-205+(T-6)*180-i*178,397);rr(0,0,180,55,18,cream,ink,5);
  for(int k=-2;k<=2;k++)rr(k*31,-6,26,21,4,navy);
  line(-82,13,83,13,coral,6);end();
 }
 rect(0,530,1280,135,bad?dark:0x0a474b);
 for(int j=0;j<10;j++){
  double x=j*137+22,y=508+16*sin(j*33);
  line(x,561,x,y-34,ink,9);
  if(!bad){dot(x,y-29,35,mint,ink,5);dot(x-17,y-22,18,mint);line(x,y-16,x,y+8,ink,5);}
  else {line(x,y-6,x-19,y-23,ink,7);line(x,y-16,x+18,y-35,ink,7);}
 }
 rect(0,577,1280,35,ink);
 for(int j=0;j<14;j++)rect(110*j-60,591,52,6,cream);
}
void forecast(){
 if(T<21.15){
  if(T<16.7)city(false);
  if(T>=15.95){push();clip(0,0,1280*e(15.95,.75),664);city(true);end();}
  tag(T<16.33?"AI Optimist":"AI Worrier",305,100,51,T<16.33?butter:peach,-3);
 }else{
  bg(0x251e50,2,lav);title("Who knows for sure?",640,211,78,cream,HEAVY,1110);
  show(22.25);title("Nobody.",640,374,118,butter,SERIF);end();
  show(25);txt("Even the people building AI.",640,518,47,mint,BOLD);end();
 }
}
double coast(double y){
 return 158+48*sin(.022*y)+30*cos(.047*y)+11*sin(.118*y)+5*cos(.29*y)+30*cos(.009*y);
}
void shoreline(){
 for(int j=3;j>=0;j--){
  path(-20,-5);
  for(int i=-5;i<=680;i+=4)L(coast(i)+j*24,i);
  L(-20,680);
  paint(vector<C>{0xffcb66,0x177881,0x165775,0x123e68}[j],j?0x499397:cream,j?1.8:4);
 }
 for(int j=0;j<3;j++){
  path(-20,-5);for(int i=-5;i<680;i+=5)L(coast(i)-31-j*35,i);stroke(0xcc8637,2);
 }
 for(int j=0;j<3;j++){
  double x=45+j*32,y=212+24*sin(j*5);
  path(x-26,y);L(x,y-56);L(x+26,y);paint(teal,ink,4);
  path(x-11,y-32);L(x,y-55);L(x+11,y-32);paint(cream);
 }
}
void cutter(double x,double y,double z){
 push(x,y+4*sin(T*2.6),z,3*sin(T*2.3));
 path(-72,-23);L(85,-23);L(50,6);L(-50,6);paint(orange,ink,6);
 line(-8,-28,-8,-131,cream,5);
 line(-8,-122,78,-26,cream,2);line(-8,-122,-76,-26,cream,2);
 for(int k=0;k<5;k++)dot(-46+k*21,-9,4,ink);
 path(-17,-120);Q(-45,-95,-68,-36);L(-17,-36);paint(mint,ink,4);
 path(1,-119);Q(45,-83,64,-36);L(1,-36);paint(cream,ink,4);
 line(5,-62,46,-62,orange,6);line(5,-51,52,-51,orange,4);
 path(-8,-130);L(-55,-122+4*sin(T*6));L(-8,-110);paint(butter,ink,3);
 line(-87,9,58,9,sky,5);line(-69,20,6,20,sky,4);end();
}
void kraken(){
 // A curling, tapered tentacle with a row of suckers, like a nautical engraving.
 for(int j=0;j<3;j++){
  push(799+158*(j-1),416,j==1?1:.67,j==0?-28:j==1?0:29);
  path(-74,8);B(-90,-88,73,-120,34,-198);B(8,-245,-73,-195,-39,-168);
  B(-92,-181,-28,-303,63,-237);B(156,-165,13,-85,57,8);paint(0xf46c51,ink,7);
  path(-66,5);B(-82,-81,82,-127,36,-202);B(15,-242,-43,-218,-43,-187);
  B(-32,-228,54,-232,53,-161);B(53,-98,-30,-65,-6,5);paint(peach);
  for(int k=0;k<7;k++){
   double xs[]={-38,-34,-16,8,29,39,31}; dot(xs[k],-10-k*31,10-.9*k,cream,ink,3);
  }end();
 }
 for(int j=0;j<5;j++){
  push(573+102*j,417+5*sin(T*3+j));path(-60,8);Q(-25,3,0,-24);Q(24,2,62,8);paint(aqua,sea,5);end();
 }
}
void island(){
 push(939,349,1,-14);
 for(int j=3;j>=0;j--){
  path(0,0);
  for(int k=0;k<=150;k++){
   double a=k*2*pi/150,m=1+.11*sin(5*a)+.05*cos(13*a)+.03*cos(34*a);
   double x=(178+22*j)*cos(a)*m,y=(115+20*j)*sin(a)*m;
   if(!k)path(x,y);else L(x,y);
  }paint(vector<C>{mint,cream,aqua,0x166485}[j],navy,3);
 }
 for(int j=-1;j<=1;j++){
  push(j*62,10+24*abs(j),1,14);
  path(-55,36);L(0,-61);L(55,36);paint(teal,ink,5);
  path(-21,-25);L(0,-61);L(20,-25);L(5,-31);L(-3,-22);paint(cream);end();
 }end();
}
void chart(){
 bg(sea,2,0x51a5da);
 for(int j=0;j<54;j++){
  double x=200+1060*jitter(j*12),y=633*jitter(j*18)+18;
  push(x,y);alpha(.37);path(-24,0);Q(-13,0,-12,-7);Q(-5,2,0,0);Q(8,1,12,-7);Q(15,1,24,0);stroke(0x61b9cf,2);end();
 }
 shoreline();rose(1157,110,.49,0,false);
 double startX=coast(388)+74;
 dot(startX,388,17,coral,ink,5);dot(startX,388,6,cream);
 double a=e(28.6,6.4),s=e(66.5,10.9);
 auto route=[&](double u){return CGPoint{startX+(646-startX)*u,388-94*sin(1.52*pi*u)+24*sin(u*pi*3)};};
 for(int j=1;j<=32*a;j++){
  auto p=route(j/32.);dot(p.x,p.y,5.7,butter);
 }
 if(T<36.5)title("Uncharted water",661,102,62,cream,HEAVY,785);
 else if(T<48)title(T<42.8?"What’s out there?":"The future of AI",661,102,64,cream,HEAVY,790);
 else if(T<58.2)title("The AI worrier",661,102,60,peach,HEAVY);
 else if(T<66.5)title("The AI optimist",661,102,60,mint,HEAVY);
 else if(T<73.7)title("What did they find?",661,102,60,cream,HEAVY);
 else if(T<78.8)title("Something unexpected.",642,90,60,butter,HEAVY,772);
 else if(T<87.5)title("One map. Two views.",661,102,60,cream,HEAVY,790);
 if(T>35.1&&T<37.6){show(35.1);title("?",807,329,157,butter,SERIF);end();}
 if((T>=37.6&&T<42.8)||(T>=48&&T<58.2)){
  double r=T<43?e(37.6,1.55):e(48,.9);
  push(58,295*(1-r));clip(0,-30,1280,463-295*(1-r));kraken();end();
  if(T>52.9){show(52.9);txt(T<55?"Jobs disappear":T<56.35?"Systems get hacked":"AI takes over",777,552,47,cream,HEAVY,864);end();}
 }
 if(T>=42.8&&T<48)title("?",807,329,157,butter,SERIF);
 if(T>=58.2&&T<66.5){
  double k=e(58.2,7.8);
  dot(842,293,83,butter);rect(712,315,269,65,sea);
  for(int j=0;j<5;j++)line(732+15*j,315+15*j,952-15*j,315+15*j,butter,7);
  for(int j=0;j<3;j++){
   push(530+k*520+j*57,235+24*sin(j*7+T*.65),.75+.13*j);
   double d=15+5*sin(T*4+j);path(-27,-d);Q(-10,-d,0,0);Q(11,-d,27,-d);stroke(cream,5);end();
  }
  for(int j=0;j<3;j++){
   double off=28*sin(T+j);
   line(623+60*j+off,416+33*j,1043-60*j+off,416+33*j,sky,5);
  }
 }
 if(T>=73.7){push();clip(645,153,611*e(73.7,3.7),410);island();end();}
 auto b=route(s);cutter(b.x,b.y,.92);
 if(T>=82.48&&T<87.5){
  show(82.48);tag("Real risks",465,558,39,peach,-2);end();
  show(84.55);tag("Real benefits",905,558,39,mint,2);end();
 }
 if(T>=87.5){push();alpha(.78*e(87.5,.42));rect(0,0,1280,664,navy);end();
  show(87.6);title("AI is here",640,255,94,cream,HEAVY);title("to stay.",640,403,104,butter,SERIF);end();}
}
}
void scene(){
 if(T<6.7)chart35::opening();
 else if(T<27.8)chart35::forecast();
 else if(T<92)chart35::chart();
 else{
  push(0,-56);T-=160./30;
  if(T<104.105){T+=27.561666667;questions();}
  else closeLesson({"Nobody has a map of what’s coming."},{"You’re ready to sail into the blank space."},106.29);
  end();
 }
}
