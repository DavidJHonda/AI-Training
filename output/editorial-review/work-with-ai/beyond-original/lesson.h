vector<double> starts={0,4,8.7,13.25,18.1,22.7,26.6,31.5,34.8,40.1,45.5,51.1,58.6,64.4,70.3,76.8,81.3,88.52,93.9,101.45,107.15,114.5,118.4,126.1,130,133.5,140.5,147.1,152.3,157.9,162.5,169.6,173.7,180.4,189,194,201.3,207.5,214.6,219.9};
vector<double> wipes={8.7,22.7,31.5,45.5,58.6,88.52,101.45,114.5,133.5,152.3,173.7,189,201.3,219.9};
void mower(double x,double y,double s,double p){
 push(x,y,s);line(-101,0,-204,-161,ink,17);line(-198,-156,-237,-156,ink,27);line(-101,0,-204,-161,ice,6);line(-231,-156,-205,-156,butter,12);
 path(-112,-23);L(-198,-73);L(-244,15);L(-145,43);paint(0x5c5069,ink,7);
 label(1,-51,166,98,16,coral,6,5);rr(2,-102,137,27,8,ink);for(int j=0;j<4;j++)line(-53+j*19,-71,-57+j*19,-31,ink,7);
 rr(123,-33,59,59,12,gold,ink,7);rr(5,10,369,69,19,butter,ink,7);
 for(int j:{-1,1}){push(126*j,33,1,p*529);dot(0,0,53,ink);dot(0,0,32,sky,ink,4);line(0,-25,0,25,ink,5);line(-25,0,25,0,ink,5);dot(0,0,11,white,ink,3);end();}end();}
void lawn(double t){
 desk(pine,1);double p=e(101.45,8.68),x=282+714*p;
 rect(0,575,1280,151,0x68c57e);
 for(int j=0;j<131;j++){double u=j*10;line(u,587,u+6,u<x+71?557:513+22*sin(j*1.374),0x96e269,6);}
 mower(x,513,.86,p);}
void profit(){
 desk(teal);head("What’s left after costs?",162,61);
 double p=e(121.3,1.54);
 for(int j=0;j<6;j++){double x=237+j*159,y=353;
 if(T<118.32+.22*j)continue;
 if(j>=3)y-=69*p;
 enter(x,y,118.32+.22*j);label(0,0,145,111,10,j<3?mint:(p>.4?peach:mint));txt("$50",0,0,40,ink,HEAVY);end();}
 if(T<121.32)reveal("$300 sales",640,495,427,119.15);
 else{reveal("$150 costs",876,423,395,121.66,peach,0,38);reveal("$150 profit",399,462,401,123.24,mint,0,38);}}
void published(int k,double t){
 switch(k){
 case 0:case 1:desk(grape);head("Is that all there is?");note(307,368,"Perfect","prompt",butter,-5,392);
 routeLine(543,365,184,0,3.9,1.5);if(T>=5.77){enter(970,370,5.77);note(0,0,"Perfect","answer",mint,5,395);end();}if(k==0)cursor(414+69*sin(T),404+17*cos(3*T));break;
 case 2:case 3:case 4:desk(ocean);head("History group project");
 for(int j=0;j<3;j++){double u=10.5+j*3.65,x=273+j*365;if(T<u-.5)continue;enter(x,383,u-.5,j*4-4);
 note(0,0,vector<string>{"Ideas","Evidence","A gap"}[j],vector<string>{"Topics","Sources","What’s missing?"}[j],accents[j],0,332);end();}
 if(k==4)reveal("Improve it together.",640,572,635,20.2);break;
 case 5:case 6:desk(indigo);head("A smaller group");phone(296,396,.94,"You","Question",22.7);monitor(936,387,.85,"AI","Follow-up",26.9);
 routeLine(468,333,205,0,24.35,1.2);routeLine(680,453,-205,0,27.5,1.2,mint);if(k==6)reveal("Keep talking.",640,615,395,29.02);break;
 case 7:case 8:case 9:desk(teal);split("One answer.","Four moves.","",31.53);for(int j=0;j<4;j++)lineUp(893,215+111*j,604,vector<double>{34.8,37.5,40.12,42.7}[j],vector<string>{"Thought partner","Learn with AI","Find a place to start","Iterate with AI"}[j],1+j,accents[j],35);
 if(k==7)tiles(917,369,.98,t);break;
 case 10:case 11:desk(pine);split("1   Thought","partner","You decide.",54.3);paper(922,368,"Summer business",{"What fits me?","What do I know?","Who needs help?"},{46,50,53},505);break;
 case 12:case 13:chat("Summer business","I want to earn money this summer.","What are you already good at?",58.6,64.65,"What do people need?",67.25);if(k==12)reveal("What would fit me?",643,534,565,62.35);break;
 case 14:desk(grape);head("What can you do?");note(328,388,"Good with dogs","Pet care",peach,-4,475);if(T<72.08)break;enter(935,388,72.08);note(0,0,"Explain math","Tutoring",mint,4,473);end();break;
 case 15:case 16:steps("Which fits you?",{"Pet care","Tutoring","Errands"},{77.54,78.87,79.77},t,pine);if(k==16)reveal(T<84.48?"Which is easiest to start?":"Ask about me first.",638,568,733,T<84.48?81.45:84.48);break;
 case 17:case 18:desk(ocean);split("2   Learn","with AI","",t);paper(923,375,"Get unstuck",{"Ask for an example","Follow up","Explain it back"},{90.7,94.2,98.9},533);break;
 case 19:case 20:lawn(t);head(k==19?"What is profit?":"Use simple numbers.",168);if(k==20)reveal("A lawn mowing business",640,243,680,108.2,mint,0,38);break;
 case 21:desk(teal);split("What’s left","after costs?","",t);mower(928,427,1.03,.3*e(t,3));break;
 case 22:profit();break;
 case 23:desk(pine);head("Sales − Costs = Profit");
 for(int j=0;j<3;j++){enter(252+385*j,380,t+j*.67);note(0,0,vector<string>{"Sales","Costs","Profit"}[j],j?"$150":"$300",j==2?mint:j?peach:cream,0,281);end();}
 title("−",445,381,58);title("=",833,381,58);break;
 case 24:desk(pine);split("Use a job","you know.","",t);mower(924,424,1.12,e(t,3));break;
 case 25:case 26:case 27:desk(indigo);split("3   Find a","place to start","One question.",149.1);
 for(int j=0;j<5;j++){double p=(1-e(147.6,2))*e(135,9);push(934+(j-2)*72*p,373+(j%2)*25*p,1.15,(j-2)*13*p);page(0,0,1.75);end();}
 tag(T<140.5?"Where to begin?":T<147?"A big decision":T<149?"College?":"What matters?",923,376,34);break;
 case 28:case 29:chat("My prompt  •  Choosing a college","I don’t know where to start.","Ask me one question at a time.",t,156.42,"No recommendations yet.",160.1,teal);break;
 case 30:desk(ocean);head("Do you have a field in mind?");note(338,382,"Yes","A career goal",mint,-4,447);if(T<166.23)break;enter(939,383,166.23);note(0,0,"Not yet","I want to explore.",butter,4,461);end();break;
 case 31:wipeText("Don’t know where to start?","Ask for the first question.",t);break;
 case 32:case 33:desk(grape);head("4   Iterate with AI");for(int j=0;j<3;j++){enter(285+354*j,389,175.34+j*1.48);page(0,0,1.68,white,-4+4*j,e(175.4+j*1.48,1));tag("Draft "+to_string(j+1),0,34,27,accents[j]);end();if(j<2)routeLine(420+354*j,383,96,0,176.54+1.5*j,.48);}
 if(k==33){
 if(T<184.1){ring(288,384,153,165,180.7,butter);reveal("A vague request",320,586,490,181.2,peach,0,35);}
 else{ring(994,384,153,165,184.12,mint);reveal("A detailed plan",962,586,510,184.45,mint,0,35);}
 }break;
 case 34:case 35:desk(teal);split("First round","Ideas?","",t);paper(924,383,"Summer jobs",{"Lawns • Pet sitting","Math tutoring","Car washing","Sell crafts online"},{194.34,197.45,198.85,199.51},508);break;
 case 36:case 37:desk(pine);mower(322,416,.98,.4*e(t,5));tag("LATER ROUND",312,202,28);paper(899,378,"Lawn care plan",{"Biking distance","Customer’s mower","Weekday afternoons","Price by lawn size"},{205.15,207.6,209.1,210.26},554);if(k==37)reveal("Weak points?",320,557,431,211.8);break;
 case 38:desk(ocean);head("Pressure-test the plan");note(334,381,"Lawn size","How do I quote?",mint,-3,484);if(T<218.41)break;enter(929,380,218.41);note(0,0,"Rain","What’s plan B?",butter,4,480);end();break;
 default:ending("The next level starts","after the first answer.","Explore, learn and improve together.",t);
 }
}
