void ratF(double x,double y,double s,bool tail){push(x,y,s);if(tail){path(-59,18);Q(-161,11,-163,44);Q(-158,69,-202,47+8*sin(T*4));stroke(peach,10);}oval(-13,0,84,45,ink);path(8,23);L(111,19);L(52,-29);paint(ink);dot(46,-26,23,ink);dot(46,-26,12,peach);dot(77,4,5,cream);dot(110,19,7,peach);for(int j=-1;j<=1;j+=2)rr(37*j+6*sin(T*14),41,31,15,6,ink);end();}
void ratsF(string h,int n,bool tails,double t,string caption){desk(grape);head(h);label(640,365,1101,267,18,lav);push(0,0);clip(94,237,1090,257);for(int i=0;i<n;i++)ratF(81+fmod(i*1194./n+T*(88+18*(i%2)),1194),306+115*(i%2),n>10?.55:.65,tails);end();band(caption,t+.85);}
void roadF(int n,double t,bool jam){desk(indigo);head("Katy Freeway  /  Houston");for(int j=0;j<n;j++){double y=375+(j-(n-1)*.5)*65;rr(640,y,1110,63,0,ink);for(int h=0;h<12;h++)line(105+90*h,y-31,154+90*h,y-31,cream,3);int m=jam?12:5;for(int i=0;i<m;i++){push(136+fmod(1000.*i/m+j*114+(jam?21:185)*T,1000.),y);rr(0,0,76,42,13,accents[(i+j)%3]);rr(4,0,41,33,6,ink);rr(1,0,23,33,5,cream);end();}}band(jam?"More lanes attract more drivers":"Goal: ease congestion",t+.5);}
void plotF(double t){desk(grape);head("Where will AI land?");line(180,383,799,383,cream,5);dot(180,383,17,cream,ink);for(int j=0;j<2;j++){int f=j?1:-1;double p=e(j?226.36:222.2,2.2);if(p>0){line(180,383,180+614*p,383+f*p*134,j?peach:mint,12);if(p>.68){enter(973,383+f*134,j?227.89:223.73);tile(0,0,j?"Collapse":"Utopia",325,j?peach:mint);end();}}}tile(182,460,"Today",206);if(T>229)txt("?",961,375,88,cream);}
vector<double> starts={0,4.28,9.38,17.52,22.18,27.24,32.6,37.68,43.06,47.08,51.16,56.65,63.02,71.36,77.52,84.35,94.7,104.16,110.02,115.16,121.65,125.08,133.16,138.36,147.38,153.64,157.96,162.06,169.14,178.16,182.1,186.46,190.93,198.5,202.22,209.1,214.3,218.8,230.8,238.04,244.06,249.94},wipes={94.7,153.64,218.8};
void draw(int k,double t){switch(k){
case 0:{slide("Hanoi","1902","A growing city",t);globe(915,376,1);}break;
case 1:{desk(grape);head("Trouble in the new sewers");for(int i=0;i<3;i++){dot(310+i*330,376,143,peach,ink,7);dot(310+i*330,376,111,lav);if(T>8.4)ratF(324+i*330,378,.55,true);}}break;
case 2:{ratsF("Thousands of rats",9,true,t,"A public health hazard");}break;
case 3:{slide("The city’s","solution","Offer a reward.",t,teal);scrolls(926,376,.89,t);}break;
case 4:{desk(indigo);head("A cash bounty");rr(355,380,461,204,25,lav,ink);ratF(417,355,1.23,true);ring(235,413,101,60,23.88,russet);linkTo(594,765,364,-35,24.7);tile(937,368,"Cash",297,butter);band("One payment per tail",25);}break;
case 5:{statement("One tail collected","means one rat gone?","That was the assumption.",t);}break;
case 6:{desk(teal);head("What officials expected");row({"One more tail","One less rat"},354,t,1.86);band("Simple math?",35.7);}break;
case 7:{slide("It looked","successful.","Rewards paid out",t,teal);bars(928,428,1.7,e(t,6));}break;
case 8:{desk(indigo);head("Thousands of tails turned in");for(int j=0;j<10;j++){enter(150+j*105,382,t+.19*j);dot(0,0,56,butter,ink);txt("$",0,0,56);end();}band("And then…",45.41);}break;
case 9:{slide("Out on","the streets","Something was off.",t);glass(900+43*sin(T),360,1.3);}break;
case 10:{ratsF("Healthy rats",6,false,53.3,"No tails");}break;
case 11:{pairT("What rat hunters saw","A dead rat",{"One payment"},"A live rat",{"More rats","More payments"},57.62,60,"A very different incentive",61.39,grape);}break;
case 12:{desk(indigo);head("A repeatable reward");row({"Collect cash","Release rats","More rats"},356,t,1.62);linkTo(1006,268,412,79,68);band("Repeat",69);}break;
case 13:{ratsF("Some people even bred rats",13,false,73.96,"The city canceled the bounty.");}break;
case 14:{pairT("How did it turn out?","Collected",{"Thousands of tails"},"Left in the city",{"Even more rats"},t,80.54,"The incentive backfired.",82.9);}break;
case 15:{statement("The plan looked logical.","People adapted.","The problem got worse.",87,grape);}break;
case 16:{desk(indigo);head("Four surprises");row({"Texting","GPS","Cane toads","Freeways"},351,t+.4,.6);band("Expectations vs. reality",98.94);}break;
case 17:{slide("1    SMS","Early texting","Network updates",t);handset(927,363,.95,"Network",{"Service notice","Update at 9"},107.5);}break;
case 18:{desk(teal);head("One-way updates");tile(285,367,"Network",339);tile(989,367,"Subscriber",360,mint);linkTo(469,787,368,0,111.7);band("Short administrative messages",112.7);}break;
case 19:{desk(teal);head("Young users made it a conversation");handset(330,405,.84,"Alex",{"Meet at 4?","Sounds good."},116.6);handset(928,405,.84,"Sam",{"Meet at 4?","Sounds good."},118,peach,4);linkTo(498,754,376,-40,117.83);linkTo(754,498,432,40,120.13);}break;
case 20:{statement("One-way notices","became conversations.","Two-way texting",t,teal);}break;
case 21:{slide("2    GPS","Navigation","A military system",t);globe(923,370,1.13);ring(922,327,39,39,129.1,butter);}break;
case 22:{slide("Satellite","clocks","Precise timing",t,grape);clockFace(932,370,1.2,T*.125);}break;
case 23:{steps("What else relies on GPS?",{"Banking","Power grids","Deliveries"},{t,142.3,143.8},t,teal);}break;
case 24:{slide("Beyond the","blueprint","New uses came later.",t);verifyT(926,373,.94,t);}break;
case 25:{statement("Change the environment.","What happens next?","Two more surprises.",t);}break;
case 26:{slide("3    Australia","1930s","Protect sugar cane.",t,teal);globe(922,372,1.07);}break;
case 27:{pairT("Cane toads","The plan",{"Eat crop pests"},"What happened",{"Beetles largely ignored"},t,165,"The toads spread.",167.28);}break;
case 28:{desk(grape);head("A new problem");row({"Predators poisoned","Toads multiply","Range grows"},360,t,1.58);band("An invasive species",174.1);}break;
case 29:{slide("4    Houston","Traffic","A wider freeway",t);dial(929,371,161,.83-.69*e(t,3));}break;
case 30:{roadF(2,t,false);}break;
case 31:{roadF(4,t,false);}break;
case 32:{statement("2011 to 2014","30% to 55% longer","Rush hour trips on the wider freeway",t,grape);}break;
case 33:{roadF(4,t,true);}break;
case 34:{desk(indigo);head("Different plans, similar surprises");row({"Pest control","Communication","Traffic"},343,t,.92);band("Did the outcome match the plan?",205.83);}break;
case 35:{slide("What’s hard","to predict?","How people respond",t,teal);verifyT(910,372,.93,t);}break;
case 36:{slide("Back to","AI","Two competing forecasts",t);motor(932,382,1,t);}break;
case 37:{plotF(t);}break;
case 38:{desk(grape);head("Who knows for sure?");row({"Researcher","Tech CEO","Regulator"},363,t,1.04);band("Nobody",234.86);}break;
case 39:{slide("The biggest","change","A new use for AI?",t);handset(934,375,.99,"Future app",{"What if…","?"},240);}break;
case 40:{statement("Or a complication","no one saw coming?","Leave room for surprises.",t,grape);}break;
case 41:{ending("Expect surprises.","Keep paying attention.","Stay curious.",255.47);}break;
}}
