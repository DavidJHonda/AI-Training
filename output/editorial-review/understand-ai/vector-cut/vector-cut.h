#include "boxed-passage.h"
struct States {
 CGMutablePathRef paths[3];
 States(){
  for(auto &p:paths)p=CGPathCreateMutable();
  FILE *file=fopen("states.bin","rb");
  for(int i=0;i<51;i++){
   auto path=paths[max(0,i-48)];
   int n;fread(&n,4,1,file);
   while(n--){
    int op;float x,y;fread(&op,4,1,file);fread(&x,4,1,file);fread(&y,4,1,file);
    if(op=='M')CGPathMoveToPoint(path,nullptr,x,y);
    if(op=='L')CGPathAddLineToPoint(path,nullptr,x,y);
    if(op=='Z')CGPathCloseSubpath(path);
   }
  }
  fclose(file);
 }
 void draw(double scale){
  push(3,5);fill(ink);CGContextAddPath(g,paths[0]);CGContextFillPath(g);end();
  fill(cream);CGContextAddPath(g,paths[0]);CGContextFillPath(g);
  CGContextAddPath(g,paths[1]);stroke(0xb3a997,1.6/sqrt(scale));
  CGContextAddPath(g,paths[2]);stroke(ink,2.6/sqrt(scale));
 }
};
// Project every pin with the same Albers parameters as the lesson.
CGPoint position24(double lon,double lat){
 double n=.6028370046288244,theta=n*(lon+96)*pi/180;
 double r=718.3230492926465*sqrt(1.351221325417899-2*n*sin(lat*pi/180))/n;
 return CGPointMake(365.66482362552307+r*sin(theta),-738.5903603982459+r*cos(theta));
}
void usa(){
 desk(pine);
 static States land;
 const CGPoint points[]={position24(-96.80,32.78),position24(-122,37),position24(-74,41),position24(-120,38),position24(-76,40)};
 double west=e(49.43,1.05)-e(54.94,.95),east=e(56.95,1.02)-e(62.71,1.02);
 double mag=west+east,scale=1.34+2.52*mag;
 double cx=360+(122-360)*west+(562-360)*east,cy=185-20*west-47*east;
 auto at=[&](int i){return CGPointMake(640+(points[i].x-cx)*scale,369+(points[i].y-cy)*scale);};
 push();
 CGContextClipToRect(g,CGRectMake(0,127,1280,537));
 push(640,369,scale);push(-cx,-cy);land.draw(scale);end();end();
 double arrival[]={35.14,41.65,43.18,48.95,56.15};
 // A short pulse draws attention to the closest pair after students have had a look.
 for(int i=3;i<5;i++){
  double reveal=i==3?52.86:59.8;
  if(T<reveal)continue;
  auto a=at(i),b=at(i-2);
  double p=e(reveal,.54);
  line(a.x,a.y,mix(a.x,b.x,p),mix(a.y,b.y,p),ink,11);
  line(a.x,a.y,mix(a.x,b.x,p),mix(a.y,b.y,p),butter,6);
  if(T>reveal+.43){push();double pulse=e(reveal+.43,.86);alpha(1-pulse);double r=19+20*pulse;pen(ink,4);CGContextStrokeEllipseInRect(g,CGRectMake(b.x-r,b.y-r,2*r,2*r));end();}
 }
 for(int i=0;i<5;i++){
  if(T<arrival[i])continue;
  auto p=at(i);
  double popIn=ramp(arrival[i],.35),r=(1+.42*mag)*popIn;
  push(p.x,p.y,r);
  if(i<3){dot(0,0,13,blue,ink,3);dot(0,0,5,white);}
  else{push(0,0,1,45);rr(0,0,20,20,2,coral,ink,3);end();}
  end();
 }
 for(int i=0;i<5;i++){
  if(T<arrival[i])continue;
  double fade=1;
  if(i==0)fade=1-e(49.38,.23)+e(55.68,.23)-e(56.93,.23)+e(63.53,.23);
  if(i==1||i==3)fade=1-e(56.94,.19)+e(63.52,.22);
  if(i==2||i==4)fade=1-e(49.4,.17)+e(55.74,.18);
  if(fade<=0)continue;
  auto p=at(i);string text=Words{"Dallas","Mountain View","New York City","A","B"}[i];
  double x=p.x+(i==2?-24:0),y=p.y+(i==3?-49:i==2?-52:50);
  double size=34+(i?6*mag:0),wid=tw(text,size,HEAVY)+30;
  push(x,y);alpha(fade*ramp(arrival[i]+.07,.26));
  rr(0,0,wid,52+5*mag,12,i<3?ink:butter);
  word(text,0,-1,size,i<3?cream:ink);end();
 }
 end();
 int n=T<35.14?0:T<41.65?1:T<43.18?2:T<45.3?3:T<48.9?4:T<52.86?5:T<56?6:T<59.8?7:T<63?8:9;
 head(Words{"Latitude and longitude","Dallas     32.78° N    96.80° W","Mountain View     37° N    122° W","New York City     41° N    74° W","Which city is closest?","A     38° N    120° W","A is closest to Mountain View","B     40° N    76° W","B is closest to New York City","Distance helps even without an exact match"}[n],79,52);
}
bool edited(int k,double t){
 if(k==1){desk(teal);head("Layers update the numbers",134,55);tile(270,364,"it",205,butter);arrow(426,365,167,0,white);nums(899,365,6.42,7,1.1);band("Use the surrounding context",7.7,butter,492);return true;}
 if(k==4){desk(grape);head("Nearby positions can be related",134,53);for(int j=0;j<3;j++){double x=290+j*346;for(int k=0;k<7;k++)dot(x+68*cos(k*4),365+80*sin(k*4),9+9*e(t+k*.37),accents[j],ink);}band("Vector space",28.6,butter,499);return true;}
 if(k==17){desk(grape);head("Can context change a position?",134,55);tile(341,365,"it",257,butter);arrow(541,364,134,0,mint);nums(945,371,163.76);return true;}

 if(k==2){
  desk(ocean);
  head(T<16.84?"Do the new values need to match?":"An exact match isn’t necessary",133,55);
  row({"Start","0.12","−0.34"},384-63*e(11.46,.54),t,.25,-1,1120,96,50);
  row({"Result","0.41","0.06"},461,12,.26,-1,1120,96,50);
  return true;
 }
 if(k==21){ending("Meaning is a position","in vector space.","Similar meanings usually sit close together.",t);return true;}
 if(k==5){usa();return true;}
 if(k==6){
  desk(indigo,1);
  double u=e(70.84,.65);
  head(T<70.93?"Two coordinates locate a city":"A vector can have more than two numbers",145,55);
  for(int j=0;j<5;j++){
   if(j>=2&&T<71.49+.12*(j-2))continue;
   double x=640+(j-2)*230;
   if(j<2){
    x=mix(640+(j-.5)*352,x,u);
    label(x,355,315-105*u,122,12,j?mint:butter);
    push();alpha(1-e(70.84,.29));word(j?"96.80° W":"32.78° N",x,355,51,ink,MONO,280);end();
    push();alpha(e(71.15,.28));word(j?"−0.34":"0.12",x,355,51,ink,MONO,188);end();
   }else{
    enter(x,355,71.49+.12*(j-2));
    label(0,0,210,122,12,accents[j%5]);
    word(Words{"0.87","−0.16","0.02"}[j-2],0,0,51,ink,MONO,188);end();
   }
  }
  if(T<70.85)word("Dallas",640,485,51,white);
  return true;
 }
 if(k>=18&&k<=20){
  desk(pine);
  double expand=e(171,.58);
  push(0,330-40*expand-144*e(172.55,.65)-219);
  boxedPassage(e(179.05,1.2),expand,T>=171.58);
  end();
  if(T<173)return true;
  push();alpha(e(173,.55));
  double f=e(177.3,5.62),x=970-606*f,y=427-21*f-46*sin(f*pi);
  for(int j=0;j<58;j++)dot(64+jitter(j)*1150,306+jitter(j+83)*215,3,0x35887b);
  word("cat",176,400,50,mint);dot(253,406,18,mint,ink,4);
  for(int j=0;j<39;j++){double p=double(j)/39;if(p<f-.12)dot(970-606*p,427-21*p-46*sin(p*pi),4,cream);}
  dot(x,y,18,butter,ink,4);word("It",x+53,y-5,54,butter);
  if(T>183.68)word("“It” stays a separate token.",640,514,49,cream,BOLD);
  end();return true;
 }
 return false;
}
