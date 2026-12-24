#include "hanoi.h"
const C plumink=0x292038,ochreTint=0xf6d38e,redhot=0xc23826,bone=0xffefd2,metal=0x5684a6;
void serial(int n,string title,C back=paper){
 bg(back);for(int j=0;j<170;j++)dot(1280*jitter(300+j),82+630*jitter(j),.9,j%2?0xc49a68:0xc2ae92);
 rr(127,137,165,59,10,plumink);txt(to_string(n)+" / 7",127,137,29,bone,MONO);
 lt(title,238,137,37,plumink,BOOK,713);txt("FALSE CLAIM",1224,137,21,warn,MONO,220,1);line(46,186,1235,186,plumink,3);}
void stripe(double y){
 rect(0,y,1281,750-y,ochreTint);line(0,y,1281,y,plumink,6);for(int j=-2;j<13;j++)line(125*j,y+8,125*j-81,729,0xb6805e,2);}
void arcade(double x,double y,double s=1){
 push(x,y,s);dot(0,0,41,gold,plumink,5);dot(0,-3,32,butter,0xae6027,4);txt("1",0,-3,39,plumink,FAT);end();}
void tin(double x,double y,double s,bool haul){
 push(x,y,s,haul?9:0);double p=sin(T*14);
 for(int k:{-1,1}){line(19*k,-39,k*(26+14*p),-8,plumink,12);rr(k*(26+14*p)+5,-9,36,16,8,metal,plumink,4);}
 rr(0,-65,82,70,11,metal,plumink);rr(0,-64,53,39,5,bone,plumink,3);for(int j=0;j<3;j++)line(-14,-74+j*10,14,-74+j*10,plumink,4);
 line(0,-120,0,-176,plumink,5);dot(0,-177,8,redhot,plumink,3);rr(0,-123,119,67,17,sky,plumink,5);rr(12,-126,92,35,16,plumink);dot(7,-128,8,butter);dot(39,-128,8,butter);
 line(39,-70,79,-94,plumink,11);dot(81,-96,13,metal,plumink,5);if(haul){line(-39,-70,-83,-74,plumink,12);dot(-85,-74,15,metal,plumink,4);}
 end();}
void factory(){
 serial(1,"The economics of a token");stripe(581);rr(1111,417,221,426,34,redhot,plumink,8);
 rr(1111,390,107,251,22,ochreTint,plumink,5);rr(1111,390,33,194,15,plumink);txt("ANSWER",1111,564,28,white,MONO);
 if(T<8.85){double s=1-.4*e(6,2);push(608,385,s*3,10*sin(T*2));arcade(0,0);end();return;}
 if(T<31){double p=e(9,4);double x=203+566*p;tin(x,601,1.4,false);double a=T>24?0:e(13.5,1.95);arcade(mix(x+116,1111,a),448-a*58-126*sin(a*pi),1-.98*e(15.49,.7)*(T<24));
 if(T>15.77&&T<24)tag("RECEIPT PRINTED",484,336,32,mint,-8);return;}
 double p=e(31,6.5),x=390+p*505;tin(x,627,1.09,true);line(x-81,538,x-225,448,plumink,9);
 push(x-368,576+2*sin(12*T),.91,-3);
 path(-173,-166);L(178,-166);L(138,36);L(-132,36);paint(metal,plumink,7);
 for(int j=0;j<5;j++)for(int k=-3;k<=3;k++){if(abs(k)+j>5)continue;arcade(k*46+7*sin(j*5),-178-37*j+7*cos(k),.65);}
 rr(0,-161,364,36,9,sky,plumink);txt("LONG QUESTION",0,-61,28,bone,MONO);
 for(int k:{-1,1})dot(k*109,44,26,plumink,plumink);end();}
void race(){
 serial(2,"Training day",0xe0eedb);for(int j=0;j<9;j++){int x=81+j*143;rr(x,335,124,243,8,deep2,ink,5);
 for(int k=0;k<6;k++){rr(x,239+37*k,108,29,4,metal,ink,3);dot(x+38,238+37*k,5,jitter(j+k+int(T))>.5?mint:gold);}}
 rect(0,457,1280,310,0xbd503b);for(int j=0;j<4;j++)line(0,475+j*72,1280,475+j*72,bone,5);
 double u=T-53,x=T<66?fmod((u+2)*260,1450.)-94:158+512*e(66.4,5);double r=e(71.1,1.62),p=sin(T*13)*(1-r);
 oval(x,608,155,17,0x8e322a);push(x,603-64*r,.96,87*r);for(int j:{-1,1}){
 line(j*39,-76,76*j*p,-18-16*j*p,ink,20);rr(76*j*p+20,-17-16*j*p,86,32,12,cream,ink);
 line(j*70,-168,137*j,-145+45*j*p,ink,17);dot(137*j,-145+45*j*p,19,cream,ink);}
 rr(0,-185,168,240,10,muted,ink,7);for(int j=0;j<6;j++){rr(0,-274+36*j,143,26,4,deep,ink,2);dot(54,-274+36*j,6,r>.6?coral:mint);}
 rr(0,-188,123,54,4,bone,ink,4);txt("GPU",0,-188,37,ink,MONO);end();
 if(T>72.2){show(72.2);tag("OUTPUT   0",436,342,29,butter,-6);for(int j=0;j<3;j++)txt("Z",1027+j*49,422-j*46+sin(T*3)*13,33+12*j,bone,FAT);end();}}
void winter(){
 serial(3,"Why the model has layers",0xe0f1f6);stripe(618);
 for(int k=0;k<38;k++){double x=25+1260*jitter(k),y=201+fmod(460*jitter(k+84)+T*50,385);line(x-5,y,x+5,y,metal,3);line(x,y-5,x,y+5,metal,3);}
 push(643+(1-e(99,3))*5*sin(T*38),470,1);rr(0,87,84,125,10,navy);rr(0,145,294,32,15,metal,ink);
 rr(0,-70,475,288,31,muted,ink,7);rr(0,-78,422,221,16,deep,ink,6);txt("AI",0,-87,87,aqua,MONO);
 for(int j=0;j<6;j++){double t=98.8+3.72*j;if(T<t)break;push(0,55+(-28*j)-(1-ramp(t,1.1))*623,.73+.12*j,j%2?3:-3);
 C col=vector<C>{gold,teal,berry,blue,redhot,grape}[j];
 for(int k:{-1,1}){push(k*211,48,1,-19*k);rr(0,0,115,302,51,col,ink,7);rr(0,123,120,47,7,cream,ink,4);end();}
 rr(0,48,408,330,61,col,ink,7);for(int k=0;k<4;k++)line(-195,-12+53*k,195,-12+53*k,ink,3);
 line(0,-97,0,210,cream,9);rr(0,-96,375,92,44,cream,ink,6);for(int k=-7;k<8;k++)line(k*22,-123,k*22,-69,ochreTint,8);
 end();}
 end();if(T>109)tag(T<118?"LAYER   100":"ONE ENORMOUS PARKA",286,269,26,butter,-6);}
void thoughts(){
 serial(4,"How did it know?",0xfbe1e5);double loud=e(161.8,1.95);
 for(int i=0;i<5;i++){double a=fmod(i*.2+T*.39,1.);push();alpha(1-a);
 path(446+a*497,289-a*60);Q(542+a*487,427,446+a*497,564+a*60);stroke(berry,6+10*loud);end();}
 for(auto a:vector<vector<int>>{{153,415,93},{244,345,113},{343,414,102},{249,471,101},{139,564,27},{83,615,14}})dot(a[0],a[1],a[2],white);
 string s=T<161.95?"pizza":"PIZZA!";
 txt(s,245,404,48+38*loud,redhot,HEAVY,338);
 push(1064,431,1,5*sin(T*14)*loud);phoneFrame(0,0,249,416,navy);txt(T<149?"...":T<163?"Taxes?":"Pizza.",0,-8,39,cream);end();}
void pastry(){
 serial(5,"A name change",0xffedba);stripe(571);oval(456,578,331,49,white,plumink,5);
 path(152,442);L(742,442);L(673,574);L(224,574);paint(0xa2522a,ink,6);
 oval(445,453,298,79,gold,ink,6);oval(445,443,271,65,butter,ink,3);
 for(int k=0;k<8;k++){double x=208+k*67,y=438+29*sin(k*4);path(x-43,y);Q(x-53,y-44,x-7,y-57);Q(x+22,y-68,x-5,y-99);Q(x+98,y-13,x+36,y);paint(white,plumink,3);}
 if(T>=175&&T<182){enter(984,403,175,-10);rr(0,0,360,132,46,bone,ink);txt("Ice cream?",0,0,46,plumink,BOOK);end();}
 double p=e(181.85,.85);push(514,279,1,-5);rr(0,0,452,99,12,white,plumink,5);txt("Lemon Pie",0,0,52,plumink,FAT);
 if(p>0)line(-178,-6,-178+p*360,11,redhot,11);end();show(182.2);tag("GEMINI",954,390,50,mint,6);end();}
void volumeUp(){
 serial(6,"The volume problem",0xd6f2e9);stripe(618);double p=e(203,3.4);
 rr(899,578,148,91,17,grey,ink);rr(899,613,377,36,11,muted,ink);rr(899,394,581,340,29,metal,ink,8);rr(899,389,501,266,21,deep,ink);
 txt(p<.7?"YellGPT":"ChatGPT",900,369,63,p<.7?butter:aqua,MONO,451);
 txt(p<.7?"SPEAK UP":"Typing…",900,467,31,white,MONO);
 push(265,432+p*488,1,-13+sin(T*19)*2);rr(-57,86,50,128,9,ochreTint,ink);rr(-96,3,91,104,15,redhot,ink,6);
 path(-51,-45);L(136,-142);L(136,144);L(-51,45);paint(white,ink,7);oval(134,0,39,142,redhot,ink,7);
 for(int k=-1;k<=1;k++)line(206,k*38,257+30*sin(T*24),k*69,berry,10);end();
 if(p>.65){show(205.4);rr(304,395,407,123,40,white,ink);txt("Hi.",304,395,52,navy,BOOK);end();}}
void sauce(){
 if(T>259.12){bg(deep);mid("Back to the Layers quiz.",295,65,bone,BOOK);mid("Can you correct all seven claims?",446,45,butter);return;}
 serial(7,"Claude’s architecture",0xffe7ca);rr(642,435,699,405,39,teal,plumink,6);
 for(int k=0;k<8;k++){double y=272+44*k;path(327,y);for(int j=0;j<8;j++){double x=328+78*j;B(x+29,y-54,x+46,y+49,x+78,y);}stroke(butter,10);for(int j:{325,953})dot(j,y,12,gold,plumink,3);}
 rr(640,438,372,139,18,plumink,bone,6);txt("Claude-A-Roni",640,438,39,bone,FAT,332);
 if(T>246.92){double p=e(247,1.1);for(int k=0;k<18;k++){
 double x=317+38*k;double h=(370+133*jitter(k))*e(246.93+.3*jitter(k),.83);
 rr(x,220+h/2,50,h,24,redhot);if(h>50)dot(x,220+h-17,20,redhot);}
 for(int j=0;j<44;j++)if(p>.4)dot(339+jitter(j)*601,246+295*jitter(j+11)*p,3+j%7,j%2?0x9d2913:0xf2763d);
 if(T>247.7)tag("MORE SAUCE",640,436,43,butter,-7);}}
void comedy(){
 if(T<2.8){bg(plumink);mid("Seven completely false",318,71,bone,BOOK);mid("explanations of AI.",431,79,butter,BOOK);return;}
 if(T<50)factory();else if(T<87)race();else if(T<126)winter();else if(T<166)thoughts();else if(T<188)pastry();else if(T<212.27)volumeUp();else sauce();}

void plate(int id,double t,double d,double scale=1.03){
 bg(0xfaf2dd);double p=e(t,d),s=scale+.058*p;
 photo("history"+to_string(id),627+22*p,400,1280*s,720*s);}
void reportLine(string s){rr(640,643,1164,92,8,0xfff0d2,0x60422e,3);txt(s,640,643,32,0x40271c,BOOK,1124);}
void countGoal(){
 bg(0xf6ecd4);line(640,196,640,540,0xa17b50,2);line(74,195,1206,195,0x60422e,3);
 txt("What they counted",346,150,42,0x533221,BOOK);txt("What they wanted",935,150,42,0x533221,BOOK);
 for(int j=0;j<20;j++) {double s=e(219.5+.14*j,.36);if(s>0)tailIcon(141+93*(j%5),252+53*(j/5),.72*s,0xa55e36);}
 for(int j=0;j<4;j++)rat(783+(j%2)*231,281+111*(j/2),1.35,j,true);
 txt("Tails turned in",336,503,36,berry);txt("Fewer living rats",941,503,36,jade);
 if(T<235){show(222.98);mid("Once people were paid for tails, the count could no longer",594,33,navy,BOLD);mid("tell officials how many rats were gone.",647,33,navy,BOLD);end();}
 else{mid("Goodhart’s law",585,44,warn,BOOK);show(237.68);mid("When a measure becomes a target, it ceases to be a good measure.",652,32,navy,BOLD);end();}}
void historyStory(){
 if(T<9){plate(3,0,8);return;}
 if(T<46.5){street(e(16.4,6),e(25,15),0);pill("HANOI    /    1902",214,146,339,0x543727,bone,22);
 if(T>22)reportLine(T<34?"The new sewers gave rats shelter and a way across town.":"Above, a busy street. Below, a growing rat population.");return;}
 if(T<68){plate(61,56,11,1.01);reportLine("The city offered a bounty for each dead rat.");return;}
 if(T<87){bg(0xffefd1);mid("The exchange",162,50,0x63422b,BOOK);
 for(int k=0;k<2;k++){int x=233+814*k;rr(x,359,277,217,8,0xf0d19c,0x8c633c,3);txt(k?"TOWN HALL":"RESIDENT",x,297,29,0x60331a,MONO);}
 double a=e(75.85,1.69),b=e(77.67,1.82);tailIcon(233+814*a,390-sin(pi*a)*70,1.72);
 if(T>77.6)coin(1047-814*b,390+sin(pi*b)*86,1.55);
 for(int j=0;j<14;j++)if(T>79.8+.22*j)tailIcon(163+73*j,536,.52);
 reportLine(T<77.36?"A tail stood in for a dead rat.":"One tail in. One coin out.");return;}
 if(T<100){plate(91,87,12,1.09);reportLine("The officials took the rising count as a sign of success.");return;}
 if(T<123){plate(116,110,10,1.12);if(T>116)reportLine("The rats were alive. Their tails were missing.");return;}
 if(T<150){street(1,.86,.75);reportLine(T<132?"A rat can survive and reproduce without a tail.":"People could collect the bounty and release the rat.");return;}
 if(T<179.57){if(T<173.3)plate(166,166.7,7,1.11);else plate(178,173.3,5.7,1.08);if(T>173.8)reportLine("Some people began breeding rats.");return;}
 if(T<189){bg(0xfaf0d4);mid("A bounty becomes a business",154,43,0x603121,BOOK);
 for(int k:{-1,1})rat(633+k*105,271,1.38,k+1,false);
 for(int j=0;j<6;j++){double x=182+181*j;double t=183.65+j*.34;show(t);line(631,320,x,407,0xbb9b74,2);rat(x,437,.93,j,true);end();if(T>186+.22*j)coin(x,548,.75);}
 mid("Each new rat could mean another payment.",645,34);return;}
 if(T<219){plate(207,205,13);reportLine(T<215?"Paying for tails gave people a reason to raise more rats.":"Inspectors found the breeding farms.");return;}
 if(T<241.82){countGoal();return;}
 if(T<255.1){street(1,1,e(241.64,11));pill("HANOI    /    1902",214,146,339,0x543727,bone,22);
 reportLine("More tails came in. Living rats still moved below the street.");return;}
 bg(deep,2,muted);mid("A QUESTION FOR YOUR CLASS",151,25,aqua,MONO);
 mid("If students spend twice as much time",238,46,white,BOOK);
 mid("with an AI tutor, does that mean",315,46,white,BOOK);
 mid("they’ve learned twice as much?",391,46,white,BOOK);
 rr(495,467,238,25,9,mint);rr(614,512,476,25,9,sky);lt("20 min",630,467,23,mint,MONO);lt("40 min",868,512,23,sky,MONO);
 show(263.73);mid("What can they solve on their own?",602,47,butter);end();}
void revision(int i){if(i==52)comedy();else historyStory();}

