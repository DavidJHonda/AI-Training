#include "future.h"
void reviewsF(string h,double t){desk(indigo);head(h);Words a={"Arrived late","Won’t charge","Box crushed","Cable broke","Took weeks","Dented box"};int sorted[]={0,1,2,1,0,2};double p=e(t+.4,2.5);for(int j=0;j<3;j++)if(p>.14){enter(272+368*j,271,t+.96);tile(0,0,Words{"Delivery","Charging","Packaging"}[j],340,accents[j],67,34);end();}for(int j=0;j<6;j++){double x=mix(272+j%3*368,272+sorted[j]*368,p);tile(x,375+j/3*99+((j==3)?-11:(j==4?77:0))*sin(pi*p),a[j],332,cream,75,34);}band("Example review excerpts",t+2.83);}
void workF(bool stage,double t,double u){pairT(stage?"2    Judgment and decisions":"1    Routine work","Before AI",stage?Words{"Investigate causes","Compare fixes"}:Words{"Read all 500","Group and summarize"},"With AI",stage?Words{"AI suggests options","You evaluate them"}:Words{"AI groups and drafts","You check the work"},t,u,"Same assignment. Same responsibility.",119.84,stage?teal:indigo);}
vector<double> starts={0,4.54,12.94,18.88,27.24,40.34,44.24,53.32,58.75,64.82,69.52,74.03,79.04,85.21,91.52,99.14,107.72,114.85,119.84,128.78,135.42,141.1,145.82,150.39,154.94,159.72,167.94,174.52,179.18,183.5,192.7,200.8,208.14,214.16,219.89,226.88,234.42,243.4},wipes={40.34,135.42,179.18};
void draw(int k,double t){switch(k){
case 0:{slide("After school","Your first job","What will it be like?",t,teal);bookT(916,374,1.03,"Diploma",cream,-6);}break;
case 1:{slide("AI and","your career","What’s changing?",t,grape);motor(928,373,.95,t);}break;
case 2:{desk(indigo);head("Look inside a job");folder(640,315,.68,"Job",t);row({"Read reviews","Compare ideas","Choose a fix"},549,15.2,.81);}break;
case 3:{desk(teal);head("The same job titles");row({"Entrepreneur","Teacher","Lawyer"},347,t+.63,.82);band("Different daily tasks",23.74);}break;
case 4:{pairT("Two questions for your career","The tool",{"What can AI do well?"},"Your knowledge",{"What can you judge?"},30.31,35.31,"Both matter.",38,grape);}break;
case 5:{slide("Your first","assignment","A new product",t);folder(929,390,.96,"Feedback",t);}break;
case 6:{chat("Your manager","We’re getting bad customer feedback.","Read the last 500 reviews.",t,48.71,"What’s happening? How do we fix it?",50.75);}break;
case 7:{pairT("Two stages","1   Routine work",{"What are people saying?"},"2   Judgment",{"What should we do?"},t+.15,55.7);}break;
case 8:{reviewsF("Before AI  /  You group the complaints",60.4);}break;
case 9:{desk(teal);head("Track and summarize");card(323,371,445,252,"Spreadsheet",{"Delivery    2","Packaging  2","Charging    2"},t);linkTo(561,735,355,-46,66.18);card(961,374,406,245,"Your summary",{"Three issues","stand out."},66.78,mint);band("Example from six reviews",67.64);}break;
case 10:{reviewsF("With AI  /  The tool groups reviews",70);}break;
case 11:{slide("AI drafts.","You check.","Go back to the reviews.",t);verifyT(935,365,1,t);}break;
case 12:{pairT("Does the draft match the review?","Customer",{"The cable broke."},"Draft summary",{"The battery failed."},t,80.66,"Investigate the mismatch.",82.83,grape);}break;
case 13:{workF(false,t,87.14);}break;
case 14:{slide("Stage 2","Judgment","What should we do?",t,teal);targetF(914,385,.87,t);}break;
case 15:{steps("Before AI",{"Find causes","Compare fixes","Recommend one"},{t,102.34,104.69},t);}break;
case 16:{workF(true,107.72,108.47);}break;
case 17:{slide("Your call","Your reasons","What do you recommend?",t);pencil(925,375,1.72,29+8*sin(T));}break;
case 18:{workF(true,108,109);}break;
case 19:{desk(teal);head("Where can you spend your time?");tile(267,324,"Organizing",384);tile(267,451,"Judgment",384);progressT(839,324,641,.85-.63*e(t,3),peach);progressT(839,451,641,.25+.63*e(131,3),mint);band("Less sorting. More thinking.",133);}break;
case 20:{desk(indigo);head("Two ways AI changes work");row({"Automate","Augment"},362,138,1.65);band("Which is which?",140.38);}break;
case 21:{slide("Automate","Take over a step","AI handles the sorting.",t);motor(919,365,.93,t);}break;
case 22:{reviewsF("Automate  /  Sort and group",t);}break;
case 23:{slide("First draft","ready","Next comes judgment.",t,teal);page(931,374,1.8,cream,5);}break;
case 24:{slide("Augment","Help you do more","Explore more possibilities.",t,teal);net(925,368,.89,t);}break;
case 25:{pairT("Augment your recommendation","Possible causes",{"Loose connector?","Damaged cable?"},"Possible fixes",{"Change the design?","Try a stronger cable?"},161.19,164.83,"Compare options.",166);}break;
case 26:{desk(grape);head("Either way…");row({"Automate","Augment"},341,t,.86);band("One rule applies.",171.32);}break;
case 27:{slide("Your name","is on it.","You own the outcome.",t);bookT(929,371,1,"My report",butter,-5);}break;
case 28:{slide("What about","beginners?","How do you learn the job?",t,grape);folder(920,361,1,"First week",t);}break;
case 29:{desk(teal);head("Routine work is practice");card(642,358,939,225,"Customer review",{"I needed it Friday for my trip.","It came on Monday."},184.38);band("What matters to this customer?",189);}break;
case 30:{statement("If AI reads everything…","how will you learn?","A risk for beginners",t,grape);}break;
case 31:{statement("Productive already.","Knowledgeable yet?","Can you judge a proposed fix?",203.2);}break;
case 32:{slide("Is that fix","any good?","You need experience.",t);verifyT(924,362,1,t);}break;
case 33:{slide("Change how","you practice.","Read a sample yourself.",216.23,teal);scrolls(919,370,.97,t);}break;
case 34:{desk(teal);head("Start with the actual reviews");card(636,362,965,235,"Your notes",{"The delivery missed a deadline.","The customer needed it for a trip."},222.15);band("Write first. Then look at the AI summary.",224.17);}break;
case 35:{pairT("Compare your notes","You noticed",{"A missed deadline"},"AI noticed",{"Repeated delays"},t,228.13,"What did each of you miss?",230,grape);}break;
case 36:{slide("Build your","expertise","Practice at school.",237);bookT(921,374,1.07,"My notes",mint,6);}break;
case 37:{ending("AI is changing work.","Learning takes practice.","That part is yours.",245);}break;
}}
