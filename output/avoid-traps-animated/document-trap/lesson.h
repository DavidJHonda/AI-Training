void ball(double x,double y,double s,double a){
 push(x,y,s,a);dot(0,0,119,0xff9956,ink,8);line(-116,0,116,0,ink,8);line(0,-116,0,116,ink,8);
 for(int j:{-1,1}){path(j*72,-94);Q(j*6,0,j*72,94);stroke(ink,8);}end();}
void match3(double t,bool yes){
 desk(ocean);head(yes?"Search for tournament games":"Search for the foul limit",155,52);
 label(333,379,453,312,17,cream);txt("Rulebook",333,270,37,ink,HEAVY);label(949,379,430,312,17,ice);txt("Context window",949,270,36,ink,HEAVY);
 for(int j=0;j<2;j++){double x=333,y=353+104*j;tile(x,y,j?"Tournament • 6":"Season • 5",369,j?mint:peach,77,36);}
 arrow(588,379,113,0,butter,8);
 double p=e(t,1.6);if(p>0){double x=333+613*p;double y=(yes?457:353)-69*sin(pi*p);tile(x,y,yes?"Tournament • 6":"Season • 5",367,yes?mint:peach,75,36);}
 if(!yes&&T>89.6)ring(333,458,200,49,89.62,russet);
 if(T>t+1.5)band(yes?"The exception reaches the answer":"Only selected passages get through",t+1.55,mint,599);}
vector<double> starts={0,5.84,9.1,12.5,21.88,27.78,31.41,43.32,50.3,57.4,61.96,67.7,72.04,76.77,85.24,93.1,100.32,105.12,108.92,117.4,123.85,129.23,135.78,144.02,150.08,162.16,165.83},wipes={31.41,76.77,108.92,150.08};
void draw(int k,double t){switch(k){
case 0:{slide("Tournament","next week","Check the rules",t,teal);ball(925,428-122*abs(sin(2.13*T)),1.17,T*69);line(708,573,1155,573,white,7);}break;
case 1:{slide("Your league’s","rulebook","200 pages",7);bookT(919,363,1.14,"RULES",butter,-6);}break;
case 2:{desk(ocean);head("Upload to the chat");bookT(325+604*e(10.27,1.6),359,.82,"RULES",butter,7-7*e(10.27));progressT(640,560,912,e(t+.45,2.48));}break;
case 3:{chat("Tournament prep","How many fouls until I’m out of the game?","Five fouls and you foul out.",t,18.96,"Wait a second…",20.87);}break;
case 4:{desk(pine);head("Last year’s tournament");for(int j=0;j<5;j++){double u=t+j*.61;if(T>=u){enter(246+197*j,336,u);ball(0,0,.61,e(u,1)*145);end();}}band("Five fouls. Still playing.",25.2);}break;
case 5:{slide("Check the","rulebook","Find the section",t);verifyT(941,369,1.15,t);}break;
case 6:{desk(teal);head("One rulebook, two limits");card(348,359,532,243,"Regular season",{"5 fouls"},31.62,peach,-2);if(T>34)tick(555,435,1.25);card(925,359,532,243,"Tournament",{T<41?"See exception":"6 fouls"},36.62,mint,2);if(T>41)ring(925,405,145,54,41.23,teal);band("Which rule applies to your game?",38.68);}break;
case 7:{pairT("What reached the answer?","Retrieved",{"Regular season","5 fouls"},"Missed",{"Tournament","6 fouls"},t,45.12,"Correct for a different game",47.34,indigo);}break;
case 8:{statement("Document Trap","“I uploaded the file.”","Did the relevant passage make it in?",t);}break;
case 9:{slide("Uploading","a whole file","How much gets read?",t,pine);scrolls(924,368,1.1,t);}break;
case 10:{desk(ocean);head("A short file may fit");label(641,360,848,275,19,cream);for(int i=0;i<4;i++){double p=e(62.28+i*.49,1);page(346+196*i,329+36*(1-p),.78,accents[i],4-8*(i%2));}txt("Context window",640,466,42,ink,HEAVY);band("The model’s working space",65);}break;
case 11:{slide("A long file","may need a search","Find relevant passages",t);bookT(919,365,1.03,"200 pages",peach,-4);glass(891+102*e(69,2),376,.86);}break;
case 12:{match3(72.55,false);}break;
case 13:{desk(teal);head("What was missing?");card(639,345,1028,206,"Your question",{"How many fouls until I’m out of the game?"},t);band("You never said “tournament.”",80.4,peach);if(T>82.04)ring(642,563,380,65,82.33);}break;
case 14:{match3(86.05,false);}break;
case 15:{ask("Try again",{"In tournament games, how many fouls are allowed?","Quote the rule and any exceptions."},t,"Use the section’s own words",97.86,teal);}break;
case 16:{match3(101.44,true);}break;
case 17:{desk(teal);head("In this league’s tournament");row({"Regular season","Tournament"},319,t,.4,1);row({"5 fouls","6 fouls"},469,105.78,.29,1);ring(921,470,208,68,106.76);}break;
case 18:{desk(grape);head("Working with long documents");row({"Section","Question","Passage","Quote"},321,t+.64,.84);for(int i=0;i<4;i++)if(T>112.8+.7*i)tick(219+280*i,438,1.14,mint);band("Help the search find the right text",114.6);}break;
case 19:{slide("1    Name","the section","Use its exact heading",t,teal);bookT(913,346,.96,"Rules",mint,5);reveal("Tournament games",917,525,469,120,cream,-2,36);}break;
case 20:{ask("2    Ask one thing",{"How many fouls in tournament games?"},t,"One clear target at a time",126.32);}break;
case 21:{desk(ocean);head("3    Share what matters");page(324,372,1.24,cream,-4);arrow(522,363,179,0,butter);card(947,359,444,239,"Paste",{"Tournament","foul rule"},132.12,mint,3);band("Or upload just that section",133.58);}break;
case 22:{pairT("4    Ask for the quote","AI’s quote",{"Tournament games","Six fouls"},"League rulebook",{"Tournament games","Six fouls"},136.9,140.35,"Compare the two.",141.9);}break;
case 23:{slide("Check for","exceptions","An answer may omit one",145.5);verifyT(924,376,1.1,t);}break;
case 24:{desk(pine);head("Beyond basketball");for(int i=0;i<3;i++){double u=vector<double>{153.38,157.35,159}[i];if(T>=u){enter(252+387*i,365,u);bookT(0,0,.86,Words{"Lease","Contract","Aid letter"}[i],accents[i],i*5-5);end();}}if(T<153.55)ball(640,373,1.16,T*37);band("One condition can change the answer",160.36);}break;
case 25:{slide("Find the","fine print","Verify it yourself",t,brick);verifyT(922,370,1.1,t);}break;
case 26:{ending("Uploaded doesn’t mean","fully read.","Ask for the rule and any exceptions.",t);}break;
}}
