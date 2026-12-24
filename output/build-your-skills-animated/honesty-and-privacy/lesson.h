
void ball(double x,double y,double s,double t){push(x,y-51*abs(sin((T-t)*1.9)),s,T*30);dot(0,0,123,0xef793b,ink,7);line(0,-122,0,122);line(-122,0,122,0);for(int j:{-1,1}){path(j*85,-88);Q(j*16,0,j*85,88);stroke();}end();}
void homework(double t){
 desk(indigo,1);head("What else is in this photo?",147,51);label(640,402,1050,400,19,0xeeab75);
 push(632,405,.92,-4);notebook(0,0,422,352);txt("NAME    SCHOOL    CLASS",0,-94,23,ink,HEAVY);txt("Math homework",0,-13,39,ink,HEAVY);txt("3x + 2 = 14",0,72,49,blue,HAND);if(T>159.4)ring(0,-94,179,38,159.4);end();
 for(int i=0;i<4;i++){double x=i<2?275:1003,y=i%2?490:308,a=vector<double>{163.1,165,167.25,169.19}[i];push(x,y,1,i%2?5:-6);label(0,0,261,122,9,i==3?ink:cream);txt(Words{"Locker code","Prescription","Shipping label","Private text"}[i],0,-21,29,i==3?mint:ink,HEAVY,228);for(int j=-2;j<=2;j++)dot(23*j,22,6,i==3?white:smoke);if(T>a)ring(0,0,147,80,a,0xb5253a);end();}}

vector<double> starts={0,9.05,13.5,22.64,32,55.7,63.36,73.76,88.75,92.77,97.55,105.75,114.62,119.45,145.41,155.28,171.67,175.55,187.84,199.32,207.9,219.23},wipes={22.64,63.36,92.77,119.45,155.28,187.84};
void draw(int k,double t){switch(k){
case 0:{desk(indigo);head("You asked for feedback");for(int j=0;j<2;j++){double x=345+j*585;if(j&&T<4.63)continue;card(x,360,522,242,j?"A friend’s essay":"Your essay",{j?"":"It started on a rainy",""},j?4.7:-1,j?peach:mint);if(!j)txt("Tuesday at the pool.",x,448,37,ink,BOLD);}if(T>5.3){double x=345+585*e(5.3,1.45);tile(x,393,"It started on a rainy Tuesday…",491,butter,94,30);}band("Who wrote that opening?",7.4);}break;
case 1:{slide("Whose","work is it?","A name is a claim",10.2,brick);page(927,355,1.93,white,6);stamp("COPIED",942,399,10.44);}break;
case 2:{listT("If your name goes on it…",{"What did you create?","How did AI help?","Did you follow the rules?"},{15.1,18.9,20.47},pine);}break;
case 3:{pairT("Using AI in class","Build a skill",{"Ask for feedback.","Try a revision."},"Skip the practice",{"Have AI do","the assignment."},23.64,28.43,"Where is the learning?",30.24,indigo);}break;
case 4:{desk(ocean);head("Using AI in school");for(int j=0;j<3;j++){double a=vector<double>{32,40.42,48.59}[j];if(T<a)continue;double x=241+397*j;card(x,371,370,274,Words{"Acceptable","Follow the rules","Unacceptable"}[j],vector<Words>{{"Practice.","Get feedback.","Revise your work."},{"Check the policy.","Disclose your use."},{"Claim AI’s work.","Use it when banned."}}[j],a,vector<C>{mint,butter,peach}[j],0,1.85);if(T<vector<double>{40.42,48.59,56}[j]){arrow(x,584,0,-47-5*sin(4*T),white,8);}}}break;
case 5:{desk(brick);head("What did you skip?");row({"AI draft","Your practice","Submit"},371,t,.53);strike(640,369,345,58.8);band("Your name goes on the work",60.32,cream);}break;
case 6:{slide("Permission","to use AI","Keep a record",69.06,teal);folder(929,395,.99,"Class policy",64.22);stamp("ALLOWED",913,450,65.4,sea,.87);}break;
case 7:{desk(indigo);head("Show how you made it");field(635,278,1062,"Understand","Explain your ideas and choices.",73.91);field(635,417,1062,"Process","Save drafts, sources and chats.",78.04,mint);field(635,560,1062,"AI’s role","Say exactly where AI helped.",83.26,lav);}break;
case 8:{statement("Your name is on it.","You own how it was made.","Be honest about the process",t,pine);}break;
case 9:{pairT("Before you hit send","Honesty",{"What do I claim?"},"Privacy",{"What do I reveal?"},t,94.95,"Pause and check",96,indigo);}break;
case 10:{chat("A new chat","Help me improve my percentage.","Which percentage?",t,102.06,"What context is missing?",103.45,teal);}break;
case 11:{desk(ocean);head("Same word, different goals");ball(314,373,.84,t);bookT(947,359,.81,"Physics",butter,7);chips({"Free throws","Physics grade"},{106.72,108.33});if(T>111.7)tag("Context matters",634,356,26,mint);}break;
case 12:{slide("How much","should I share?","Only what helps",116.8);handset(937,364,1,"New chat",{"Goal","Context","Private details?"},115.25,butter);}break;
case 13:{desk(pine);head("What goes in the prompt?");for(int j=0;j<3;j++){double a=vector<double>{123.96,129.1,136.21}[j];if(T<a)continue;card(240+398*j,383,376,322,Words{"Usually fine","Only if needed","Keep out"}[j],vector<Words>{{"Interests","Goals","Broad details"},{"Health or grades","Income or debt","Keep it general"},{"Codes, passwords","Account numbers","Addresses"}}[j],a,vector<C>{mint,butter,peach}[j],0,1.42);}if(T<123.96)tiles(640,396,.96,t);if(T>=124)reveal("Share only what’s needed",640,598,617,124,cream,0,34);}break;
case 14:{desk(grape);head("Uploads count, too");page(255,361,1.17,cream,-8);phone(633,366,.68,"+","Photo",148);beam(1018,360,.81,t);chips({"PDFs","Screenshots","Audio & video"},{148.33,150.1,152.13});}break;
case 15:{homework(t);}break;
case 16:{desk(ocean);head("You meant to share the math");card(641,364,654,243,"Problem 4",{"Solve for x","3x + 2 = 14"},t,mint);band("The whole photo went with it.",172.91,peach);}break;
case 17:{desk(indigo);head("Where does a chat go?");phone(252,367,.76,"…","Chat",t);if(T>=178.47)arrow(433,366,306*e(178.5,1.24),0,butter,10);if(T>178.9){enter(965,385,179);folder(0,0,.92,"AI service",179.33);end();}reveal("History • Sharing • Device access",727,564,922,182.66,cream);}break;
case 18:{desk(teal);head("Shared something sensitive?");handset(308,404,.82,"Chat history",T<193.16?Words{"My chat","Delete chat"}:Words{"No chats"},188,peach);cursor(510-202*e(191.11,1.84),526-102*e(191.11,1.84));card(866,365,590,253,"Step 1",{"Delete the chat","from your history."},191.4);reveal("Check your device",876,549,491,195.3,mint);}break;
case 19:{slide("A copy may","remain.","Check the service’s policy",202.96,brick);folder(936,366,1.06,"Service records",t);}break;
case 20:{desk(pine);head("Exposed a password or code?");field(640,299,1069,"History","Delete the chat.",209.1,cream);field(640,448,1069,"Security","Change the exposed password or code.",213.75,mint);band("Act immediately",215.6);}break;
case 21:{ending("Own what you submit.","Guard what you type.","Two AI habits. They travel well.",220.83);}break;
}}
