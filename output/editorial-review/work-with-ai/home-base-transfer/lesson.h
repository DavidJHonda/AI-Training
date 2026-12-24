#include "fares.h"
vector<double> starts={0,5.2,13,20.93,25,31.3,35.5,39.6,46.8,52.9,61,68.27,71.2,78.9,83.8,90.5,95,102.8,108,113.2,120.9,125.1,132.4,139.7,142.6,149.5,156.8,160,164.8,169.2,173.6,178.7};
vector<double> wipes={20.93,46.8,68.27,90.5,108,125.1,149.5,178.7};
string apps[]={"ChatGPT","Claude","Gemini"};
void burger(double x,double y,double s,double p){
 push(x,y,s);oval(4,112,159,16,ink);
 rr(0,80,296,57,26,gold,ink,7);
 push(0,-39*p);rr(0,40,315,55,26,0x85412c,ink,6);
 for(int j=-6;j<=6;j++)rr(j*21,39,12,5,2,0x552a28);
 end();push(0,-78*p);path(-149,1);L(151,1);L(70,57);L(15,29);L(-77,51);paint(butter,ink,5);end();
 push(0,-104*p);rr(0,-4,288,30,13,coral,ink);
 path(-148,-36);L(143,-36);for(int j=5;j>=-5;j--)Q(j*28+12,15,j*28-14,-21);paint(0x77c163,ink,5);end();
 push(0,-153*p);path(-152,-42);B(-151,-174,151,-174,152,-42);Q(150,-28,131,-28);L(-133,-28);Q(-148,-28,-152,-42);paint(gold,ink,7);
 for(int j=-3;j<=3;j++)oval(31*j,-94+14*cos(j*3),7,3,cream);end();end();}
void trio(double t,int sel,bool skip=false){
 for(int j=0;j<3;j++){double u=skip?t-.7:t+vector<double>{0,4.4,6.13}[j];if(T<u)continue;double x=267+j*372;enter(x,365,u,j*3-3,sel==j?1.06:1);
 label(0,0,307,277,22,accents[j]);txt(apps[j],0,-34,46,ink,HEAVY);txt(vector<string>{"OpenAI","Anthropic","Google"}[j],0,49,33,ink,BOOK);end();}
}
void draw(int k,double t){
 int i=k<15?0:k<18?1:2;C c=i==0?teal:i==1?brick:ocean;
 switch(k){
 case 0:desk(grape);split("Which app","do I open?","",t);phone(923,366,1.13,"?",T<2.4?"Choose":"Tap to start",T<2.4?0:2.4);cursor(1064-104*e(.73,2.7),555-65*e(.7,3));break;
 case 1:case 2:case 11:case 21:case 22:desk(indigo);head(k==1||k==11?"The big three":k==2?"What can they do?":k==21?"Different strengths":"Plenty of overlap");
 trio(t,k==2||k==21?int(T-t)%3:-1,k!=1);
 if(k==2)chips({"Chat","Code","Answer"},{13,14.2,15},582);
 if(k==21)reveal("Ask • Write • Plan",640,583,620,128.9);
 if(k==22)reveal("No single best app",640,582,629,136.6,mint);break;
 case 3:desk(brick,1);split("Think of a","burger place.","",t);burger(937,377,1.36,0);break;
 case 4:case 5:desk(teal);head(k==4?"Same ingredients":"Different experiences");for(int j=0;j<2;j++){
 double x=339+602*j;burger(x,446,.92,k==4?0.60*e(t,.95)*(1-e(29.1,1.44)):0);tag(j?"McDonald’s":"In-N-Out",x,589,32,j?mint:butter,j?2:-2);}break;
 case 6:desk(brick);split("Small menu","Made fresh","",t);burger(936,465,1.15,1-e(t+.38,2.7));break;
 case 7:desk(ocean);head("Built for speed and scale");for(int j=0;j<4;j++){double x=199+294*j;enter(x,378,t+j*.7);burger(0,0,.81,0);end();}reveal("Same order, different cities",640,566,764,42.9);break;
 case 8:desk(indigo);split("Underneath","each app","Trained on patterns",49.25);cog(830,325,1.5,mint,T*28);cog(1014,423,1.4,butter,-T*28);break;
 case 9:steps("Design choices",{"Training","Features","Uncertainty"},{53,56.7,58.5},t,teal);break;

 case 12:case 15:case 18:desk(c);split(apps[i],vector<string>{"Anything box","Thinking partner","Built into Google"}[i],"",t);
 if(i==0)folder(933,405,1.08,"Everyday tasks",t+.68);
 if(i==1){for(int j=0;j<3;j++){page(875+j*66,345,1.52,white,-14+j*14);}glass(960+77*sin(T),382+49*cos(T),1.05);}
 if(i==2){globe(919,358,1.49);for(int j=-1;j<=1;j++){enter(921+j*128,486,t+2+j*.46);page(0,0,.76,accents[j+1],8*j);end();}}break;
 case 13:case 16:case 19:desk(c);monitor(333,353,1.02,apps[i],vector<string>{"Art night","A hard problem","Group project"}[i],t);if(i==0)paper(922,364,"Plan an event",{"Ask for ideas","Make a flyer","Write invitations"},{79,80.7,82},497);
 if(i==1)paper(922,364,"Work it through",{"Break it down","Test assumptions","Check risks"},{95,97.2,99.6},497);
 if(i==2)paper(922,364,"Connected tools",{"Find the email","Open the draft","Plan a meeting"},{113.2,115.4,117.4},497);break;
 case 14:case 17:case 20:desk(c);tag(vector<string>{"OpenAI","Anthropic","Google"}[i],640,177,32);push(640,368,1+.04*e(t,5),-2);
 title(vector<string>{"How do we put capable AI","How do we build powerful AI","How do we put AI inside"}[i],0,-44,73,cream,HEAVY,1110);
 if(T>t+1.3)title(vector<string>{"in everyone’s hands?","we can actually trust?","the tools people already use?"}[i],0,60,70,butter,SERIF,1090);end();break;
 case 23:desk(pine);split("Best today?","Next week?","",t);clockFace(930,370,1.32,5+e(t,2.6)*4);break;
 case 24:desk(brick);split("Claude","Age limit","Know your options",146);phone(925,377,1.12,"18+","Claude",143);break;
 case 25:case 26:{
 desk(teal);split("Our course","home base","",149.5);
 push(917,369,1.12,-3);
 label(0,0,446,325,23,cream,6,9);rr(0,-4,408,286,10,dark,ink);
 push(0,-50,pop(149.85,.52));
 path(-51,0);L(-51,50);L(51,50);L(51,0);L(0,-46);paint(mint,ink,4);
 path(-68,7);L(0,-55);L(68,7);stroke(butter,13);rect(-12,15,24,36,dark);end();
 writeIn("ChatGPT",0,71,56,325,150.36,.52,cream,HEAVY);end();break;}
 case 27:case 28:desk(teal);head("How much is Saturday’s train to Lake City?",169,51);
 for(int j=0;j<2;j++){
  double x=339+602*j, at=160.85+2.15*j;
  monitor(x,365,.98,j?"Second app":"Home base",T<at?"...":"$42",T<at?159.94+j*1.3:at);
 }
 if(k==28)reveal("One way or round trip?",941,550,546,165.44,mint,-2,34);
 break;
 case 29:case 30:fareCheck();break;
 default:{
 bg(dark,2);push(640,335,1+.034*e(t,4),-2);
 title("The skills",0,-64,88,cream,HEAVY,1120);
 title("transfer.",0,53,96,butter,SERIF,1120);end();
 reveal("The app is just where you practice them.",640,535,1022,t+1.51,mint,-1,42);break;}
 }
}
