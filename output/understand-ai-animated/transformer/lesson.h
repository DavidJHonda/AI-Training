#include "context.h"
void lightpair(bool pron,double t,double u,double v,double w){
 desk(pron?indigo:ocean);head(pron?"What does “it” refer to?":"Two meanings of “light”");
 for(int j=0;j<2;j++){double a=j?u:t,b=j?w:v,y=310+j*173;
 if(T<a)continue;enter(477,y,a);tile(0,0,pron?(j?"The milk was fresh, so the cat drank it.":"The cat was thirsty, so it drank the milk."):(j?"The empty suitcase felt light.":"Please turn on the light."),796,cream,107,42);end();
 if(T>b){arrow(892,y,61,0,butter);reveal(pron?(j?"milk":"cat"):(j?"not heavy":"brightness"),1090,y,242,b,j?peach:mint,0,39);}
 }}
void wordorder(bool pos,double t){
 desk(indigo);head(pos?"Add position information":"Same words, different events");
 for(int j=0;j<2;j++){double y=pos?332+j*191:307+j*167,u=t+j*1.34;
 row(j?Words{"man","bites","dog"}:Words{"dog","bites","man"},y,u,.33,1,934);
 if(pos)for(int i=0;i<3;i++){double x=640+311*(i-1),z=246.1+i*.93+j*.2;if(T>=z){enter(x,y-58,z);dot(0,0,34,mint,ink);txt(to_string(i+1),0,0,35,ink,HEAVY);end();}}}
}
vector<double> starts={0,5.6,10.3,16.6,22.3,28.4,38.4,43,47.1,57.69,66.45,74.55,79.1,83.43,93.62,98.2,104.6,111,115.27,127.45,136.5,141.7,148,151.68,157.25,161.1,164.8,171.89,182.75,193.86,198.86,205.7,211.3,220.6,224.25,230.19,242.2,254.17,258.6},wipes={22.3,74.55,111,161.1,220.6};
void draw(int k,double t){switch(k){
case 0:{chat("ChatGPT","Can you help with my essay?","Sure. What’s your main idea?",t,3);}break;
case 1:{tokenLine("unbelievable",{"un","belie","vable"},t,"Tokens");}break;
case 2:{slide("Embedding","Starting meaning","A row of numbers",t,teal);nums(924,358,11.7);}break;
case 3:{desk(indigo);head("Let’s use whole words");row({"The","cat","fell","asleep."},352,t,.47);band("Two problems",20.65);}break;
case 4:{desk(teal);head("What could change the meaning?");note(333,350,"1    Same word","light",butter,-4,466);note(942,350,"2    Pronouns","it",mint,4,466);ring(330,350,283,143,23.9);band("Look at the sentence",26.6);}break;
case 5:{lightpair(false,t,33.7,31.8,36.6);}break;
case 6:{desk(grape);head("Which “light” do you mean?");tile(640,298,"light",343,butter);linkTo(613,326,358,91,39);linkTo(667,953,358,91,39.8);chips({"Brightness","Weight"},{39.5,40.3},536);}break;
case 7:{desk(teal);head("What could change the meaning?");note(333,350,"1    Same word","light",butter,-4,466);note(942,350,"2    Pronouns","it",mint,4,466);ring(947,350,284,140,43.7);band("What does “it” refer to?",45.43);}break;
case 8:{lightpair(true,t,52.7,50.9,56.32);}break;
case 9:{desk(ocean);head("Which one does “it” point to?");row({"cat","milk","it"},378,t,.54);linkTo(1013,267,306,-72,60.9);linkTo(1013,640,452,52,62.9,mint);band("Look at the rest of the sentence",63.78);}break;
case 10:{panel("Surrounding words give clues",{"turn on","light","brightness"},{"empty suitcase","light","not heavy"},t,69.3,71.24,"People connect these quickly");}break;
case 11:{slide("Earlier AI","read in order","Keeping track was hard",t);scrolls(939,394,1,t);}break;
case 12:{desk(pine);head("One word at a time");row({"The","tired","cat","sat","…"},360,t,.69);}break;
case 13:{sentence(83.81,0);if(T>=90.2)band("Several words separate “cat” and “it”",90.2,butter,609);}break;
case 14:{slide("Longer text,","harder to track","Can the link survive?",t,brick);for(int i=0;i<7;i++){double x=743+(i%4)*130,y=i<4?291:433;dot(x,y,39,accents[i%6],ink);if(i>0&&i<4)line(x-90,y,x-40,y,white,6);}linkTo(1002,743,391,-55,95.2);cross(868,336,1.45);}break;
case 15:{slide("A new","architecture","2017",100.65,teal);paper(921,373,"Research paper",{"Eight researchers","Google"},{102.92,103.9},469);}break;
case 16:{desk(indigo);head("Attention Is All You Need");page(354,384,1.4,white,-4);arrow(522,374,119,0,cream);reveal("Transformer",911,367,458,107.6,mint,0,52);band("The T in ChatGPT",109);}break;
case 17:{slide("Transformer","A different design","Process the prompt",t);net(924,376,1,t);}break;
case 18:{sentence(115.8,1,121.94);if(T>=123.2)band("“It” can draw on “cat”",123.2,butter,609);}break;
case 19:{desk(teal);head("Which words matter most?");row({"cat","sat","mat","rainstorm","it"},344,t,.4);linkTo(1088,192,272,-50,130.45);nums(642,535,133.3);}break;
case 20:{desk(indigo);head("Two operations");weights(634,368,.9,t);chips({"Attention","Transformation"},{137.75,139.42});}break;
case 21:{desk(pine);head("Attention weighs information");row({"cat","mat","rainstorm","it"},330,t,.27);linkTo(1060,500,400,30,143.2,cream,3);linkTo(1060,220,399,92,144.71,butter,12);band("Blend information into “it”",146.35);}break;
case 22:{desk(indigo);head("Follow the connection");tile(300,329,"cat",313,mint);tile(974,329,"it",313,butter);linkTo(971,303,258,-49,148.5);nums(978,479,149.57,3,.8);}break;
case 23:{slide("Transformation","Process the blend","Use learned patterns",t,ocean);cog(926,294,1.27,mint,T*35);nums(928,505,154.27,2);}break;
case 24:{desk(grape);head("Each token gets an update");row({"The","tired","cat","sat"},306,t,.21);for(int i=0;i<4;i++)nums(220+i*280,467,t+.39*i,i,.48);}break;
case 25:{slide("Which meaning","fits here?","Look for the clues",t);glass(880+92*e(162.3,2),340,1.34);}break;
case 26:{lightpair(false,t,168.79,167.36,170.88);}break;
case 27:{desk(ocean);head("Watch the clues");row({"turn on","light","brightness"},320,t,.47);linkTo(269,638,256,-42,172.8);linkTo(638,1011,256,-42,175.1,mint);row({"empty","light","not heavy"},487,178.6,.42);linkTo(267,640,550,45,179.6);linkTo(640,1013,550,45,180.6,mint);}break;
case 28:{lightpair(true,183.54,189.7,188.4,192.67);}break;
case 29:{desk(grape);head("The pronoun stays the same");row({"cat","milk","it"},359,t,.24,2);if(T<196.42)linkTo(1013,267,284,-52,194.51);else linkTo(1013,640,437,57,196.42,mint);band(T<196.42?"Thirsty cat":"Fresh milk",194.67);}break;
case 30:{desk(indigo);head("How context changes meaning");row({"Attention","Transformation"},312,t,1.5);nums(640,476,202.1,4,1.26);band("An updated vector",203,mint,597);}break;
case 31:{sentence(205.97,1,206.88);linkTo(860,199,227,-25,208.04,mint);linkTo(1080,641,456,0,209.5);}break;
case 32:{chat("Read the situation","My bus left without me. Just great.","“Great” could be sarcastic here.",t,215.4,"More than the literal words",217.5);}break;
case 33:{slide("The same words,","a different story","Order matters",t,pine);note(920,358,"dog   man   bites","Which came first?",mint,5,492);}break;
case 34:{wordorder(false,225.87);}break;
case 35:{desk(grape);head("Without position information");for(int j=0;j<3;j++){double x=274+j*365+33*sin(T*1.3+j);push(x,320+31*cos(T+j*4),1,sin(T+j)*7);tile(0,0,Words{"bites","dog","man"}[j],268,accents[j]);nums(0,106,232.23,j,.54);end();}band("Who bit whom?",237.8,butter,583);}break;
case 36:{wordorder(true,242.42);band("Positional encoding",249.45,cream,612);}break;
case 37:{desk(pine);head("Track the order");row({"1     dog","2     bites","3     man"},354,t,.55);band("Each token has a place",256);}break;
case 38:{ending("Attention Is All You Need","Relationships between words","Context helps interpret your message",259.7);}break;
}}
