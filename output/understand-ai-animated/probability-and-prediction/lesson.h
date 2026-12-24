void coin(double x,double y,bool h,double t,double s=1){
 double p=e(t,.96);push(x,y-59*sin(pi*p),s,0,s*(.06+.94*abs(cos(pi*3*p))));dot(3,7,56,ink);dot(0,0,56,gold,ink);dot(0,0,45,butter,ink,3);txt((cos(pi*3*p)>0)!=h?"H":"T",0,0,59,ink,HEAVY);end();}
void toss(double t,bool info){
 desk(teal);head(info?"The first flip is heads":"Two fair flips");for(int j=0;j<4;j++){
 double x=232+272*j,u=t+j*.4; if(T<u)continue;
 push(x,361);alpha(info&&j>1?1-.78*e(98+(j-2)*.45):1);
 label(0,0,247,186,19,(j==0&&T>(info?108:71))?mint:white);
 coin(-57,0,j<2,u,.82);coin(57,0,j%2==0,u+.25,.82);end();
 if(info&&j>1)strike(x,358,235,98+(j-2)*.45);
 if(info&&j<2)ring(x-57,361,51,53,94+j*.45,blue);}
 if(!info){if(T<73.96)band("Four equally likely outcomes",69);else band(T<77.4?"1 out of 4":"1 ÷ 4 = 25%",74,mint);}
 else if(T<104)band("Keep the pairs that start with H",94);else if(T<112.5)band("2 possibilities remain",104,mint);else band("1 ÷ 2 = 50%",112.5,mint);}
vector<string> dnames={"Spot","Max","Buddy","Others"};
vector<double> starts={0,7.2,15.25,22.3,28,34.7,44.1,52.4,61,67,80,89.2,93.75,116.2,121.2,125.1,135,144,152.75},wipes={15.25,44.1,80,121.2};
void draw(int k,double t){switch(k){
case 0:{chat("ChatGPT","Why does ice float?","Ice is less dense than liquid water.",t,2.5,"Is it thinking?",4.8);}break;
case 1:{chat("Claude","Explain that in five words.","Ice floats because it’s lighter.",t,8.75,"How does it choose words?",11.1,teal);}break;
case 2:{slide("What comes","next?","Probability",t);for(int j=0;j<3;j++)odds(Words{"water","ice","air"}[j],847,274+j*92,vector<double>{.5,.3,.2}[j],16.3+j*.7,accents[j],210,.55);}break;
case 3:{slide("A question","about odds","1654",24.3,teal);scrolls(922,373,1.1,t);}break;
case 4:{desk(brick);head("Letters about games of chance");for(int i=0;i<2;i++){double x=275+i*730;page(x,348,1.32,cream,i?7:-7);tile(x,552,Words{"Blaise Pascal","Pierre de Fermat"}[i],418,accents[i]);}linkTo(425,860,390,-101,30.6);linkTo(860,425,402,55,32.3,mint);}break;
case 5:{desk(indigo);head("How likely is the outcome?");coin(290,378,true,35,1.4);coin(466,378,false,36.3,1.4);arrow(606,379,109,0,butter);monitor(965,349,.83,"AI","Next token?",39.3);band("Both use probability",40.8);}break;
case 6:{slide("Equally likely","outcomes","Standard probability",t,pine);coin(828,367,true,45.2,1.28);coin(1037,367,false,47.8,1.28);reveal("50% each",929,541,370,49.25,mint);}break;
case 7:{desk(grape);head("When every outcome is equally likely",168,52);writeIn("Outcomes that match",640,308,59,957,53.4,1.6,cream);line(198,389,198+886*e(54.9),389,butter,8);writeIn("All possible outcomes",640,468,59,965,56.65,1.5,cream);}break;
case 8:{desk(teal);head("Toss two coins");coin(468,368,true,61.83,1.63);coin(812,368,true,62.43,1.63);band("What are the odds of two heads?",64.6);}break;
case 9:{toss(t,false);}break;
case 10:{slide("New evidence","changes the odds","Conditional probability",83,indigo);dial(934,357,171,.25+.25*e(85,2.7));glass(951,409,.98);}break;
case 11:{desk(ocean);head("Someone takes a peek");coin(503,370,true,89.4,1.54);coin(779,370,false,89.6,1.54);for(int j=0;j<2;j++){double x=503+j*276;push(x,370);alpha(j?1:1-e(92.98));tile(0,0,"?",212,lav,226,91);end();}}break;
case 12:{toss(91,true);}break;
case 13:{desk(grape);head("The coins stayed the same");tile(344,352,"25%",322,cream,164,83);arrow(547,350,183,0,butter);reveal("50%",936,349,319,117.8,mint,0,81);band("What you know changed",118.7);}break;
case 14:{slide("New context,","new odds","Conditional probability",t,teal);net(935,367,1,t);}break;
case 15:{chat("Your prompt","What should I name my new dog?","You could name him ___",t,128.2,"Context for the next token",131.7);}break;
case 16:{desk(indigo);head("You could name him ___");for(int i=0;i<4;i++)odds(dnames[i],348,270+92*i,vector<double>{.22,.17,.14,.47}[i],vector<double>{135.2,138.6,140,141.2}[i],accents[i],634,.5);if(T>=142.8)ring(211,270,95,42,142.85);}break;
case 17:{desk(teal);head("Add the choice to the context");row({"You","could","name","him","Spot"},341,143,.39,4);linkTo(1088,189,409,73,147.3);band("Calculate the next probabilities",148.6);}break;
case 18:{ending("An answer takes shape","one prediction at a time.","Each choice updates the context",t);}break;
}}
