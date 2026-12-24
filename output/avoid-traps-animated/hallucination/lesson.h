void music1(double t){
 push(928,335,1.07,-9);dot(0,0,165,ink);for(int j=0;j<12;j++){dot(0,0,150-j*8,j%2?dark:0x3c3358);}
 push(0,0,1,T*64);dot(0,0,65,mint,ink);dot(0,0,12,cream,ink);dot(0,-37,14,teal);end();push(169,-149,1,23+4*sin(T));rr(0,93,24,219,7,cream,ink);rr(0,184,57,60,8,butter,ink);end();end();}
void evidence1(double t){
 desk(indigo);head("What makes the claim sound real?",163,56);
 Words a={"Stanford","1,200 students","18% better recall","Below 60 dB"};for(int i=0;i<4;i++){
 double u=vector<double>{29,33.3,36.5,40}[i],x=366+541*(i%2),y=306+i/2*138;
 if(T>=u){enter(x,y,u,i%2?1:-1);tile(0,0,a[i],498,accents[i],103,46);end();}}
 band("These are details from the fake study",29.72,cream);}
vector<double> starts={0,3.84,8.19,19.02,25.31,28.34,44.35,49.42,54.37,61.76,67.32,74.22,78.13,85.39,88.22,96.07,103.44,109.61,115.58,119.63,128.45,133.45,137.12,140.18,146.16,152.28,161.11,171.09},wipes={28.34,61.76,137.12};
void draw(int k,double t){switch(k){
case 0:{slide("Music while","studying?","Your hype playlist",t,teal);music1(t);}break;
case 1:{ask("You’re studying chemistry",{"Will my Spotify playlist help me study","or will it distract me?"},t,"What would you expect?",6);}break;
case 2:{desk(indigo);head("The chatbot replies");card(637,359,1064,272,"Great question!",{"A 2022 Stanford study of 1,200 students","found that familiar instrumental music","improved recall by 18%."},9.19,cream,-1,2.68);band("Can you trust the claim?",17.35);}break;
case 3:{desk(teal);head("The advice gets specific");dial(338,361,134,.54*e(19.5,2));card(856,366,611,238,"Volume",{"Keep it below 60 decibels."},19.73);band("Want help building a playlist?",22.93);}break;
case 4:{desk(brick);head("One problem");page(641,374,1.52,cream,-6);stamp("NO SUCH STUDY",640,365,25.81,russet,1.16);}break;
case 5:{evidence1(t);}break;
case 6:{desk(ocean);window(637,364,1034,449,"Search for the original paper");tile(632,293,"Stanford • Music and recall • 2022",923,ice);cursor(1064-139*e(45,1.1),323,.8);reveal("0 results found",636,450,611,46.14,peach,-1,53);}break;
case 7:{statement("Hallucination","An invented claim","It sounds true and turns out to be false.",t);}break;
case 8:{desk(teal);head("One invented detail can hide");row({"Real university","Real topic","Fake statistic"},347,t,1.38);ring(1013,347,196,92,58.64);band("Check the specific claim",59.53);}break;
case 9:{slide("How did it","sound so real?","Learned patterns",t);scrolls(930,363,1.03,t);}break;
case 10:{desk(pine);head("The shape of a research finding");paper(637,385,"Example structure",{"A study of …","Researchers found …","The results suggest …"},{67.45,68.66,70.05},774,40);stamp("WHERE’S THE PAPER?",805,561,71.98,brick,.77);}break;
case 11:{steps("Why hallucinations happen",{"Training text","Prediction","Helpfulness"},{74.57,75.63,76.7},t);}break;
case 12:{desk(indigo);head("1    Training text");scrolls(642,348,.93,t);chips({"Mistakes","Jokes","Lies"},{82.14,83.54,84.19});}break;
case 13:{slide("Patterns","get learned","Including errors",t,teal);net(925,365,.96,t);}break;
case 14:{desk(grape);head("2    Predict the next token");row({"A","study","found","that","…"},346,88.6,.92);linkTo(1084,188,432,54,93.14);band("What is likely to come next?",93.89,mint);}break;
case 15:{chat("3    Try to be helpful","Can you give me a study?","A 2022 study found…",t,98.37,"What if the model is unsure?",100.51,teal);}break;
case 16:{statement("Probable","doesn’t mean true.","A convincing sentence still needs evidence.",t);}break;
case 17:{desk(ocean);head("Two different questions");field(635,312,1099,"Prediction","What words are likely to follow?",t);field(635,458,1099,"Evidence","Does the claim hold up?",111.59,mint);band("Look for support",113.62);}break;
case 18:{slide("Can models","improve?","One study’s results",117.15);verifyT(931,375,1.04,t);}break;
case 19:{desk(pine);head("Hallucinations on one study’s questions",155,50);odds("2024",356,303,1,120.25,peach,593,1,"Baseline");odds("2026",356,435,.5,123.18,mint,593,1,"~ half");band("Only the tools and questions tested",125.1,cream);}break;
case 20:{slide("Check every","sentence?","That’s a lot of work",t);scrolls(911,372,1.08,t);}break;
case 21:{slide("Notice what","doesn’t add up","Then check it",t,teal);verifyT(922,366,1.08,t);}break;
case 22:{steps("Trace the claim",{"Notice","Find","Check"},{137.27,138.11,138.92},t,grape);}break;
case 23:{desk(ocean);head("1    Notice the claim");tile(640,342,"Music improved recall by 18%.",1053,cream,132,59);ring(1040,344,114,65,142.18,coral);band("That number needs a source",143.75);}break;
case 24:{slide("2    Find","the source","Open the original",t);bookT(914,369,1.05,"Original",mint,5);stamp("LINK ≠ PROOF",898,523,150.01,brick,.78);}break;
case 25:{desk(teal);head("3    Check the match");card(347,361,514,232,"Does it exist?",{"Can you open","the paper?"},t,cream,-1);card(921,361,514,232,"Does it support it?",{"Find the result","in the text."},155.99,mint,1);band("You need both.",158.49);}break;
case 26:{desk(indigo);head("Can’t find the source?");row({"False?","Unverified"},329,161.79,3.38);strike(359,330,327,163.6);band("Hold off on using the claim",166.94);}break;
case 27:{ending("Does something feel off?","Follow the claim.","Check the original source.",172.5);}break;
}}
