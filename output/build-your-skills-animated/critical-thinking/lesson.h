
void choc(double x,double y,double s,double t){
 push(x,y,s,-13+7*e(t,4));label(0,0,248,342,9,0x572f29);
 for(int j=0;j<12;j++){double X=(j%3-1)*78,Y=(j/3-1.5)*83;rr(X,Y,73,77,7,0x894835,ink,3);rr(X,Y,52,57,6,0xa55c3d);line(X-21,Y-24,X+13,Y-24,0xe6ae71,3);}
 double h=95*e(t,1.5);rr(0,2+h,264,326-1.84*h,8,lav,ink);rr(0,2+h,269,92,6,berry,ink);txt("DARK",0,2+h,51,cream,HEAVY);end();}
void balance(double t){path(575,516);L(640,332);L(705,516);paint(mint,ink);push(640,353,1,11*cos((T-t)*2)*(1-e(t+2,4)));rr(0,0,927,28,11,cream,ink);dot(0,0,21,butter,ink);tile(-302,-67,"I want it",329,peach);tile(302,-67,"Is it true?",329,sky);end();}
void matrix(double x,double y,double s,double t){push(x,y,s);for(int j=0;j<18;j++){double a=t+j*.123;if(t>90)a=t-.5;if(T<a)continue;enter((j%6-2.5)*77,(j/6-1)*71,a);rr(0,0,65,58,8,j==9&&T>92.72?coral:cream,ink,4);txt(to_string(j+1),0,0,29,ink,HEAVY);end();}end();}

vector<double> starts={0,7.52,11.6,24.33,30.47,35.11,39.41,46.99,55.6,64.97,69.34,76.29,84.3,92.14,98.02,106.7,116.16,124.15,131.56,140.1,147.56,173.63,181.65,189.97,206.22},wipes={24.33,64.97,84.3,106.7,147.56,189.97};
void draw(int k,double t){switch(k){
case 0:{slide("Your favorite","food.","Every single day?",3.55,berry);handset(926,362,.99,"Breaking news",{"Eat your","favorite food","every day?"},2.65,peach,5);}break;
case 1:{desk(ocean);head("2015");globe(640,391,1);band("A story goes global",9.5);}break;
case 2:{desk(berry,1);choc(240,350,.84,t);for(int j=0;j<3;j++){double a=vector<double>{13.2,15.27,19.4}[j];if(T>=a){enter(841,219+143*j,a,j%2?-2:2);tile(0,0,Words{"Slim by Chocolate","Has the World Gone Coco?","Why You Must Eat Chocolate Daily"}[j],777,accents[j],107,48);end();}}reveal("Headlines",271,575,331,t,cream);}break;
case 3:{desk(teal);head("Many headlines. One source.");row({"Story A","Story B","Story C"},275,t,.22);for(int j=-1;j<=1;j++)if(T>25.1)arrow(640+374*j,334,-239*j*e(25.1,1),82*e(25.1,1),cream,5);reveal("Institute of Diet and Health",640,468,739,26.79,mint,0);}break;
case 4:{desk(indigo);choc(273,365,1.08,t);card(840,355,695,260,"The claim",{"Could dark chocolate help","people lose weight faster?"},t,butter,2);}break;
case 5:{desk(pine);head("Your first reaction?");choc(640,376,.83,t);for(int j=0;j<3;j++)dot(575+j*65,564,16, T>36.7+.77*j?butter:smoke,ink);}break;
case 6:{desk(teal);head("Take it at face value?",158,56);card(346,373,518,278,"First reaction",{"I love chocolate.","It’s all over the news!"},t,peach,-3);if(T>43.16){enter(992,372,43.2);handset(0,0,.90,"Group chat",{"It must be true!","Sharing now…"},43.43,mint,5);end();}}break;
case 7:{pairT("Question the claim?","I want it to be true",{"I love chocolate."},"But wait…",{"Why would it","work that way?"},t,51.1,"What’s the evidence?",53.1,indigo);}break;
case 8:{desk(ocean);head("Check your first reaction");balance(t);band("Look for a reason to believe it",61.48);}break;
case 9:{slide("The real","story","A sting operation",66.5,brick);choc(931,363,1.04,t);stamp("STAGED",925,382,67.11);}break;
case 10:{desk(pine);head("John Bohannon");paper(403,418,"The journalist’s test",{"Design a flawed study","Send it to the press","Will it make the news?"},{69.72,72.11,73.86},629);glass(882+133*e(72,3),355,1.34);}break;
case 11:{desk(indigo);window(639,362,1046,392,"Research institute");txt("Institute of Diet and Health",638,321,54,ink,SERIF,940);for(int j=0;j<3;j++)rr(638,401+j*37,803-j*94,13,6,lav);stamp("INVENTED",644,458,80.31);}break;
case 12:{desk(pine);head("A small study with many chances",160,53);for(int j=0;j<15;j++){double a=85+.18*j;if(T>a){enter(173+(j%5)*62,293+j/5*64,a);dot(0,0,25,sky,ink);end();}}reveal("15 people",303,532,393,88.97,sky);if(T>87.7)arrow(493,353,150*e(87.7,.7),0,butter,8);matrix(946,355,1,88.1);reveal("18 measurements each",944,532,537,88.47,cream);}break;
case 13:{desk(grape);head("Which result makes the headline?",165,52);matrix(334,351,1.15,t);ring(378,350,42,39,92.93);if(T>93.9)arrow(619,354,124*e(93.91,.72),0,cream,8);reveal("One standout",990,353,411,94.35,peach);band("It could happen by chance",95.69);}break;
case 14:{desk(ocean);head("How to manufacture a headline",168,54);chips({"Fake institute","Flawed study","Cherry-pick"},{98,99.9,101.5},318);if(T>102.5)arrow(640,390,0,91*e(102.57,.56),white,7);band("A misleading story",103.45,peach);}break;
case 15:{slide("Look deeper","for the truth.","Even in your feed",109.66);handset(918,365,1.02,"Viral post",{"It worked for me!","Try this today.","Share"},110.8,rose);}break;
case 16:{desk(berry);head("Why do I want to believe it?",170,58);choc(313,388,.91,t);note(858,355,"It fits what","I already think.",butter,3,516);reveal("Pause here",856,541,298,121.1,mint);}break;
case 17:{desk(pine);head("Two questions for any source");glass(266+40*sin(T*1.2),353,1.25);field(819,301,727,"Who","Who’s making the claim?",126.9);field(819,460,727,"How","How do they know?",129.77,mint);}break;
case 18:{statement("Can’t find good evidence?","Try this answer.","I don’t know yet.",136.47);}break;
case 19:{pairT("Your first reaction","What I know",{"What fits the facts?"},"What I want",{"What feels right?"},t,142.13,"Are they the same?",144.6,berry);}break;
case 20:{desk(teal);head("What helps you decide?");card(335,362,496,251,"Knowledge",{"Notice a missing detail","or a contradiction."},147.66,cream,-1.3,4.21);title("+",636,362,81,butter);card(948,362,494,251,"Critical thinking",{"Test assumptions.","Weigh the evidence."},158.84,mint,1.3,3.89);if(T>154.01&&T<158.77)line(137,389,137+397*e(154.1,.72),381,russet,6);if(T>162.64&&T<166.84)line(743,463,743+398*e(163.23,.78),471,russet,6);band("Decide what to believe and explain why",167.41);}break;
case 21:{slide("Make it","a habit.","Even when you feel sure",177.8);verifyT(924,354,1.08,t);}break;
case 22:{desk(ocean);head("Before you decide");folder(640,396,.9,"Questions",t);band("Keep asking",185.7);}break;
case 23:{listT("A quick check",{"What am I trying to decide?","What’s my evidence? What am I assuming?","What else could explain this?"},{190.25,195.01,200.52},pine);}break;
case 24:{ending("Knowledge + critical thinking","AI answers.","You decide what to trust.",207.34);}break;
}}
