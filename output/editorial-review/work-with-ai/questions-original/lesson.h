vector<double> starts={0,8,14.8,19,23,28.3,31.5,36.4,40.58,44.5,50.5,57.2,63.2,70.3,81.9,85.42,90.1,97.97,104.5,111.38,118.6,124.5,132.75,143.12,148.6,152.23,159.8,168,174.4,181.8,186.34,196,203,212.65};
vector<double> wipes={19,31.5,44.5,57.2,85.42,111.38,132.75,148.6,168,181.8,203,212.65};
void ball(double x,double y,double s,double a){
 push(x,y,s,a);dot(0,0,114,0xff803e,ink,7);line(-113,0,113,0,ink,7);line(0,-113,0,113,ink,7);
 for(int j:{-1,1}){path(-85,j*76);Q(0,19*j,85,j*76);stroke(ink,6);}end();}
void columns(double x,double y,double s){
 push(x,y,s);for(int i=-1;i<=1;i++){rr(137*i,8,74,210,4,cream,ink,6);for(int j=-1;j<=1;j++)line(137*i+18*j,-80,137*i+18*j,99,peach,6);
 for(int j:{-1,1})rr(137*i,108*j,102,26,6,white,ink);}
 rr(0,133,438,30,5,peach,ink);path(-228,-122);L(0,-217);L(228,-122);paint(cream,ink,7);dot(0,-159,15,butter,ink);end();}
void searchbox(double t,int k){
 desk(teal);window(637,365,1043,462,"Search");
 for(int j=0;j<12;j++){if(k==7||T>t+j*.22)rr(187+j*82,230,74,42,7,j==5?butter:lav,ink,3);}
 for(int j=0;j<3;j++){
 double y=319+94*j;line(211,y,780-j*84,y,blue,13);line(211,y+31,874-j*77,y+31,smoke,9);
 if(k==7&&T>t+1+j*.81){if(j==1)tick(971,y,1.48);else cross(971,y);}}
 if(k==7)cursor(878,316+93*e(t+1,.61));}
void draw(int k,double t){
 switch(k){
 case 0:desk(indigo);split("Useful","answers?","What would you ask?",3.8);
 monitor(927,351,1,"AI",T<4.25?"Ask me...":"Where do I start?",T<4.25?0:4.25);break;
 case 1:case 2:case 11:case 12:case 13:desk(pine);
 head(k<10?"Where does the time go?":"Where does your effort go?");
 {double p=k<10?e(12,5):e(57.8,3.8);double w=770-665*p;
 field(640,299,987,"Find","Get an answer",t-1,lav);rr(640,381,974,28,10,white,ink,4);
 rr(154+w/2,381,w,27,9,lav,ink,3);rr(154+w+(971-w)/2,381,971-w,27,9,butter,ink,3);
 field(640,477,987,"Frame",k<10?"Ask a better question":"Ask and judge the result",k<10?11.2:60.1);
 if(k==12)ring(716,297,173,39,64);if(k==13)reveal("Does this solve my problem?",640,587,785,75.45,mint,-1,35);}break;
 case 3:case 16:desk(ocean);split(k==3?"A trip to":"Socrates",k==3?"the library":"kept asking.",k==3?"":"What are we assuming?",94.1);columns(930,405,1+.055*e(t,4));break;
 case 4:desk(grape);for(int j=0;j<4;j++){enter(237+131*j,368,t+j*.39-.4,-5+j*2);bound(0,0,.86,accents[j],to_string(801+j));end();}
 page(970,386,2.31,white,6,e(25,2.5));pencil(898+134*fmod(T,1.),260+211*e(25,2.3),1,24);break;
 case 5:case 8:case 18:desk(brick);split(k==18?"One hour.":"Time spent",k==5?"Half a day":k==8?"An hour or two":"55 minutes",k==18?"Find the right question.":"",108.7);
 clockFace(933,361,1.39,9+e(t,3)*(k==5?5:k==8?1.65:55./60));break;
 case 6:case 7:searchbox(k==6?t:36.4,k);if(k==7){reveal("Which sites can I trust?",642,548,667,36.65);}break;
 case 9:desk(blue);split("Now with AI","Seconds","",t);phone(929,378,1.15,T<47?"?":"AI",T<47?"Ask":"An answer",T<47?44.5:47);break;
 case 10:steps("Time to an answer",{"Half a day","One hour","Seconds"},{50.5,51.8,52.7},t,grape);break;
 case 14:wipeText("Answers got cheap.","Questions didn’t.",81.9);break;
 case 15:desk(brick);split("An old","skill","",t);bound(877,384,1.22,lav,"Questions",-7);title("?",1087,321,172,butter,SERIF);break;
 case 17:desk(teal);split("Start with a","testable question","What changes the result?",101.53);lab(929,374,1.4,t);break;
 case 19:desk(indigo);split("What makes","it strong?","Four qualities",114.3);tiles(937,369,1.13,t);break;
 }
}
#include "qualities.h"
