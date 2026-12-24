#include "context.h"
string prompt8="What should I name my new dog?";
Words tokens8={"What","should","I","name","my","new","dog","?"};
void predict8(bool dog){
 desk(indigo);head(dog?"You could name him ___":"What should I name my new dog?",158,53);
 Words w=dog?Words{"Spot","Max","Buddy","Others"}:Words{"You","A","Great","Others"};
 vector<double>p=dog?vector<double>{.22,.17,.14,.47}:vector<double>{.18,.14,.09,.59};
 for(int i=0;i<4;i++){double u=(dog?181.6:128.28)+(dog?2.16:1.54)*i;odds(w[i],352,254+86*i,p[i],u,accents[i],634,.61);}
 txt("Illustrative odds • Others combines the remaining tokens",640,606,30,cream,BOLD,1097);
}
void question8(int n,double t){
 desk(n%2?teal:indigo);head(Words{"Tokens","Positions","Starting vectors","Layers","Follow the last token"}[n]);row(tokens8,310,t,.13,7);
 if(n==1)row({"1","2","3","4","5","6","7","8"},467,t+.43,.17,7);
 if(n==2||n==3)for(int j=0;j<8;j++)nums(150+j*140,450,t+.26*j,j+(n==3?10:0),.276);
 if(n==3)band("Attention and transformation",t+1.18);
 if(n==4)ring(1130,310,78,71,t+1.39);
}
void dog8(int n){
 desk(pine);head(prompt8,166,53);
 Words reply={"You","could","name","him","Spot","."};for(int j=0;j<n;j++){
 double u=vector<double>{136.49,161.4,165.06,167.55,190.6,200.78}[j];if(T<u)continue;
 enter(163+191*j,336,u);tile(0,0,reply[j],174,j==n-1?butter:white,109,48);end();}
}
void pairs8(int m,double t){
 desk(indigo);head(m==0?"Same last token":"Different updated vectors");for(int i=0;i<2;i++){double y=311+162*i,u=t+i*1.72;
 if(T<u)continue;enter(645,y,u);tile(-313,0,i?"What should I eat for dinner":"What should I name my new dog",568,white,98,36);tile(44,0,"?",99,butter,97,62);end();if(m)nums(984,y,u,i+2,.88);}
}
vector<double> starts={0,3.7,8.24,12.43,19.94,22.26,24.9,30.1,35.7,42.23,47.5,50.94,57.82,61.76,65.05,72.1,76.75,82.25,86.52,91.16,96.28,100,111,118.16,122.85,125.94,136.34,141.65,147.41,155.11,159.14,163.84,166.06,171.25,178.26,181.63,189.98,196.92,204.88,209},wipes={19.94,61.76,91.16,122.85};
void draw(int k,double t){switch(k){
case 0:{slide("Ask a","question","Process the whole prompt",t,teal);net(925,350,1,t);}break;
case 1:{chat("What comes next?","What should I name my new dog?", "",t,12,"How does the answer begin?",5.32);}break;
case 2:{desk(grape);head("A simplified example");row({"one","word","per","token"},343,t,.57);band("Real words can split into pieces",10.1);}break;
case 3:{chat("Your message",prompt8,"",t,20,"Four steps before the first word",16.98,teal);}break;
case 4:{question8(0,t);}break;
case 5:{question8(1,t-.75);}break;
case 6:{question8(2,t-.97);band("Each token has a starting meaning",27);}break;
case 7:{question8(3,t-.96);}break;
case 8:{desk(teal);head("Use information from earlier tokens");row(tokens8,354,t,.08,7);for(int i=0;i<7;i++)linkTo(1130,150+140*i,428,84-i*9,t+.37*i,accents[i%6],5);band("Update each vector",39.6,cream,585);}break;
case 9:{question8(4,42.32);band("The question mark",45.5);}break;
case 10:{slide("The starting","vector","Question mark",t);tile(914,273,"?",145,butter,133,84);nums(917,469,48.97,0,.99);}break;
case 11:{desk(teal);head("Pass through the layers");row({"name","my","new","dog","?"},309,t,.23,4);nums(643,474,53.1,2,1.23);band("Now it reflects a question about a dog",55.1,mint,597);}break;
case 12:{desk(indigo);head(prompt8,174,56);tile(287,383,"?",180,butter,160,90);arrow(458,382,140,0,white);nums(900,380,58.3,2,1.01);band("The updated vector carries context",59.65);}break;
case 13:{pairs8(0,t);}break;
case 14:{pairs8(1,64.1);band("Different words come before the “?”",68.4,mint,606);}break;
case 15:{slide("Naming","a dog","Updated vector for “?”",t,teal);nums(917,363,t+1.1,2,1.07);}break;
case 16:{slide("Choosing","dinner","Updated vector for “?”",t);nums(917,363,t+1.1,3,1.07);}break;
case 17:{pairs8(1,t-.5);band("Why does that matter?",84.33,cream,613);}break;
case 18:{desk(ocean);head("Predict the first answer token");nums(347,350,t,2);arrow(602,350,151,0,cream);reveal("___",968,349,301,88.61,butter);band("Use the final prompt token’s vector",89.24);}break;
case 19:{desk(indigo);head("Both phrases end with “and”");row({"peanut butter","and"},303,t,.45,1);row({"salt","and"},470,93.95,.58,1);}break;
case 20:{desk(pine);head("Two contexts for “and”");for(int i=0;i<2;i++){tile(335,310+172*i,i?"salt and":"peanut butter and",497,white);nums(919,310+172*i,t+i*1.49,i+5);}}break;
case 21:{desk(grape);head("What would you predict?");tile(358,310,"peanut butter and",530,cream);tile(358,468,"salt and",530,cream);for(int j=0;j<2;j++)arrow(667,310+158*j,103,0,white);reveal("jelly",974,310,326,104.01,mint);reveal("pepper",974,468,326,108.01,butter);band("Learned patterns",101.31,lav,596);}break;
case 22:{desk(ocean);head("Context changes the odds");row({"peanut butter","and","jelly"},343,t,.53,2);linkTo(1013,267,418,53,114.25);band("Add the choice. Predict again.",115.18);}break;
case 23:{steps("What counts as context?",{"Your question","The reply so far"},{118.32,120.47},t);}break;
case 24:{chat("No answer tokens yet",prompt8,"",t,132,"Which token will come first?",124.07);}break;
case 25:{predict8(false);}break;
case 26:{dog8(1);band("“You” is now the last token",138.27);}break;
case 27:{desk(indigo);head("What does “You” carry?");tile(326,353,"Your question",470,white);tile(929,353,"The reply so far",470,mint);txt("+",629,352,64,butter,HEAVY);band("Together they supply the context",145.4);}break;
case 28:{dog8(1);arrow(301,341,190,0,cream);nums(800,341,150.1,3);band("Question + “You”",151.31);}break;
case 29:{slide("Now predict","what follows","You ___",t);nums(914,337,t+.31,3);}break;
case 30:{dog8(2);band("Add the next token",160.5);}break;
case 31:{dog8(3);}break;
case 32:{dog8(4);band("Each choice adds context",169.36);}break;
case 33:{dog8(4);ring(736,336,110,76,t);nums(736,516,174.22,9);linkTo(166,736,242,-24,175.4);}break;
case 34:{desk(grape);head("What fits now?");tile(640,355,"You could name him ___",940,cream,148,68);band("A dog name is likely",179.14);}break;
case 35:{predict8(true);}break;
case 36:{dog8(5);band("Another run could choose differently",193.5);}break;
case 37:{dog8(6);if(T>=202.63)band("End-of-answer token",202.6,mint);}break;
case 38:{desk(teal);head("Reply complete");balloon(638,357,847,"You could name him Spot.",mint,55);band("Stop generating",206.22);}break;
case 39:{ending("One token at a time.","The whole run is inference.","Prompt → prediction → reply",t);}break;
}}
