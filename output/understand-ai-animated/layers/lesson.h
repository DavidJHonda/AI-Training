#include "context.h"
void stack6(double t,int n){
 push(918,519);for(int j=0;j<n;j++){double u=t+j*.29;if(T<u)continue;enter(0,-295.*j/n,u);
 path(-192,0);L(-70,-68);L(192,-32);L(70,36);paint(accents[j%6],ink,5);line(-116,-5,67,19,ink,4);end();}end();}
void stages6(int j,double t){
 desk(indigo);head("Follow the numbers for “it”");tile(294,309,"cat",240,mint);tile(980,309,"it",240,butter);
 if(j>0)linkTo(985,299,375,48,t+.86,butter,4+j*2);
 field(638,510,957,Words{"Start","Layer 1","Layer 2","Result"}[j],Words{"0.12       −0.34","0.18       −0.22","0.25       −0.09","0.41         0.06"}[j],t+.29,accents[j]);
 txt("Two values shown from a longer vector",640,611,31,cream,BOLD);if(j>0)dot(985-686*e(t+2.6,1.4),375+48*sin(pi*e(t+2.6,1.4)),10,coral);}
vector<double> starts={0,4.31,12.7,19.47,30.8,35.5,38.62,45.6,50.12,58.6,65.75,72.98,77,82.69,91.2,96.77,102.55,109.07,114.2,119.5,125,129.51,134.27,139.35,148.1,158,162.4,165.5},wipes={30.8,77,129.51,158};
void draw(int k,double t){switch(k){
case 0:{slide("Ever had to","read it twice?","English class",t);bound(930,393,1.23,mint,"ENGLISH",-7);}break;
case 1:{desk(teal);head("Try this sentence");label(635,353,1123,170,15,cream);writeIn("The horse raced past the barn fell.",635,353,58,1050,5.45,5.3,ink,SERIF);band("Did that make sense?",10.15);}break;
case 2:{desk(grape);head("Is a word missing?");row({"The horse","raced","past the barn","fell."},354,t,.42,3);ring(1060,354,148,78,14.63);linkTo(1060,221,451,52,16.9);band("Read it again",17.35);}break;
case 3:{desk(ocean);head("What fell?");tile(636,363,"fell",267,butter);reveal("barn?",265,362,288,20.1,peach);reveal("horse?",1015,362,288,21.77,mint);linkTo(620,262,280,-59,24);linkTo(659,1016,443,59,25.73);if(T>27.5)strike(265,362,243,28.3);band("Test each possibility",24.5);}break;
case 4:{desk(pine);head("The missing idea");tile(191,351,"The horse",240,butter,129,38);tile(703,351,"that someone raced past the barn",744,mint,129,39);tile(1160,351,"fell.",135,lav,129,39);linkTo(1160,191,439,68,33.6);band("The horse fell.",34.43,mint);}break;
case 5:{desk(indigo);head("What does each verb do?");field(641,308,1031,"raced","describes which horse",35.6);field(641,475,1031,"fell","says what the horse did",36.76,mint);}break;
case 6:{slide("Another pass,","a clearer idea","Meaning builds up",41.4);stack6(t,6);}break;
case 7:{slide("AI also makes","repeated updates","It works with numbers",t,teal);nums(929,357,47.7);}break;
case 8:{slide("A stack","of layers","Neural network",54.12);stack6(51.7,11);}break;
case 9:{desk(pine);head("Numbers in, updated numbers out");tile(209,378,"0.42",243,cream);net(635,379,.91,t);reveal("0.19",1062,378,247,60.6,butter);band("Many layers in between",62.7);}break;
case 10:{desk(indigo);head("Inside each layer");row({"Attention","Transformation"},301,66.43,1.63);nums(640,454,69.5,2);band("Each step updates the numbers",70.8);}break;
case 11:{desk(ocean);head("The output becomes the next input");row({"0.42","0.51","0.27","0.19"},349,t,.78);for(int i=0;i<3;i++)linkTo(220+280*i,500+280*i,419,43,t+i*.79);band("One example value",74.7);}break;
case 12:{slide("Follow one","little word","What does it mean?",t);reveal("it",934,358,355,78.9,butter,3,119);}break;
case 13:{sentence(82.69,2);band("Cat?   Mat?   Rainstorm?",88.45,mint,608);}break;
case 14:{stages6(0,t);}break;
case 15:{stages6(1,t);}break;
case 16:{stages6(2,t);}break;
case 17:{slide("Keep going","past layer 2","Repeat both operations",t,teal);stack6(t,12);}break;
case 18:{desk(ocean);head("Each layer builds on the last");row({"Layer 1","Layer 2","Layer 3","…"},304,t,.83);for(int i=0;i<4;i++)nums(220+280*i,475,t+1.1*i,i,.52);}break;
case 19:{stages6(3,t);}break;
case 20:{sentence(123,1,125.42);band("“It” carries information about “cat”",127.1,mint,610);}break;
case 21:{slide("How many","layers?","Designs vary",t);stack6(129.85,12);}break;
case 22:{desk(teal);head("Some published designs");for(int i=0;i<100;i++){if(T<t+i*.039)continue;int a=i%20,b=i/20;rr(146+a*52,270+b*52,42,38,6,accents[b],ink,3);}band("Dozens • Sometimes over 100",136.25);}break;
case 23:{desk(grape);head("How much work does it take?");note(632,335,"The horse raced past the barn fell.","A few reads",cream,1,880);chips({"Sarcasm","Plot twists","Reasoning"},{143,144.1,145.3});}break;
case 24:{slide("More layers,","more steps","Why stop there?",153);net(929,362,1.01,t);}break;
case 25:{desk(ink);head("Every layer has a cost");clockFace(351,371,.92,T*.42);cog(925,365,1.52,mint,T*23);chips({"Time","Computing power"},{159.7,160.55});}break;
case 26:{desk(ocean);head("Is the benefit worth the cost?");row({"Improvement","Time and compute"},362,t,.77);linkTo(355,923,462,72,163.8);}break;
case 27:{ending("Meaning builds up","layer by layer.","Attention + transformation",166.22);}break;
}}
