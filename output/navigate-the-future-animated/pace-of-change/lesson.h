#include "future.h"
void dogF(bool odd){push(897,403,1.04);label(0,-15,483,425,19,sky);rr(0,119,474,118,8,mint);push(-99,9,1,22*sin(T*4));path(0,0);Q(-92,-10,-79,-91);stroke(ink,36);path(0,0);Q(-92,-10,-79,-91);stroke(peach,25);end();for(int j=0;j<5;j++){if(!odd&&j==2)continue;rr(-100+j*42,76,31,114,13,j==2?butter:peach,ink);}rr(-17,6,222,113,56,peach,ink);if(odd)for(int j=-1;j<=1;j+=2){push(83+j*28,-126,1,j*19);oval(0,0,20,76,peach,ink);oval(0,0,8,60,cream);end();}dot(85,-51,65,peach,ink);rr(145,-31,86,56,24,peach,ink);dot(178,-49,14,ink);dot(113,-67,7,ink);if(!odd){oval(37,-54,23,60,ink);tile(-103,-134,"DOG PARK",208,cream,59,30);}end();}
vector<double> starts={0,4.88,9.52,17.62,25.26,33.2,37.14,40.82,44.42,54.1,58.7,63.24,72.72,77.58,84.65,94.6,103.1,107.44,115.52,121.44,127.52,134.1,144.02,150.5,156.18,163.7,168.48,172.4,181.5,185.34,195.32,199.2,205.78,214},wipes={25.26,77.58,115.52,163.7};
void draw(int k,double t){switch(k){
case 0:{slide("A louder","debate","What’s driving it?",t);beam(932,366,.98,t);}break;
case 1:{slide("Blazing","speed","Look at three years",t,teal);speedF(t);}break;
case 2:{chat("2023  /  Instant answers","Solve this problem.","Here’s my first answer…",10.7,13.72);}break;
case 3:{slide("2026","Reasoning","Before the first word",t,grape);clockFace(929,367,1.15,T*1.4);progressT(930,566,392,e(t,7));}break;
case 4:{slide("Draw my dog.","2023","Count the legs.",t);dogF(true);}break;
case 5:{slide("Draw my dog.","2026","Readable signs",t,teal);dogF(false);}break;
case 6:{slide("Moving","pictures","Sound and dialogue",t,teal);beam(927,369,.95,t);}break;
case 7:{slide("Context","window","Working memory",t);scrolls(922,383,.85,t);}break;
case 8:{desk(grape);head("2023  /  A few pages at once");label(640,366,1040,250,16,sky);push(0,0);clip(126,248,1027,235);for(int j=0;j<9;j++){double x=236+j*200-800*e(49,4);page(x,356,.81,cream);dot(x,427,27,butter,ink,3);txt(to_string(j+1),x,427,31);}end();band("The beginning drops out.",50.38);}break;
case 9:{slide("A million","tokens","Some models by 2026",t,teal);for(int j=0;j<4;j++)bookT(814+j*70,370+10*sin(T+j),.97,"Vol. "+to_string(j+1),accents[j%3],j*5-8);}break;
case 10:{desk(teal);head("A whole series in view");for(int j=0;j<5;j++){enter(206+j*215,391,t+j*.35);bookT(0,0,.69,"Vol. "+to_string(j+1),accents[j%3],j-2);end();}}break;
case 11:{pairT("From advice to action","2023",{"Here are the steps."},"2026",{"I can do that."},64.6,69.55,"AI agents",71);}break;
case 12:{steps("With the right tools",{"Book a flight","Build code","Fix errors"},{t,74.4,75.6},t,teal);}break;
case 13:{raceF("Why the rush?",t,{"AI lab A","AI lab B","AI lab C"},"A race for the lead");}break;
case 14:{desk(grape);head("New models keep arriving");for(int j=0;j<4;j++){enter(224+277*j,365,t+1.8*j);motor(0,0,.49,t+1.8*j);end();}band("Each release pushes further.",91.72);}break;
case 15:{steps("What improves?",{"Capability","Speed","Cost to run"},{t,99,100.1},t);}break;
case 16:{slide("Today’s no","can change.","Try again later.",t,teal);dial(920,370,167,e(t,3.76));}break;
case 17:{listT("Why so fast?",{"Better training","More computing power","AI helps build AI"},{108.45,110,111.5});}break;
case 18:{slide("1   Better","training","Learning from data",t);net(921,359,.94,t);}break;
case 19:{desk(teal);head("Training data");row({"More examples","Higher quality"},344,t,1.2);band("A chance at more accurate results",124.47);}break;
case 20:{slide("2   More","compute","Physical infrastructure",t,grape);rackF(920,372,1,t);}break;
case 21:{desk(grape);head("Tens of thousands of chips");for(int j=0;j<6;j++){enter(168+j*189,366,t+j*.72);rackF(0,0,.405,t);end();}band("Billions invested in expansion",139.8);}break;
case 22:{slide("3   AI helps","build AI","Developers use AI",t,teal);motor(918,371,1,t);}break;
case 23:{steps("Building the next generation",{"Today’s model","Code with help","Next model"},{t,151.5,153.53},t,teal);}break;
case 24:{desk(dark);head("Read that again.",206);title("AI helps people build better AI.",640,359,63,cream,HEAVY,1150);line(446,418,446+225*e(159.5),418,butter,10);band("People still direct the work.",160.7);}break;
case 25:{desk(grape);head("Three targets");row({"RSI","AGI","ASI"},357,t+1,.8);band("What might come next?",166);}break;
case 26:{slide("RSI","Recursive","Self-improvement",t);motor(928,366,.97,t);}break;
case 27:{desk(indigo);head("Could AI improve itself?");row({"Model","Better model","Repeat"},340,t,1.53);linkTo(1008,262,404,90,176.5);band("Little or no human direction",178.1);}break;
case 28:{slide("AGI","Artificial general","intelligence",t,teal);net(915,374,.89,t);}break;
case 29:{statement("Human-level ability","across many kinds of work","No universal test for AGI",189,teal);}break;
case 30:{slide("ASI","Artificial","superintelligence",t,grape);bars(925,395,1.75,e(t,4));}break;
case 31:{statement("Beyond the best humans","in nearly every cognitive field","A theoretical target",201,grape);}break;
case 32:{desk(indigo);head("All three are targets");row({"RSI","AGI","ASI"},360,t,.41);band("No guarantees",210);}break;
case 33:{ending("AI keeps advancing.","Where does it stop?","Nobody knows for sure.",216.8);}break;
}}
