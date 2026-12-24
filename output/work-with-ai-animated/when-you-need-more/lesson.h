vector<double> starts={0,5.9,12.2,20.4,28.45,33.2,39.3,46.05,52.65,56.8,62.05,66.5,71.5,78.15,81.6,89.5,94.7,101.2,107.15,111.45,116.2,121.1,125.1,133.75,141.37,148.9,154.1,161.83};
vector<double> wipes={12.2,28.45,46.05,62.05,78.15,94.7,107.15,116.2,133.75,141.37,161.83};
void engine(double x,double y,double s,bool advanced,double t){
 push(x,y,s);C c=advanced?mint:butter;
 for(int j=-1;j<=1;j++){double u=21*sin(T*3+2*j);rr(j*105,-89+u,38,118,7,white,ink,6);rr(j*105,-141+u,86,46,6,sky,ink,7);}
 label(0,20,427,224,27,c,6,10);rr(0,21,374,174,16,ink);
 for(int j=0;j<3;j++)cog(-112+112*j,21,.82,j==1?lav:cream,(j==1?-1:1)*T*54+9*j);
 tag(advanced?"More capable":"Everyday",0,138,28,c);end();}
void movie(double x,double y,double a){
 push(x,y,1,-5);label(0,0,394,235,8,dark);for(int j=0;j<6;j++)rr(-162+j*61,-88,32,42,0,white);
 push(-195,-116,1,a);rr(196,-26,398,54,5,ink);for(int j=0;j<6;j++)rr(37+j*63,-26,32,43,0,white);end();
 txt("COMEDY",0,15,61,butter,COND);line(-142,71,142,71,white,6);end();}
void slider(double x,double y,double p){
 rr(x,y,503,32,15,white,ink,5);rr(x-232+p*232,y,6+464*p,28,13,mint);dot(x-232+462*p,y,42,butter,ink,6);
 txt("Less",x-203,y+92,33,white,HEAVY);txt("More",x+205,y+92,33,white,HEAVY);}
void chart(double t){
 desk(teal);head("One week. Four schedules.",154,58);
 label(638,398,1023,370,19,cream);
 for(int j=0;j<5;j++){double x=461+148*j;txt(vector<string>{"Mon","Tue","Wed","Thu","Fri"}[j],x,265,32,ink,HEAVY);line(x-74,227,x-74,556,lav,3);}
 for(int j=0;j<4;j++){double y=327+67*j;txt(vector<string>{"A","B","C","D"}[j],189,y,30,ink,HEAVY);
 if((j==1||j==3)&&T>113.68)tag("Editor",292,y,21,mint,0);
 for(int z=0;z<5;z++){double x=461+148*z;rr(x,y,125,48,8,ice);
 if((j*7+z*3)%5<2&&T>108.3+.67*j+.48*z){rr(x,y,125,48,8,accents[j],ink,3);tick(x,y,.61,ink);}}}
 if(T>113.9)ring(292,458,75,113,114.1);}
void research(double t){
 desk(indigo);head("Research across sources");globe(271,388,1.33);for(int j=-1;j<=1;j++){
 double p=e(t+.75*(j+1),2.1);
 page(482+477*p,385+j*119*(1-p),.73+.81*p,white,-j*(1-p)*10,e(t,1.3));}
 if(T>t+2.23)folder(964,442,.97,"Report",t+2.53);routeLine(508,386,171,0,t+2.9,.77);}
void draw(int k,double t){
 switch(k){
 case 0:desk(ocean);split("Most days,","just ask.","",t);phone(924,368,1.18,"?","New chat",1.7);cursor(1041-79*e(2,1.2),486);break;
 case 1:desk(teal);head("Some tasks ask more.");chips({"Plan","Weigh options","Investigate"},{7.4,9.66,11.27},361);break;
 case 2:case 3:desk(indigo);split("Three","choices","App and plan permitting",15.7);
 for(int j=0;j<3;j++){double y=247+j*128;label(928,y,491,104,18,accents[j]);if(k==2)cog(926,y,.53,cream,T*(j%2?38:-38));else{txt(vector<string>{"Model","Thinking","Research"}[j],904,y,48,ink,HEAVY);
 if(T>20.6+j*.86)tick(1101,y,.93,ink);}}if(k==3)cursor(1116,569-126*e(24.8,1.7));break;
 case 4:case 5:desk(pine);split(k==4?"Inside your":"Choose your",k==4?"AI app":"engine.",k==4?"LLM":"Model = which LLM",k==4?30.8:36.1);
 engine(932,387,1.09,T>37.36,t);break;
 case 6:desk(grape);head("Start with the default");engine(323,414,.92,false,t);if(T>42.9){enter(941,414,42.9);engine(0,0,.92,true,t);end();routeLine(549,372,152,0,43.25,.63);}break;
 case 7:desk(brick);split("Everyday","model","A funny movie tonight?",49.78);movie(920,429,-12+12*e(48.75,.33));break;
 case 8:desk(indigo);split("More capable","model","",t);engine(927,373,1.05,true,t);break;
 case 9:desk(teal);split("Summer","business","",t);paper(925,376,"Plan it out",{"Costs","Pricing","Customers needed"},{57,58.9,60.04},515);break;
 case 10:case 11:case 12:desk(ocean);head("Same model. Different time.",156,57);engine(320,386,.86,true,t);slider(935,376,e(66.73,3.48));if(k==12)reveal("Computing time, not human thought",644,580,910,71.8,mint,0,35);break;
 case 13:case 14:desk(grape);split("How much","thinking?",k==13?"":"Routine tasks",85.4);slider(914,366,1-e(81.61,1.9));break;
 case 15:desk(teal);note(305,294,"Group meeting","slides? room?",butter,-6,407);note(323,522,"bring mic","",lav,3,331);
 routeLine(543,390,98,0,t+.4,.6);paper(939,368,"Checklist",{"Make slides","Book a room","Pack the mic"},{91.32,92.17,93.1},466);break;
 case 16:desk(pine);split("More time","to work","",t);paper(915,368,"Analysis",{"Work the steps","Weigh options","Check the result"},{96.34,98.2,99.57},513);break;
 case 17:steps("More demanding tasks",{"Coding","Planning","Multiple steps"},{103.2,104.36,105.42},t,indigo);break;
 case 18:case 19:chart(107.15);break;
 case 20:case 21:research(117.7);if(k==21)reveal("Compare options",460,552,476,122.26);break;
 case 22:desk(teal);head("How much research?");field(638,299,1078,"Chat","Can look things up",125);field(638,455,1078,"Research","Investigate across sources",127.45,mint);break;
 case 23:desk(ocean);head("Regular chat   /   How long is the drive?",163,53);tag("Dallas",343,371,36);for(int j=0;j<2;j++){double u=136.54+j*1.95;
 routeLine(481,369,261,j?112:-86,u,.97);reveal(j?"UT Austin":"Texas A&M",961,j?489:277,390,u+.92,j?peach:mint,j?2:-2);}
 break;
 case 24:research(t);if(T>145.9)reveal("Show the sources.",460,552,495,146.17);break;
 case 25:case 26:desk(pine);split("Deep research","Physics programs","",t);if(k==25){tag("Texas A&M",922,304,39,butter);if(T>152.5)tag("UT Austin",921,443,39,mint,2);}
 else{paper(913,365,"Compare both",{"Research options","Admissions","Costs","Show sources"},{154.78,157.64,158.64,159.5},511);}break;
 default:ending("Model. Thinking.","Research.","Use them when the work demands more.",t);
 }
}
