vector<double> starts={0,5.4,8.2,12.85,19.7,25.8,33.52,38.9,48.4,53,57.12,61.17,66.36,70.45,75.4,80.1,86.78,95,103.6,109,116.4,123.65,131.9,140.76,147.1,155.9,162.4,166.45,174.1,181.7,191.64,195.69,201.2,208.9,215.55,220.25};
vector<double> wipes={12.85,53,66.36,80.1,116.4,131.9,147.1,166.45,195.69,220.25};
void car(double x,double y,double s,bool truck,double u){
 push(x,y,s);oval(0,83,229,13,ink);
 C c=truck?peach:mint;
 path(-216,51);L(-216,-47);L(truck?-57:-189,-47);L(truck?-48:-161,-121);L(67,-121);L(132,-49);L(206,-38);L(222,15);L(214,51);paint(c,ink,7);
 path(22,-106);L(57,-106);L(107,-49);L(22,-49);paint(ocean,ink,5);
 path(7,-106);L(truck?-31:-147,-106);L(truck?-39:-168,-49);L(7,-49);paint(ocean,ink,5);
 if(!truck){line(-83,-105,-83,-48,mint,8);rr(-48,-128,207,12,5,ink);}else line(-205,-55,-67,-55,ink,10);
 line(-45,-43,-45,33,ink,4);line(15,-43,15,33,ink,4);line(37,-23,59,-23,ink,7);
 rr(196,-16,31,20,6,butter,ink,4);rr(-203,-11,21,33,4,coral,ink);rr(214,40,47,21,5,white,ink,4);
 for(int j:{-1,1}){push(137*j,47,1,u*230);dot(0,0,51,ink);dot(0,0,32,white,ink,4);
 for(int a=0;a<5;a++){push(0,0,1,a*72);line(0,0,0,25,ink,7);end();}dot(0,0,11,butter,ink,3);end();}end();}
#include "context.h"
void draw(int k,double t){
 switch(k){
 case 0:case 1:desk(teal);split("2 + 2","on your phone",k==1?"Same answer.":"",5.6);
 push(915,366,1,-6);label(0,0,314,441,28,ink);rr(0,-127,269,121,14,mint);
 txt(T<4?"2 + 2":"4",0,-127,71,ink,MONO);
 for(int j=0;j<9;j++){double x=j%3*88-88,y=j/3*83-7;rr(x,y,74,67,11,j==8?butter:white);txt(vector<string>{"1","2","3","4","5","6","0","+","="}[j],x,y,40,ink,HEAVY);}
 cursor(T<2?2:91,T<2?3:151+12*sin(6*T));end();break;
 case 2:wipeText("What happens","when you ask AI?",t,grape);break;
 
 case 9:case 10:case 11:desk(teal);head("Earlier in Nate’s chat");balloon(383+(1-e(53,.86))*405,302,571,"I love pickup trucks.",butter,40);
 if(k==9)glass(359+130*sin(T),466,.87);
 if(k==10)ring(381,305,299,76,t+.2);
 if(k==11){routeLine(401,374,252,91,t,.88);car(921-162*(1-e(t,1)),404,1.07,true,e(t,1));tag("Ford Raptor",922,569,31,peach);}break;
 case 12:wipeText("What can the model see","as it answers?",t,indigo);break;
 case 20:desk(ocean);split("1   Set your","preferences.","",t);paper(920,369,"Personalization",{"My interests","My experience","Answer format"},{117.4,119.9,121.4},530);break;
 case 22:desk(teal);split("2   Saved","memory","For future chats",136);folder(912,433,1.08,"Useful details",133.7,mint);break;
 case 23:desk(pine);head("Saved for a future chat");note(304,375,"I love","pickup trucks.",butter,-6,459);routeLine(589,358,91,0,142.85,.67);if(T>143.15){enter(941,386,143.15);car(0,0,1,true,e(143.15,.76));end();};break;
 case 24:case 25:desk(grape);folder(313,439,1.03,k==24?"3   Projects":"Summer job",t);
 paper(921,371,k==24?"Keep together":"Job search",k==24?vector<string>{"Instructions","Files","Related chats"}:vector<string>{"Résumé","Applications","Interview practice"},{t+.66,t+2.4,t+3.77},522);break;
 case 26:wipeText("Pick up","where you left off.",t);break;
 case 30:wipeText("Does AI have","what it needs?",t,teal);break;

 case 34:desk(ocean);split("Different task?","Fresh chat.","",t);phone(917,376,1.11,"+","New chat",216.85);break;
 default:ending("With the right context,","AI gives better answers.","Control the context, control the quality.",t);
 }
}
