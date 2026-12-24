
void road(){rect(0,541,1280,111,dark);for(int i=-1;i<11;i++)rr(153*i-fmod(T*139,153.),593,97,10,1,cream);}
void bike(double x,double y,double s,double t,bool ride=true){
 push(x,y,s,ride?4*sin(4*T)*(1-e(t,4)):0);
 for(int j:{-1,1}){push(j*143,36,1,ride?T*171:0);dot(0,0,101,cream,ink,13);dot(0,0,92,sky,ink,4);for(int i=0;i<10;i++){push(0,0,1,i*36);line(0,0,0,91,ink,3);end();}dot(0,0,11,ink);end();}
 for(int i=0;i<2;i++){C c=i?coral:ink;int w=i?13:23;
 path(-143,36);L(-49,-99);L(-9,36);L(-143,36);L(-48,-99);L(93,-104);L(-9,36);L(-58,-130);stroke(c,w);
 path(143,36);L(78,-155);L(133,-164);stroke(c,w);}
 rr(-64,-135,88,25,10,butter,ink);rr(137,-164,50,18,7,mint,ink);
 push(-9,36,1,ride?T*168:23);dot(0,0,31,butter,ink);line(-43,0,43,0,ink,9);for(int i:{-1,1}){push(i*46,0,1,ride?-T*168:0);rr(0,0,34,11,4,ink);end();}end();end();}
void skate(double x,double y,double s,double t){
 push(x,y,s,9*sin(T*3)*(1-e(t,5)));for(int i:{-1,1})rr(i*86,94,22,64,5,cream,ink);
 path(-143,123);L(120,123);Q(161,124,161,88);stroke(ink,23);path(-143,123);L(120,123);Q(161,124,161,88);stroke(sky,12);
 path(-142,-151);L(-15,-151);Q(-10,-18,130,3);Q(184,13,158,73);L(-144,73);paint(white,ink,8);
 for(int j=0;j<5;j++)line(-66+11*j,-101+28*j,-9+14*j,-116+28*j,ink,8);
 rr(-76,-143,150,45,10,peach,ink);rr(6,75,322,28,9,butter,ink);end();}

vector<double> starts={0,8.56,15.8,26,31.9,36.2,48.62,53.35,61.1,72.45,89.2},wipes={15.8,36.2,61.1};
void draw(int k,double t){switch(k){
case 0:{desk(ocean);head("Remember learning to ride?");road();bike(250+594*e(0,8.6),418,.9,t);reveal("Balance",337,305,315,5.66,mint);}break;
case 1:{desk(indigo,3);head("You outgrow the bike");road();bike(312,456,.59,t,false);push(900,410,.91);rr(0,0,427,292,9,lav,ink);for(int j=0;j<8;j++)line(-198,-129+35*j,198,-129+35*j,ink,4);end();band("What stays with you?",12.86);}break;
case 2:{desk(teal);head("The same sense of balance");bike(281,398,.78,t);arrow(526,380,201*e(17.6,1.7),0,butter,10);if(T>19.18){enter(970,369,19.2);skate(0,0,.88,t);end();}band("From wheels to blades",23.07);}break;
case 3:{slide("Can you","download it?","Or buy it?",29.45,brick);monitor(918,338,.98,"Balance","DOWNLOAD",26.64);stamp("NO SALE",923,514,31.2);}break;
case 4:{desk(ocean);head("You build it through practice");road();skate(230+840*e(t,4.5),443,.8,t);line(71,549,202+840*e(t,4.5),549,sky,5);}break;
case 5:{desk(pine);head("What else takes practice?");bookT(294,398,1.03,"Skills",butter,-6);for(int j=0;j<4;j++){double a=vector<double>{40.7,42.4,44.6,46.25}[j];if(T<a)continue;enter(839,267+j*91,a);tile(0,0,Words{"Think carefully","Work with others","Find new ideas","Stay curious"}[j],631,accents[j],76);end();}}break;
case 6:{desk(indigo);head("Practice with AI");folder(631,394,.86,"Your skills",t);band("Take them with you",51.53);}break;
case 7:{desk(teal);head("Where do you use them?");for(int j=0;j<3;j++){double a=vector<double>{53.35,56.4,58.57}[j];if(T<a)continue;enter(257+380*j,357,a);if(!j){page(0,0,1.22);pencil(70,0,.91);}if(j==1)cog(0,0,1.44,butter,T*41);if(j==2)clockFace(0,0,.82,T*.11);end();}chips({"Essay","Work problem","Daily plans"},{53.64,56.65,58.6});}break;
case 8:{desk(ocean);head("Everyone has the same tool",163,54);for(int j=0;j<3;j++)monitor(249+390*j,339,.66,"AI","Ready",t+j*.48);chips({"Your choices","Your questions","Your judgment"},{64.5,66.4,69.24});}break;
case 9:{desk(grape);head("Build Your Skills");if(T<75.6)row({"01","02","03"},370,t,.61);else listT("Build Your Skills",{"What will set me apart in a world with AI?","What skills should I start building now?","How can I use AI responsibly in my future work?"},{75.59,80.82,84.72},grape);}break;
case 10:{ending("The tools will change.","The skills are yours","to keep.",t);}break;
}}
