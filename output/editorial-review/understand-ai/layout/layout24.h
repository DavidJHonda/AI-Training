#include "passage.h"
void point24(double x,double y,string name,C c,double offset,double t){
 if(T<t)return;
 enter(x,y,t);dot(0,0,22,c,ink,5);word(name,0,offset,43,ink,HEAVY,258);end();
}
void drinks24(){
 desk(indigo);
 bool solved=T>=117.43,second=T>=122.33;
 head(T<103.38?"A simplified drink map":!solved?"Which cola is closer to A?":!second?"Pepsi is closer to A.":T<129.9?"What is close to B?":"Which drinks are neighbors?",133,56);
 oval(350,393,301,127,lav,ink);oval(953,393,256,127,mint,ink);
 point24(197,373,"Coke",blue,-47,83.06);
 point24(505,373,"Pepsi",blue,-47,85.1);
 if(!solved||second)point24(1002,365,"Coffee",blue,-48,91.45);
 double f=e(117.45,.91),x=351+117*f,y=403+12*f;
 if(solved)line(x,y,505,373,ink,5);
 point24(x,y,"A",butter,53,103.42);
 if(solved&&!second){
  word("Citrus gaps",945,325,42,ink);
  word("Coke    9 − 1 = 8",952,389,42,ink,HEAVY,402);
  word("Pepsi   10 − 9 = 1",952,453,42,ink,HEAVY,401);
 }
 if(second){
  point24(946,420,"B",butter,54,122.65);
  if(T>129.95)line(962,401,989,371,ink,4);
 }
}
bool edited(int k,double t){
 if(k==1){desk(teal);head("Layers update the numbers",134,55);tile(270,364,"it",205,butter);arrow(426,365,167,0,white);nums(899,365,6.42,7,1.1);band("Use the surrounding context",7.7,butter,492);return true;}
 if(k==4){desk(grape);head("Nearby positions can be related",134,53);for(int j=0;j<3;j++){double x=290+j*346;for(int k=0;k<7;k++)dot(x+68*cos(k*4),365+80*sin(k*4),9+9*e(t+k*.37),accents[j],ink);}band("Vector space",28.6,butter,499);return true;}
 if(k==7){desk(pine);head(T<77?"Seven drink ratings":"A seven-dimensional vector",134,56);row({"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"},382-62*e(75.15,.55),t,.4,-1,1151,90,34);row({"9","1","10","2","3","8","1"},457,75.7,.28,-1,1151);return true;}
 if(k==14){desk(indigo);head("Distance",134,58);tile(290,364,"A",187,mint);double x=1013-476*e(143.45,1.8);tile(x,364,"B",187,butter);line(391,363,x-101,363,cream,6);band("Smaller gap, closer positions",143.87,butter,488);return true;}
 if(k==17){desk(grape);head("Can context change a position?",134,55);tile(341,365,"it",257,butter);arrow(541,364,134,0,mint);nums(945,371,163.76);return true;}

 if(k==5){
  desk(pine);
 int n=T<35?0:T<41.6?1:T<43.2?2:T<45.3?3:T<48.9?4:T<52.8?5:T<56?6:T<59.72?7:T<63?8:9;
 head(Words{"Latitude and longitude • Two numbers locate a point","Dallas    32.78° N    96.80° W","Mountain View    37° N    122° W","New York City    41° N    74° W","Can you find the closest city?","A     38° N    120° W","A is closest to Mountain View","B     40° N    76° W","B is closest to New York City","Distance helps even without a match"}[n],134,n?54:43);
  label(638,393,1120,256,14,cream);
 for(int i=0;i<11;i++)line(144+98*i,276,144+98*i,507,0xd9cdae,2);for(int i=0;i<6;i++)line(116,288+i*40,1160,288+i*40,0xd9cdae,2);
 double a[]={32.78,37,41,38,40},b[]={96.8,122,74,120,76},ts[]={35.2,41.68,43.2,49,56.36};
 for(int i=0;i<5;i++){double x=154+(122-b[i])*19.83,y=453-(a[i]-32)*17.7; if(T<ts[i])continue;
 if(i>2&&T>(i==3?52.8:59.62)){double p=e(i==3?52.8:59.62,.64);line(x,y,x+(i==3?-40:40)*p,y+(i==3?18:-18)*p,russet,7);}
 enter(x,y,ts[i]);if(i<3){dot(0,0,15,blue,ink,4);txt(Words{"Dallas","Mountain View","New York City"}[i],i==1?119:i==2?-115:0,i==2?79:40,37,ink,HEAVY);}
 else {push(0,0,1,45);rr(0,0,28,28,2,coral,ink,4);end();txt(i==3?"A":"B",i==3?48:-43,-5,38,brick,HEAVY);}end();}
  return true;
 }
 if(k==2){
  desk(ocean);
  head(T<16.84?"Do the new values need to match?":"An exact match isn’t necessary",133,55);
  row({"Start","0.12","−0.34"},384-63*e(11.46,.54),t,.25,-1,1120,96,50);
  row({"Result","0.41","0.06"},461,12,.26,-1,1120,96,50);
  return true;
 }
 if(k==8||k==10||k==11||k==13){drinks24();return true;}
 if(k==9){
  desk(pine);
  if(T<110.59){
   head("The first six scores match",133,56);
   for(int j=0;j<3;j++){
    double y=299+94*j;word(Words{"A","Coke","Pepsi"}[j],175,y,49,j?white:butter);
    for(int h=0;h<6;h++)tile(374+h*121,y,Words{"9","1","10","2","3","8"}[h],111,mint,76,46);
    tile(1130,y,j==0?"?":j==1?"1":"10",111,butter,76,46);
   }
  }else{
   head("Compare the citrus scores",134,59);
   for(int j=0;j<3;j++){
    double x=258+382*j;
    word(Words{"Coke","A","Pepsi"}[j],x,302,55,j==1?butter:white);
    push(x,423,1+(j==1?.14*beat(112.79,.54):0));
    tile(0,0,j==0?"1":j==1?(T<112.73?"?":"9"):"10",301,j==1?butter:cream,130,86);end();
   }
  }
  return true;
 }
 if(k==12){
  desk(ocean);head(T<131.2?"Compare all seven ratings":"Each score is at most one point apart.",133,53);
  for(int j=0;j<2;j++){
   double y=319+132*j;word(j?"Coffee":"B",168,y,49,j?white:butter);
   for(int h=0;h<7;h++){
    auto a=j?Words{"1","9","0","9","8","10","0"}:Words{"2","8","0","8","7","9","0"};
    double x=337+h*133;tile(x,y,a[h],116,j?cream:butter,88,51);
    if(j&&T>129.7)marker(x,511,82,129.73+.29*h,mint);
   }
  }
  return true;
 }
 if(k==18||k==19||k==20){
  desk(pine);push(0,58+56*(1-e(171,.58)));rainy(166.62,171.58,179.05);end();
  double f=e(177.3,5.62),x=970-606*f,y=427-21*f-46*sin(f*pi);
  for(int j=0;j<58;j++)dot(64+jitter(j)*1150,315+jitter(j+83)*252,3,0x35887b);
  word("cat",188,399,50,mint);dot(253,406,18,mint,ink,4);
  if(T>=171.55){
   for(int j=0;j<39;j++){double p=double(j)/39;if(p<f)dot(970-606*p,427-21*p-46*sin(p*pi),4,cream);}
   dot(x,y,18,butter,ink,4);word("It",x+53,y-5,54,butter);
  }
  if(T>183.68)word("“It” stays a separate token.",640,498,49,cream,BOLD);
  return true;
 }
 return false;
}
