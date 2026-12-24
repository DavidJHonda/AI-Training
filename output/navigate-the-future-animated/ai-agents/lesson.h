void layoutF(double t,double x,double y,double z){push(x,y,z);window(0,0,780,398,"Course lesson");rr(0,-98,730,52,6,indigo);txt("Be Smarter Than the Tool",0,-98,30,cream,HEAVY);txt("Watch the lesson",-202,-33,32);double p=e(t,1.8);double w=716-p*311;rr(-358+w/2,85,w,161,11,teal);path(-379+w/2,47);L(-379+w/2,123);L(-317+w/2,85);paint(cream);if(p>.97){txt("Transcript",219,-32,31);for(int i=0;i<5;i++){rr(216,20+33*i,269,22,3,i==int(T)%5?butter:cream);line(103,19+33*i,299+27*sin(i),19+33*i,ink,5);}}end();}
void loopF(double t,int n,string foot){desk(indigo);head("How an agent works");Words a={"Goal","Plan","Act","Check"};for(int j=0;j<4;j++){double x=213+285*j;tile(x,334,a[j],231,j==n?butter:cream,105,49);if(j!=3){line(x+122,334,x+159,334,cream,5);path(x+145,320);L(x+160,334);L(x+145,348);stroke(cream,5);}}if(n==4){linkTo(1068,498,408,76,t+.5);if(T>t+1.36){path(520,400);L(491,403);L(500,433);stroke(butter,7);}}else if(n>=0)cursor(219+285*n,443-56*e(t),.9);band(foot,t+.32,mint);}
vector<double> starts={0,6.46,13.56,19.66,23.34,27.82,35.16,42.42,46.22,54.7,59.64,66.62,78,84.04,93.42,102.1,109.46,114.6,122.1,131.32,135.5,142.62,147,153.32,160.74,167.88,175.66,182.86,190.53,196.81},wipes={59.64,142.62};
void draw(int k,double t){switch(k){
case 0:{chat("A standard chatbot","How can I fix my layout?","Here’s what I’d try…",.45,3);}break;
case 1:{slide("An AI agent","takes action.","Give it a specific job.",t,teal);motor(927,369,.96,t);}break;
case 2:{desk(indigo);head("This very course");layoutF(16,640,423,.98);}break;
case 3:{slide("A custom","layout","Who writes the code?",t,grape);bookT(920,362,.97,"< code >",mint,4);}break;
case 4:{desk(teal);head("We used coding agents");row({"ChatGPT","Claude"},363,24.1,1.5);band("We described what we wanted.",26.3);}break;
case 5:{ask("In plain English",{"Put the transcript next to the video","so students can follow along."},t,"An example request",31.37);}break;
case 6:{steps("The agent goes to work",{"Find the file","Edit the code","Test the layout"},{t,37.17,39.19},t,teal);}break;
case 7:{slide("Publish?","Hold on.","Time for a human review.",t);verifyT(925,376,.96,t);}break;
case 8:{desk(indigo);head("Does the layout work?");layoutF(47,640,353,.78);band("Can students follow along?",51.15);}break;
case 9:{slide("We’re still","the editors.","Coding is one example.",t,teal);pencil(932,381,1.5,30+7*sin(T));}break;
case 10:{desk(grape);head("What else can agents do?");row({"Coding","Research","Service","Office work"},360,60.5,.87);band("Routine tasks across industries",64.35);}break;
case 11:{desk(indigo);head(T<72.6?"Programmers did each step":"A coding agent can do all three");Words a={"Write code","Test it","Fix bugs"};for(int j=0;j<3;j++){enter(267+373*j,349,66.62+j*1.5);tile(0,0,a[j],338,T>73+j?mint:cream);end();if(T>73+j)tick(267+j*373,456,1.68,mint);}band("A person can still review the work.",76);}break;
case 12:{slide("Price","research","One site at a time",t,grape);scrolls(928,361,.89,t);}break;
case 13:{desk(teal);head("Compare the same product");for(int j=0;j<3;j++){double x=268+j*372;enter(x,360,t+j*1.07);window(0,0,333,212,Words{"Site A","Site B","Site C"}[j]);txt(Words{"$42","$36","$49"}[j],0,26,65);end();}ring(640,386,99,54,89.53);band("A comparison for the sales team",90.57);}break;
case 14:{desk(indigo);head("Customer service");handset(301,400,.83,"Calls",{"On a call"},96.14);handset(978,400,.83,"Chat",{"Any update?"},97.17,peach,4);if(T>98.73){enter(641,401,98.73);motor(0,0,.67,t);end();}}break;
case 15:{chat("Where’s my package?","Can I get a delivery update?","I’ll check your order and tracking.",t,104.2,"It’s out for delivery.",107.55,teal);}break;
case 16:{slide("The weekly","presentation","Copy the sales figures",t);folder(925,378,1,"Sales",t);}break;
case 17:{desk(teal);head("From spreadsheet to slides");card(314,367,420,271,"Weekly sales",{"Mon     18","Tue      24","Wed     32"},t);linkTo(542,743,370,-36,117.54);if(T>118.4){enter(951,369,118.4);label(0,0,383,256,13,cream);for(int j=0;j<3;j++){double h=(78+j*32)*e(118.5,2);rr(-82+j*82,81-h/2,60,h+1,4,accents[j],ink,4);}end();}band("Updated for the team",120);}break;
case 18:{desk(indigo);head("What can an agent take on?");for(int j=0;j<3;j++){double y=283+j*106;tile(641,y,Words{"Check prices","Look up tracking","Update slides"}[j],683);if(T>124+j*1.6)tick(894,y,1.35);}band("Routine work takes time.",128.72,mint,589);}break;
case 19:{slide("A bigger","question","What about the job?",t,grape);clockFace(921,376,1.04,T*.21);}break;
case 20:{statement("If agents do the tasks…","what happens to the people?","Think about a job you know.",138.34,grape);}break;
case 21:{loopF(t,-1,"What happens after you ask?");}break;
case 22:{loopF(t,0,"You define the outcome.");}break;
case 23:{loopF(t,1,"The agent breaks the goal into steps.");}break;
case 24:{loopF(t,2,"It selects a tool and takes a step.");}break;
case 25:{loopF(t,3,"Did the result meet your goal?");}break;
case 26:{loopF(t,4,"If the check fails, the plan changes.");}break;
case 27:{desk(teal);head("The agent can…");row({"Finish the task","Retry a step","Ask for help"},350,184.45,1.66);band("You set the limits.",189.44);}break;
case 28:{slide("You judge","the result.","Your name goes on it.",t);tickbox(923,360,1.14,193.8);}break;
case 29:{ending("You ask. It acts.","You make it better.","The final call is yours.",t);}break;
}}
