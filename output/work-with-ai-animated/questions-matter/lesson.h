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
 {double p=k<10?e(12,5):e(68.8,5.1);double w=770-665*p;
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
 case 20:case 27:desk(ocean);head("A better question");for(int j=0;j<2;j++){double u=t+.41+j*1.4;
 enter(345+j*587,394,u,(j?3:-3));note(0,0,k==20?(j?"Specific":"Open-minded"):(j?"Open-ended":"On target"),k==20?(j?"Give details":"Stay curious"):(j?"Invite ideas":"Find the need"),accents[j+(k==20?0:2)],0,489);end();}break;
 case 21:desk(brick);split("Open-minded","or leading?","",t);note(919,359,"My answer","Prove it.",peach,-6,458);stamp("BIASED",962,463,128.57);break;
 case 22:compare("Homework and learning","Homework doesn’t help. Prove it.","What does the research actually say?",t,138.93,"Stay open to evidence.",140.7);break;
 case 23:desk(ocean);split("Specific","What details?","",t);paper(928,363,"The situation",{"What do I do?","Where do I struggle?","What would help?"},{143.8,145.6,147},535);break;
 case 24:case 25:desk(pine,1);head(k==24?"How do I get better at sports?":"Basketball practice",148,57);line(52,583,560,583,white,7);
 {double h=abs(sin(3.35*T));ball(299+100*sin(T),480-165*h,.88,T*109);}
 if(k==25){paper(902,430,"Point guard",{"Lose the ball","Under pressure","What drills help?"},{155.6,156.96,158},541); }break;
 case 26:desk(grape);head("Better details. Open mind.");note(331,369,"Generic advice","Practice more.",peach,3,451);strike(327,402,326,t+2);note(940,369,"Targeted help","Pressure drills",mint,-3,460);ring(937,407,185,49,t+4);break;
 case 28:desk(indigo);split("On target","Which problem?","",t);for(int j=0;j<4;j++)dot(916,366,175-44*j,j%2==0?coral:cream,ink,4);routeLine(1146,173,-226,190,t+1,1,ink);break;
 case 29:desk(brick);split("Which energy","drink works?","",t);for(int j=0;j<3;j++){enter(779+j*148,379,t+.35*j,-7+7*j);rr(0,0,122,265,22,accents[j],ink,6);rr(0,-127,113,19,9,white,ink);txt("?",0,0,86,ink,HEAVY);end();}break;
 case 30:desk(teal);clockFace(322,365,1.32,7.7+.43*e(t,6));tag("FIRST PERIOD",322,565,26);
 paper(903,374,"Still falling asleep",{"Even in a good class","Why am I tired?","What can I change?"},{189.7,192.28,194},556);break;
 case 31:desk(ocean);split("Open-ended","Leave room.","",t);note(945,346,"Yes or no?","",peach,4,432);strike(952,345,313,t+3.3);reveal("Tell me why.",944,512,401,200.5,mint);break;
 case 32:compare("Join the debate team?","Should I join?","What would it add to my week?",t,206.36,"What would I give up?",209.65,indigo);break;
 default:ending("Answers got cheap.","Questions didn’t.","Ask the next better question.",t);
 }
}
