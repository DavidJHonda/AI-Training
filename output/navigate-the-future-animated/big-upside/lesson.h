void foldF(double x,double y,double s){push(x,y,s,T*10);double a=0,b=0;for(int j=0;j<43;j++){double u=j*.34,p=142*cos(u)+38*sin(u*3+T),v=110*sin(u*1.5)+42*cos(3*u-T);if(j)line(a,b,p,v,cream,9);dot(p,v,16,accents[j/5%3],ink,4);a=p;b=v;}end();}
void scanF(double t,bool hi){label(925,365,442,385,21,ink);for(int j=0;j<240;j++){double x=925+362*(jitter(j+2)-.5),y=339+250*(jitter(311+j)-.5);dot(x,y,3+j%6,j%2?smoke:0x756a98);}dot(971,299,11,cream);txt("Illustration",925,504,33,white);if(hi){line(752,218+243*e(t,2),1095,218+243*e(t,2),mint,5);ring(971,299,41,41,t+1.95,butter);}}
void floodF(double t,bool safe){desk(indigo);head(safe?"Time to move to higher ground":"A community in a flood’s path");label(641,385,1103,298,15,mint);push(0,0);clip(95,242,1092,285);for(int i=0;i<5;i++){double x=913+49*i;path(x-55,530);L(x+81,224);stroke(teal,15);}path(212,218);Q(555,331,282,399);Q(137,472,451,585);stroke(blue,89+83*e(t+2,5));for(int j=0;j<3;j++){push(534+j*114,377+25*cos(j*3));rr(0,22,81,83,5,cream,ink);path(-53,-12);L(0,-63);L(53,-12);paint(peach,ink);rr(0,41,30,43,3,ink);end();}if(safe)for(int j=0;j<4;j++){double p=e(t+j*.55,3.5);dot(579+j*51+398*p,491-146*p,16,butter,ink);}end();band(safe?"Before the water arrives":"Every hour matters.",t+.72,butter,589);}
vector<double> starts={0,7.02,14.2,23.44,29,34.18,38.28,43.12,50.36,57.24,61.36,73.08,79.92,89.36,92.92,97.78,104.94,109.14,113.88,121.76,129,135.16,139.78,144.16,149.04,152.44,157.42,164.14,169.72,178.14,187.2,191.84},wipes={29,79.92,113.88,149.04};
void draw(int k,double t){switch(k){
case 0:{slide("What’s","underneath?","A giant calculator",1.8);label(915,362,335,394,28,cream);rr(915,245,286,96,12,mint,ink);txt(to_string(int(1224*T)),915,245,49,ink,MONO);for(int j=0;j<12;j++)rr(816+j%4*65,338+j/4*77,48,57,6,j%4==3?peach:lav,ink,4);}break;
case 1:{slide("Math on a","huge scale","What can it do today?",9,teal);net(917,380,.93,t);}break;
case 2:{steps("Some real examples",{"Study disease","Spot cancer","Read a label"},{15,17.51,19.7},t);}break;
case 3:{statement("The big upside","is already here.","Let’s zoom in.",t,teal);}break;
case 4:{slide("Proteins","Tiny machines","Many different jobs",t);foldF(931,353,1);}break;
case 5:{desk(teal);head("What proteins do");foldF(640,369,.72);tile(268,383,"Carry oxygen",343);if(T>36){enter(1012,383,36);tile(0,0,"Fight infections",351,peach);end();}}break;
case 6:{slide("Shape","matters.","It helps determine the job.",t,grape);foldF(931,358,1.1);}break;
case 7:{steps("Why scientists study shape",{"Find a shape","Study a disease","Explore treatments"},{t,45.4,47.5},t);}break;
case 8:{slide("Finding","the shape","Slow, painstaking work",t,grape);clockFace(914,383,1.1,T*.41);}break;
case 9:{slide("AlphaFold","A new scale","Predicting protein structures",t);foldF(928,367,1.09);}break;
case 10:{pairT("Protein structures","Decades of experiments",{"About 200,000","determined"},"AlphaFold",{"Over 200 million","predicted"},t,66.64,"Predictions shared for free",70,teal);}break;
case 11:{slide("A prediction","is a start.","Scientists still have to test it.",75.3);lab(930,381,1.15,t);}break;
case 12:{slide("Reading","a scan","Can you spot a tiny change?",82,grape);scanF(t,false);}break;
case 13:{slide("A Swedish","trial","Over 100,000 women",t);verifyT(930,379,.93,t);}break;
case 14:{statement("Doctors using AI","found more cancers","in the Swedish trial.",t,teal);}break;
case 15:{slide("A closer","look","AI flags a pattern.",100);scanF(101,true);}break;
case 16:{slide("Doctors","decide.","Review the highlighted area.",t);scanF(101,true);}break;
case 17:{desk(teal);head("Clinical judgment");row({"Examine","Interpret","Decide on care"},360,t,1);band("The doctor makes the call.",111.84);}break;
case 18:{desk(indigo);head("What have you read today?");card(263,382,348,269,"Menu",{"Soup","Salad"},116.55,butter,-3);card(640,382,347,269,"Food label",{"Oats","Raisins"},118.22,cream,1);card(1017,382,340,269,"Street sign",{"Market St"},119.71,mint,3);}break;
case 19:{statement("Blind or low vision?","Print can be a barrier.","How could a phone help?",125,grape);}break;
case 20:{desk(teal);head("Point the camera at a menu");card(340,388,399,272,"Lunch",{"Tomato soup","Garden salad"},t,butter,-3);handset(921,402,.88,"Camera",{"Tomato soup","Garden salad"},132.55);}break;
case 21:{desk(teal);head("Hear the words");handset(340,401,.88,"Read aloud",{"Tomato soup","Garden salad"},t);beam(902,399,1.07,t);}break;
case 22:{slide("What’s in","this photo?","AI can describe it.",t);handset(923,364,1,"Description",{"Two bikes","beside a","brick wall."},t);}break;
case 23:{statement("An everyday task","gets easier.","That matters.",t,teal);}break;
case 24:{slide("Time to","prepare","Flood warnings",t);clockFace(924,365,1.08,T*.21);}break;
case 25:{floodF(t,false);}break;
case 26:{slide("When river","gauges are scarce","Free early warnings",t,teal);globe(925,363,1);}break;
case 27:{steps("Forecasting a flood",{"Use data","Model risk","Warn people"},{t,165.56,167.1},t);}break;
case 28:{floodF(171.6,true);}break;
case 29:{desk(teal);head("What connects these four?");row({"Proteins","Screening","Reading","Flood alerts"},357,179.13,1.55);band("What do they have in common?",185.1);}break;
case 30:{statement("Computing power","supports human effort.","The upside is here.",t);}break;
case 31:{ending("Helping people","protect and improve lives.","Already happening today.",192.7);}break;
}}
