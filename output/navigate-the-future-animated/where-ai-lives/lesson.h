#include "future.h"
void mathF(){desk(indigo);head("How fast does the math add up?");double a[]={98.84,102.48,110.84},b[]={99.55,106.31,114.5};for(int j=0;j<3;j++){double x=264+376*j;card(x,365,347,256,Words{"One token","Short answer","Conversation"}[j],{Words{"1 token","~75 words","~750 words"}[j],Words{"100 billion","10 trillion","100 trillion"}[j]},a[j],accents[j],0,b[j]-a[j]);}band("Approximate calculations in this example",97.3);}
void aisleF(double t){desk(teal);head("Inside a data center");for(int j=0;j<2;j++){double x=347+j*600;rackF(x,402,1.18,t);}double x=148+339*e(t+1,8);push(x,591,.98);line(-11,-101,-15+11*sin(6*T),-58,cream,17);line(-15+11*sin(6*T),-58,-24+19*sin(T*6),-9,cream,15);line(11,-101,12-11*sin(T*6),-58,cream,17);line(12-11*sin(T*6),-58,19-19*sin(T*6),-9,cream,15);rr(0,-142,59,110,25,butter,ink);line(-13,-174,-24,-135,ink,15);line(-24,-135,22*sin(T*6),-109,ink,13);rr(0,-206,19,26,7,ink);oval(0,-232,30,34,ink,cream,3);rr(1,-256,61,24,11,butter,ink,3);rr(6,-247,76,8,3,butter,ink,3);end();}
void neighborsF(int n,string foot,double t){desk(indigo);head("Living near a data center",151,54);Words a={"Electricity","Water","Noise","Permanent jobs"};for(int j=0;j<4;j++){double x=362+555*(j%2),y=280+143*(j/2);bool on=n==j;label(x,y,510,112,14,on?butter:cream);txt(a[j],x+46,y,43,ink,HEAVY,364);push(x-190,y,on?1+.11*sin(3*T):.85);
if(j==0){path(0,-37);L(28,-37);L(7,-5);L(26,-5);L(-15,38);L(-5,6);L(-29,6);paint(peach,ink,5);}
if(j==1){path(0,-37);Q(52,28,0,31);Q(-52,28,0,-37);paint(sky,ink,4);line(-12,7,-8,15,cream,5);}
if(j==2){for(int h=-2;h<=2;h++){double v=18+11*sin(h*2+(on?T*5:0));line(13*h,-v,13*h,v,ink,7);}}
if(j==3){rr(0,-13,29,29,4,mint,ink,5);rr(0,6,71,48,6,mint,ink,5);line(-31,5,31,5,ink,4);rr(0,7,11,14,2,ink);}end();}band(foot,t+.67,mint,566);}
void sheetF(double t){window(922,368,456,331,"Expenses");for(int j=0;j<3;j++){double y=311+j*79;rr(919,y,392,65,7,j==2&&T>t+1.7?butter:lav);txt(Words{"Jan","Feb","Mar"}[j],816,y,39);txt(Words{"$50","$56","$94"}[j],1026,y,39);}}
vector<double> starts={0,7.36,11.32,18.1,24.94,31.38,41.72,49.06,57.28,61.68,68.78,74.56,78.28,85.54,91.17,96.3,117.92,124.34,130.68,141.44,146.38,151.3,158,168.22,176.25,181.84,185.98,192.92,197.62,201.88,206.82,212.68,220.4,224.88,230.52,235.12,243.54,254.58,259.96},wipes={68.78,141.44,181.84,243.54};
void draw(int k,double t){switch(k){
case 0:{slide("25 years","ago","A spreadsheet on your drive",t);sheetF(600);}break;
case 1:{slide("Drive crash","No backup?","Work gone.",t,grape);caution(929,371,1.2,t);}break;
case 2:{desk(teal);head("Today  /  Same spreadsheet");push(375-922*.84,392-368*.84,.84);sheetF(600);end();handset(959,407,.83,"Expenses",{"Jan   $50","Feb   $56","Mar   $94"},14.6);linkTo(583,778,366,-65,14.32);}break;
case 3:{slide("Devices off.","Where’s the file?","A copy on a server",21);rackF(925,366,1,t);}break;
case 4:{slide("The cloud","Real computers","Access over the internet",t,teal);globe(918,360,1.13);}break;
case 5:{pairT("Two jobs for the cloud","Store files",{"Keep your spreadsheet"},"Run software",{"Work on it online"},33.26,36.8,"Access from your devices",39);}break;
case 6:{slide("Keeping","a copy","Little computing effort",t);folder(924,361,1,"Expenses",t);}break;
case 7:{slide("Ask about","the same file","Why the jump in March?",51.78);sheetF(52.44);}break;
case 8:{chat("An answer in seconds","Why did my expenses jump in March?","Let’s check what changed by $38.",t,58.56);}break;
case 9:{slide("Behind the","answer","A lot of math",t,grape);motor(925,358,1,t);}break;
case 10:{slide("Start with","the text","How does AI read it?",t);sheetF(69);}break;
case 11:{tokenLine("A question in pieces",{"Why","did","expenses","jump","?"},t,"Tokens",.25);}break;
case 12:{slide("A token","becomes a vector","Thousands of numbers",t,grape);label(922,363,455,346,18,ink);for(int j=0;j<20;j++)txt(to_string(int(990*jitter(j+7))),754+j%4*110,240+j/4*62,40,j%4?cream:mint,MONO);}break;
case 13:{slide("Layer by","layer","The numbers change.",t,teal);net(926,362,.97,t);}break;
case 14:{desk(grape);head("Context matters");row({"expenses","in","March"},350,t,.4,2);linkTo(280,1014,284,-51,92.9);band("A month on the spreadsheet",94);}break;
case 15:{mathF();}break;
case 16:{slide("Seconds on","your screen","Trillions of calculations",t);clockFace(921,365,1.17,T*.35);}break;
case 17:{slide("Compute","The capacity","to run all that math",t,grape);rackF(916,365,.99,t);}break;
case 18:{slide("One question","at a time?","Multiply by millions.",133.68);globe(925,363,1.08);for(int j=0;j<47;j++){double a=j*.86,r=133*sqrt(jitter(j+2));dot(925+r*cos(a),363+r*sin(a),8*e(134.5+j*.1),butter,ink,2);}}break;
case 19:{slide("Where?","A data center","Buildings full of servers",t,teal);rackF(915,364,1,t);}break;
case 20:{slide("GPUs","Specialized chips","Many calculations at once",t);motor(927,373,.96,t);}break;
case 21:{desk(teal);head("How big can a data center get?");for(int j=0;j<3;j++){enter(282+358*j,363,152.2+j*.58);rr(0,0,330,166,10,mint,ink);for(int a=-4;a<=4;a++)line(a*32,-77,a*32,77,cream,4);end();}band("Multiple football fields",153.9);}break;
case 22:{aisleF(t);}break;
case 23:{slide("Server racks","Tall cabinets","Servers stacked inside",t);rackF(922,366,1.16,t);ring(922,321,82,25,172.09,butter);}break;
case 24:{slide("Who lives","nearby?","Local consequences",t,grape);globe(923,361,1.03);}break;
case 25:{neighborsF(0,"Added demand on the grid",t);}break;
case 26:{neighborsF(0,"About 12% of U.S. electricity by 2030?",187.52);txt("Berkeley Lab estimate for U.S. data centers",640,202,27,white);}break;
case 27:{neighborsF(0,"Household bills can rise.",t);}break;
case 28:{neighborsF(1,"Cooling hot chips takes water.",t);}break;
case 29:{neighborsF(1,"A large site can use about 1 million gallons on a hot day.",t);}break;
case 30:{neighborsF(1,"Evaporated water needs replacing.",t);}break;
case 31:{neighborsF(2,"Cooling fans run 24 hours a day.",214.56);}break;
case 32:{neighborsF(2,"A constant hum can cost neighbors sleep.",t);}break;
case 33:{neighborsF(3,"Construction can bring many jobs.",227.78);}break;
case 34:{neighborsF(3,"Fewer jobs once the center opens.",t);}break;
case 35:{statement("Digital convenience.","Local costs.","Neighbors live with the trade-offs.",t,grape);}break;
case 36:{listT("How companies are adapting",{"Secure more electricity","Reuse cooling water","Design more efficient chips"},{245.32,247.42,249.44},teal);}break;
case 37:{desk(indigo);head("Behind your answer");handset(320,410,.84,"AI chat",{"You asked…","Here’s why…"},t);linkTo(481,711,391,-54,256);rackF(928,408,.91,t);}break;
case 38:{ending("Your question travels","to a real place.","Someone else’s neighborhood.",260.7);}break;
}}
