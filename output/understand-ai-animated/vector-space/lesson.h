#include "context.h"
void chart7(){
 desk(pine);head("Latitude and longitude",144,50);label(638,362,1115,331,15,cream);
 for(int i=0;i<11;i++)line(144+98*i,215,144+98*i,503,0xd9cdae,2);for(int i=0;i<6;i++)line(116,228+i*52,1160,228+i*52,0xd9cdae,2);
 double a[]={32.78,37,41,38,40},b[]={96.8,122,74,120,76},ts[]={35.2,41.68,43.2,49,56.36};
 for(int i=0;i<5;i++){double x=154+(122-b[i])*19.83,y=452-(a[i]-32)*23; if(T<ts[i])continue;
 if(i>2&&T>(i==3?52.8:59.62)){double p=e(i==3?52.8:59.62,.64);line(x,y,x+(i==3?-40:40)*p,y+(i==3?23:-23)*p,russet,7);}
 enter(x,y,ts[i]);if(i<3){dot(0,0,15,blue,ink,4);txt(Words{"Dallas","Mountain View","New York City"}[i],i==1?119:i==2?-115:0,i==2?87:43,34,ink,HEAVY);}
 else {push(0,0,1,45);rr(0,0,28,28,2,coral,ink,4);end();txt(i==3?"A":"B",i==3?48:-43,-5,38,brick,HEAVY);}end();}
 int n=T<35?0:T<41.6?1:T<43.2?2:T<45.3?3:T<48.9?4:T<52.8?5:T<56?6:T<59.72?7:T<63?8:9;
 band(Words{"Two numbers locate a point","Dallas    32.78° N    96.80° W","Mountain View    37° N    122° W","New York City    41° N    74° W","Can you find the closest city?","A     38° N    120° W","A is closest to Mountain View","B     40° N    76° W","B is closest to New York City","Distance helps even without a match"}[n],31.5,mint,594);}
void taste7(double now){
 desk(indigo);head("A simplified drink map");oval(330,391,266,153,lav,ink);oval(929,391,266,153,mint,ink);txt("Soft drinks",330,581,39,white,HEAVY);txt("Coffee and tea",929,581,39,white,HEAVY);
 for(int i=0;i<5;i++){double t=vector<double>{83.21,84.95,91.55,103.6,122.6}[i];if(now<t)continue;
 double x=vector<double>{231,416,1000,366,929}[i],y=vector<double>{401,410,368,372,424}[i];
 enter(x,y,t);dot(0,0,16,i>2?coral:blue,ink,4);txt(Words{"Coke","Pepsi","Hot coffee","Mystery A","Mystery B"}[i],0,(i==2||i==3)?-52:52,36,ink,HEAVY);end();}
 if(now>105.2)linkTo(366,416,390,11,105.2,ink,4);
 if(now>125)linkTo(929,1000,410,-28,125,ink,4);}
void map7(double t){
 desk(teal);head("A map of meaning");label(640,375,1100,305,24,cream);
 double p=e(177.35,5.64);for(int i=0;i<4;i++){double x=vector<double>{290,598,969,971-579*p}[i],y=vector<double>{343,437,302,436-44*p-81*sin(pi*p)}[i];if(i==3&&T<171.5)continue;dot(x,y,16,i==3?coral:blue,ink,4);txt(Words{"cat","mat","rainstorm","it"}[i],x,y+(i==0||i==2?-49:48),39,ink,HEAVY);}
 if(T<176.8)band("What could “it” mean?",173,mint,588);else band(T<183.6?"Update the vector":"Separate tokens, connected meanings",177.04,mint,588);}
vector<double> starts={0,4.4,10.32,19.4,24.9,31.44,68,73,79.2,107.93,117.43,122.33,127.28,135.4,142,146.45,153.9,162,166.62,172.4,187.62,191.92},wipes={31.44,107.93,146.45};
void draw(int k,double t){switch(k){
case 0:{slide("Each token","starts here","An embedding",t);nums(916,369,1.5);}break;
case 1:{desk(teal);head("Layers update the numbers");tile(270,364,"it",205,butter);arrow(426,365,167,0,white);nums(899,365,6.42,7,1.1);band("Use the surrounding context",7.7);}break;
case 2:{panel("Do the new values need to match?",{"Start","0.12","−0.34"},{"Result","0.41","0.06"},t,12,16.84,"An exact match isn’t necessary");}break;
case 3:{slide("How close","are they?","Compare positions",t,teal);for(int j=0;j<6;j++)dot(872+51*cos(j)+114*(j>2),370+49*sin(j)+24*cos(T+j),18,j>2?peach:white,ink);}break;
case 4:{desk(grape);head("Nearby positions can be related");for(int j=0;j<3;j++){double x=290+j*346;for(int k=0;k<7;k++)dot(x+68*cos(k*4),365+80*sin(k*4),9+9*e(t+k*.37),accents[j],ink);}band("Vector space",28.6);}break;
case 5:{chart7();}break;
case 6:{slide("Two numbers","place a city","What about seven?",69.83);globe(919,358,1.18);}break;
case 7:{desk(pine);head("Seven drink ratings");row({"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"},324,t,.4,-1,1151,90,34);row({"9","1","10","2","3","8","1"},447,75.7,.28,-1,1151);band("A seven-dimensional vector",77);}break;
case 8:{taste7(T);}break;
case 9:{desk(pine);head("The first six values match");for(int j=0;j<3;j++){double y=285+105*j;tile(245,y,Words{"Mystery A","Coke","Pepsi"}[j],313,accents[j]);tile(711,y,"9     1     10     2     3     8",569,cream);reveal(Words{"9","1","10"}[j],1104,y,148,112.73+1.43*j,butter,0);}band("Compare the last rating, citrus",110.28,mint,599);}break;
case 10:{desk(indigo);head("Which citrus score is closer to 9?");odds("Coke",360,295,.8,117.6,peach,622,1,"8");odds("Pepsi",360,412,.1,118.85,mint,622,1,"1");band("Pepsi has the smaller gap",119.87);}break;
case 11:{taste7(T);}break;
case 12:{desk(ocean);head("Compare all seven ratings");field(642,305,1097,"Mystery B","2       8       0       8       7       9       0",t);field(642,449,1097,"Coffee","1       9       0       9       8      10      0",128.39,mint);band("Hot coffee is the closest match",130.06);}break;
case 13:{taste7(140);ring(396,391,88,69,138.45);ring(967,399,99,77,140.15);}break;
case 14:{desk(indigo);head("Distance");tile(290,364,"A",187,mint);double x=1013-476*e(143.45,1.8);tile(x,364,"B",187,butter);line(391,363,x-101,363,cream,6);band("Smaller gap, closer positions",143.87);}break;
case 15:{slide("AI works at","a larger scale","Thousands of dimensions",148.36,teal);net(921,373,1,t);}break;
case 16:{slide("Updated","vectors","Position carries meaning",156.1);nums(927,347,155.12,2);}break;
case 17:{desk(grape);head("Can context change a position?");tile(341,365,"it",257,butter);arrow(541,364,134,0,mint);nums(945,371,163.76);}break;
case 18:{sentence(166.26,2);}break;
case 19:{map7(t);}break;
case 20:{sentence(180,1,188.3);band("“It” connects to “cat” in this sentence",189,mint,610);}break;
case 21:{ending("Meaning has a position","in vector space.","Similar meanings often sit close together",t);}break;
}}
