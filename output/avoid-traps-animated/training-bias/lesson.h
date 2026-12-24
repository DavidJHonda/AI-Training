void advice(double t,bool thin){
 desk(indigo);head(thin?"What if AI only saw one view?":"How long should I study for my exam?",161,52);
 for(int j=0;j<3;j++){double x=263+375*j,u=vector<double>{5.8,8.46,11.51}[j];push();if(thin&&j>0)alpha(1-.84*e(28.22,.95));if(T>u)note(x,363,Words{"Science teacher","Mom","Best friend"}[j],Words{"Three hours","30 minutes","Overrated!"}[j],accents[j],j*3-3,340);end();}
 if(thin){for(int j=1;j<3;j++)strike(263+375*j,361,315,28.76+j*.46);band("Only science teachers",30);}
 else if(T<14.79)band("You have work tonight",9.67);else band("Three people. Three answers.",15.16);}
void stacking2(double t,int n){
 for(int j=0;j<n;j++){double u=t+j*.48;if(T<u)continue;enter(881+22*j,322+21*j,u,-12+j*4);label(0,0,343,221,13,cream);rr(0,-81,324,38,5,teal);txt("Study tips",0,-25,34,ink,BOLD);txt("3 hours",0,50,58,ink,HEAVY);end();}}
void founders(double t){desk(pine);head("Ten successful entrepreneurs");for(int j=0;j<10;j++){double u=t+j*.35;if(T<u)continue;enter(202+219*(j%5),319+132*(j/5),u);tile(0,0,"Tech",187,j%2?mint:cream,91,40);dot(-72,-46,26,butter,ink,4);txt(to_string(j+1),-72,-46,27,ink,HEAVY);end();}if(T>=99)band("All ten work in tech?",99.4);}
vector<double> starts={0,3.42,18.71,26.72,31.61,35.55,39.04,44.43,50.63,57.79,63.26,68.28,72.6,79.35,87.22,90.75,94.59,100.31,105.06,111.54,115.5,122.27,126.5,131.41,136.21,141.59,148.9},wipes={31.61,72.6,115.5};
void draw(int k,double t){switch(k){
case 0:{slide("One exam,","one question","Three people",t,pine);clockFace(930,369,1.32,T*.26);}break;
case 1:{advice(t,false);}break;
case 2:{desk(teal);head("What shapes the advice?");lab(271,366,.92,t);clockFace(640,369,1.02,T*.25);phone(1012,367,.68,"!","Text me",20.12);chips({"Science class","Your work shift","A friend’s view"},{19,20.41,21.54});}break;
case 3:{advice(t,true);}break;
case 4:{slide("One kind","of source","Teacher websites",t);stacking2(t,5);}break;
case 5:{slide("One pattern","keeps showing up","Three hours",t,pine);net(922,369,.96,t);}break;
case 6:{chat("Study advice","How long should I study?","Three hours.",t,41.31,"Is that right for everyone?",42.77);}break;
case 7:{statement("Training bias","A narrow slice of reality","The data shapes the answer.",t,teal);}break;
case 8:{pairT("How does bias get in?","1    Repetition",{"What shows up","too often?"},"2    Omission",{"What gets","left out?"},51.53,54.22);}break;
case 9:{slide("1    Too often","The same advice","Again and again",t);stacking2(58.65,6);}break;
case 10:{desk(ocean);head("What does the model see?");for(int j=0;j<3;j++){double x=247+392*j;enter(x,351,63.37+j*1.19);note(0,0,"Teacher site","3 hours",butter,j%2?3:-3,338);end();}band("A repeated pattern",66.57,mint);}break;
case 11:{desk(pine);head("The default answer");tile(301,377,"Study time?",417,cream,118,52);arrow(551,375,154,0,butter);reveal("3 hours",944,376,382,69.5,butter,0,55);}break;
case 12:{slide("2    Left out","Evening shifts","Who’s missing?",t);clockFace(922,367,1.36,5+4*e(75,3.8));}break;
case 13:{desk(teal);head("A different schedule");paper(346,424,"Tonight",{"School ends","Work until 9","Study for exam"},{79.4,80.3,81.25},486,35,-2);card(917,381,506,244,"Training examples",{"Few students","with evening jobs"},82.28,peach,3);}break;
case 14:{slide("Can you","spot a pattern?","Try a new question",t);glass(810+211*e(88,2.75),346,1.57);}break;
case 15:{ask("A different example",{"List ten successful entrepreneurs."},t);}break;
case 16:{founders(94.82);}break;
case 17:{founders(94.82);line(175,512,175+924*e(101.2,1.6),512,butter,5);}break;
case 18:{ask("Try a follow-up",{"Who would make the list","outside the technology sector?"},t,"Widen the search",108.84,pine);}break;
case 19:{pairT("What can the list tell you?","You can see",{"One industry","dominates this list."},"Still unknown",{"Why did AI","choose those names?"},t,112.92,"Look for more evidence",113.96);}break;
case 20:{steps("Three ways to test an answer",{"Find gaps","Break the pattern","Change the list"},{116.05,117.36,118.99},t);}break;
case 21:{ask("1    Find gaps",{"What’s missing from this answer?"},t,"Look for a missing perspective",124.14);}break;
case 22:{ask("2    Break the pattern",{"Show me examples that don’t fit","the pattern you just gave."},t,"Ask for counterexamples",129.16,teal);}break;
case 23:{ask("3    Change the list",{"Answer again. Leave out","the most famous examples."},t,"See what changes",133.94,grape);}break;
case 24:{slide("A better prompt","has limits","What did AI learn?",t,teal);verifyT(918,352,1.08,t);}break;
case 25:{desk(indigo);head("What if those examples are missing?");folder(351,363,.91,"Training data",t);arrow(605,379,99,0,white);tile(942,364,"?",319,butter,159,103);band("A prompt can’t create missing evidence",144.34);}break;
case 26:{ending("AI learns from its data.","Bias can shape the answer.","Ask what’s missing.",t);}break;
}}
