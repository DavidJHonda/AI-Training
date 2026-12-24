void shot(double t,bool final){
 desk(ocean);head(final?"Adjust the shot":"Try a shot");line(91,590,1180,590,cream,7);rr(1095,412,23,349,5,cream,ink);
 double p=e(t+.25,1.72),x=mix(211,final?953:729,p),y=mix(506,final?310:541,p)-4*p*(1-p)*(final?141:237);
 if(!final)y-=68*beat(t+1.97,.76);if(final)y+=194*e(t+1.99,.56);
 for(int j=0;j<14;j++){double u=j/14.;if(u<p)dot(mix(211,final?953:729,u),mix(506,final?310:541,u)-4*u*(1-u)*(final?141:237),5,white);}
 push(x,y,1,p*260);dot(0,0,45,peach,ink);line(0,-44,0,44);line(-44,0,44,0);for(int h:{-1,1}){path(h*26,-35);Q(0,0,h*26,35);stroke();}end();
 for(int j=-2;j<=2;j++)line(953+35*j,316,953+25*j,410,cream,5);rr(954,314,183,16,6,coral,ink);rr(1061,283,29,178,6,white,ink);}
void tuning(string a,string b,double t,C c){slide(a,b,"Training phase",t,c);weights(926,345,1,t);}
vector<double> starts={0,3.1,9,12.9,15.65,19,23.6,27.6,35.1,45.5,59,70.2,74.9,86.6,92.6,101.2,109.45,116,120.5,129.2,132,138,143.2,151.2,157.65,167.2,172.1,179.1,187.3,193.8},wipes={23.6,59,101.2,129.2,151.2};
void draw(int k,double t){switch(k){
case 0:{slide("How did AI","learn this?","Explain chemistry",t);lab(921,348,1.16,t);}break;
case 1:{desk(teal);monitor(329,345,.98,"Code","return x + y",3.2);paper(919,348,"Essay draft",{"Make a claim","Add evidence","Revise"},{4.1,5.4,6.6},479);band("How did it learn?",7.4);}break;
case 2:{shot(t,false);}break;
case 3:{shot(t,true);}break;
case 4:{slide("One attempt","after another","Learning from feedback",t);net(937,370,1,t);}break;
case 5:{steps("From setup to a working model",{"Prepare","Train","Use"},{19,20.2,21.6},t);}break;
case 6:{slide("First, build","the model","1    Set up the system",t,pine);net(925,355,1.04,t);}break;
case 7:{slide("Give the weights","starting values","Training adjusts them",30.5);weights(934,370,1.1,31.25);}break;
case 8:{desk(teal);head("2    Gather examples");scrolls(636,345,.9,t);chips({"Books & websites","Chats & code","Images, audio & video"},{36.9,39,40.7});}break;
case 9:{if(T<48.6){desk(grape);head("Training builds different abilities");net(640,394,1,t);}else steps("Three training phases",{"Pre-training","Instruction tuning","Preference tuning"},{48.7,51.8,55.4},t,grape);row({"Patterns","Follow requests","Improve replies"},575,50.2,3.45);}break;
case 10:{desk(indigo);head("The training loop");row({"Guess","Check","Adjust"},359,62.4,.86);linkTo(1013,267,433,64,65.3);band("Different examples and feedback",66.4);}break;
case 11:{desk(teal);head("Try the next word");tile(640,341,"peanut butter and ___",888,cream,133,66);band("What would you guess?",71.5);}break;
case 12:{desk(indigo);head("Peanut butter and ___");field(635,301,937,"Guess","cloud",77.1,peach);field(635,451,937,"Example","jelly",81.24,mint);if(T>=83)cross(1049,301,1.25);band("Compare the prediction with the example",83.7);}break;
case 13:{desk(ocean);head("Adjust the weights");weights(340,380,.98,87.7);arrow(611,370,78,0,cream);txt("jelly",927,273,55,white,HEAVY);for(int j=0;j<6;j++){double h=52+j*16*e(88+.25*j,1.2);rr(771+61*j,478-h/2,45,h,7,mint,ink,4);}band("More likely in this context",90.2);}break;
case 14:{desk(grape);head("Next example");row({"Guess","Check","Adjust"},330,92.65,.76);linkTo(1013,267,412,72,95.1);band("Weights = internal numbers",96.5);}break;
case 15:{slide("1    Pre-training","Learn patterns","Huge amounts of text",104,ocean);scrolls(925,356,1.15,104.6);}break;
case 16:{desk(indigo);head("Patterns in language and code");row({"for","i","in","range","(3)",":"},312,109.5,.42);row({"One","two","three","four","five","…"},468,112,.48);band("Fluent text",114.4);}break;
case 17:{chat("After pre-training","List two study tips.","Studying is a skill you can develop.",t,117.3,"Did it follow the request?",118.6);}break;
case 18:{slide("Same weights,","new feedback","Keep adjusting",t,brick);weights(920,360,1.08,t);}break;
case 19:{slide("2    Instruction","tuning","Follow a request",t,teal);folder(920,385,1.04,"Q + A",t);}break;
case 20:{chat("A human example","List two study tips.","1. Quiz yourself.    2. Space out practice.",t,133.65,"Practice with pairs like this",135.8);}break;
case 21:{slide("Move toward","the example","Adjust the weights",t);weights(919,361,1.06,t);}break;
case 22:{chat("Does it help?","List two study tips.","1. Study.    2. Study some more.",t,144.6,"It followed the format. Is it useful?",147,teal);}break;
case 23:{slide("3    Preference","tuning","Learn from comparisons",t);paper(913,371,"Feedback",{"Clear?","Useful?","Accurate?"},{152,153.8,155.8},458);}break;
case 24:{desk(ocean);head("Which answer helps you study?");field(634,306,1099,"A","Just study harder.",157.8,peach);field(634,450,1099,"B","Close the book. Try a practice question.",159.65,mint);if(T>=162.3)tick(1132,448,1.21);band("Clear, useful and accurate",164.15);}break;
case 25:{slide("Favor replies","like the winner","Adjust the weights",t,pine);weights(931,374,1.09,t);}break;
case 26:{chat("One more check","What is 7 × 8?","The answer is 54.",t,173.5,"Confident and wrong.    7 × 8 = 56",175.9,brick);}break;
case 27:{slide("Training","is complete","Final weights",t);weights(917,332,1,t,true);stamp("FIXED",936,545,182.9,teal);}break;
case 28:{desk(teal);head("During a normal chat");note(319,371,"New context","in your message");weights(919,371,.97,t,true);band("The model’s weights stay fixed",190.7);}break;
case 29:{desk(indigo);head("Learn from examples and feedback");row({"Guess","Check","Adjust"},352,196.1,.62);linkTo(1013,267,431,60,197.89);band("Repeat",198.57,mint);}break;
}}
