
void hoops(double x,double y,double s,double a){push(x,y,s,a);dot(0,0,112,0xed703a,ink,8);line(0,-109,0,109,ink,6);line(-109,0,109,0,ink,6);for(int i:{-1,1}){path(i*80,-79);Q(i*12,0,i*80,79);stroke(ink,7);}end();}
void playbook(double t){
 desk(pine);head(T<6.7?"A play that works":T<10.8?"Then the defense adjusts":"Watch the replay",148,52);
 label(640,394,923,377,18,0xe2a55d);rr(640,395,871,330,3,0xe2a55d,cream,5);rr(983,395,182,148,2,0xc98445,cream,5);dot(887,395,75,0xc98445,cream,5);line(1035,351,1035,440,ink,8);dot(1004,395,22,0xe2a55d,brick,6);
 double u=e(6.72,1.33)-e(11.4,1.34)+e(15.45,2.04),p=e(3.56,1.3)-e(6.7,.83)+.318*e(8.09,1)-.318*e(11.9,.75)+.318*e(17.5,.92);
 for(int j:{-1,1}){dot(693,399+j*114,29,mint,ink);cross(796,396+j*110,1.15,brick);}
 dot(341,396,33,mint,ink);cross(602,280+115*u,1.41,brick);
 if(T<10.76||T>=14.3){line(380,395,924-346*u,395,ink,4);hoops(383+588*p,393-16*sin(pi*p),.23,p*313);}
 if(T>=18.96){ring(529,288,108,48,19.24,blue);arrow(375,363,114*e(20.23,1),-66*e(20.23,1),blue,7);}
 reveal(T<10.8?"Can you spot the change?":T<18.98?"What changed?":"Where’s the opening?",640,594,640,T<10.8?6.87:T<18.98?12.7:19.2,cream,0,34);}
void panels(double t){
 desk(indigo);head("What can a question do?",147,53);
 for(int j=0;j<2;j++){double x=347+581*j;bool on=(T>=55.34)==j;
 card(x,364,538,264,j?"2. Break the routine":"1. Protect your judgment",j?Words{"How does this work?","Why this way?"}:Words{"Who wants me to believe it?","What’s the evidence?"},j?55.25:35.24,on?mint:cream,0,j?5.6:13.4);
 if(!j&&T<48.1){push(345,439,.86);tile(0,0,T<40?"Influencers":T<42?"Advertisers":"Algorithms",491,butter,97);end();}}
 if(T<55.28){push(913,362,1,-3);phone(0,0,.86,"?","Your feed",37.29);end();if(T>=44.99)glass(878+65*e(45,2),393,.78);} if(T<55.3)band("What’s missing?",51.83);else band("What could we do differently?",64.66);}

vector<double> starts={0,10.76,23.52,30.63,35.16,68.23,77.95,86.14,94.73,106.42,116.89,124,127.74,136.64,150.53,165.33,175.35},wipes={23.52,35.16,86.14,106.42,127.74,150.53};
void draw(int k,double t){switch(k){
case 0:{playbook(t);}break;
case 1:{playbook(t);}break;
case 2:{slide("Beyond the","court","Stay curious",25.92);hoops(924,350,1.25,T*28);}break;
case 3:{desk(pine);head("There’s always more to discover",155,54);globe(640,373,1.07);glass(562+137*e(31,3),365,.75);}break;
case 4:{panels(t);}break;
case 5:{desk(ocean);head("3. Grow from feedback");card(640,375,953,257,"Feedback",{"Your opening works.","The second example lost me."},70.01,cream,-1,2);band("What can you ask?",75.19);}break;
case 6:{listT("Get specific",{"What worked?","What could improve?","Can you show me an example?"},{77.99,79.16,81.02},ocean);}break;
case 7:{slide("4. Learn","as you live","You have time.",90.09,grape);folder(928,367,.92,"Next steps",87);reveal("Still exploring",922,555,425,92.22,mint);}break;
case 8:{desk(teal);head("What catches your interest?");for(int j=0;j<3;j++){double u=vector<double>{95.5,97.91,100.01}[j];if(T<u)continue;enter(271+j*369,354,u);if(!j)lab(0,0,.82,t);if(j==1)beam(0,0,.59,t);if(j==2)glass(-20,-20,.88);end();}chips({"Try something","Meet people","Notice what sticks"},{96,97.88,100.21});if(T>102.77)ring(1007,350,152,135,102.9);}break;
case 9:{desk(indigo);head("AI keeps changing");motor(635,369,.66,t);chips({"Models","Tools","Ways to work"},{112.34,113.59,114.15});}break;
case 10:{slide("Which updates","matter to you?","Choose what to follow",119.35);handset(923,364,1,"Updates",{"New model","New tool","New feature"},117.33,sky,4);}break;
case 11:{desk(pine);head("Stay curious about AI");tiles(640,401,.92,t);}break;
case 12:{desk(ocean);head("1. Use AI regularly");window(642,369,958,308,"Beyond school");balloon(788,358,585,"Help plan a team practice.",blue,35);writeIn("What should we practice?",469,464,36,515,131.25,.97);band("Familiarity helps you notice changes",134.36);}break;
case 13:{desk(ocean);head("2. Check what changed");window(642,369,958,308,"Beyond school");balloon(788,358,585,"Help plan a team practice.",blue,35);txt("What should we practice?",469,464,36,ink,BOLD,515);if(T>139.7){enter(942,464,139.74);tile(0,0,"+ Upload",218,butter,67,32);end();}ring(941,463,141,53,142.33);band("An occasional check is enough",145.83);}break;
case 14:{desk(indigo);head("3. Follow one reliable source");row({"Newsletter","Educator","Product page"},370,154.67,1.35);if(T<154.66)folder(640,395,.86,"Updates",t);if(T>159.3)ring(641,371,184,85,159.46);band("One trusted source can be enough",161.8,mint);}break;
case 15:{slide("4. Compare","with others.","What have you tried?",167.45,teal);handset(931,368,1.03,"Team chat",{"A new tool","A new feature","Show me?"},168.98,mint,4);}break;
case 16:{ending("Curiosity keeps you growing.","Keep asking questions.","Keep learning as you live.",176.27);}break;
}}
