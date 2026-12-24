
void route(double t){
 for(int j=0;j<7;j++)rr(640,262+j*37,65,31,4,peach,ink,3);
 double a=e(t+.45,1.43),b=e(t+2.77,1.26),c=e(t+4,1.28);
 double y=374-151*b;line(207,374,207+a*334,374,cream,9);
 if(b>.01)line(541,374,541,y,butter,9);if(c>.001)line(541,y,541+c*514,y,butter,9);
 if(T>t+5.26)line(1055,y,1055,y+151*e(t+5.26,1.4),butter,9);
 dot(207,374,29,mint,ink,5);dot(1055,374,29,peach,ink,5);dot(207+a*334+c*514,y+151*e(t+5.26,1.4),17,butter,ink,5);}
void oldpc(double x,double y,double s,double u){
 push(x,y,s);label(0,0,376,309,19,cream);rr(0,-25,322,206,17,dark,ink);for(int j=0;j<5;j++)if(T<u&&T>u-6+j*.65)rr(-116+17*j,-89+32*j,49+34*j,11,4,mint);if(T>=u){if(u>35){for(int j=-1;j<=1;j++){enter(j*91,-34,u+.26*(j+1));rr(0,0,62,71,6,accents[j+1],white);end();}cursor(104-95*e(u,2),62-71*e(u,2),.7);}else writeIn("READY",0,-27,52,226,u,.9,mint,MONO);}
 dot(-140,114,12,mint,ink);rr(78,115,135,11,4,ink);end();}
void quad(double t,bool practice){
 desk(practice?teal:indigo);head(practice?"Four ways to practice":"Who thinks creatively?",144,50);
 Words h=practice?Words{"Generate before judging","Ask “What if?”","Connect unrelated things","Step away and return"}:Words{"Lawyer","Entrepreneur","Engineer","Doctor"};
 Words sub=practice?Words{"List even the bad ideas.","Reverse one rule.","Borrow a pattern.","Switch tasks for a while."}:Words{"Same case, new strategy","An overlooked need","A way around a roadblock","A missed diagnosis"};
 Words ex=practice?Words{"Try more than the obvious.","What if the audience moves?","A movie trailer for a play","Return with fresh eyes."}:Words{"Review the same facts.","Find a new way to meet it.","Redesign the solution.","Look again at the symptoms."};
 vector<double>a=practice?vector<double>{130.41,143.49,153.62,164.52}:vector<double>{65.52,74.37,81.65,89.62};
 for(int j=0;j<4;j++){double x=348+581*(j%2),y=297+222*(j/2);bool active=T>=a[j]&&(j==3||T<a[j+1]);
 enter(x,y,t+.53*j);label(0,0,541,195,13,active?butter:cream,4,6);
 if(active){
 double p=T-a[j];push(221,-53,.38);
 if(practice){if(j==0){for(int n=0;n<3;n++)page(-36+31*n,0,.47,accents[n],-17+13*n+9*sin(T+n));}
 if(j==1){push(0,0,1,180*e(a[j]+3,1));arrow(-67,0,125,0,ink,12);end();}
 if(j==2){dot(-40+26*e(a[j]+5,2),0,42,sky,ink);dot(41-26*e(a[j]+5,2),0,42,peach,ink);}
 if(j==3)clockFace(0,0,.45,.3*p);}
 else{if(j==0)glass(-6,-7,.48,21*sin(T));if(j==1)bars(0,23,.22,e(a[j],3));if(j==2)cog(0,0,.69,sky,T*36);if(j==3){rr(0,0,108,33,5,brick);rr(0,0,33,108,5,brick);}}
 end();}
 if(T<a[j]){txt(h[j],0,0,39,ink,HEAVY,489);}else{txt(h[j],active?-29:0,-53,35,ink,HEAVY,active?412:494);line(-221,-21,221,-21,ink,3);
 writeIn(sub[j],0,13,32,492,a[j]+1.2);writeIn(ex[j],0,61,31,492,a[j]+(practice?6:3.7),.74,indigo);if(active&&practice){double u=e(a[j]+8,1.25);if(u>0)line(-152,84,-152+304*u,84,brick,5);}}
 end();}}

vector<double> starts={0,7.61,19.91,28.11,35.51,44.47,51.81,60.19,97.16,104.12,112.39,119.01,125.57,176.03,180.42},wipes={19.91,44.47,60.19,125.57};
void draw(int k,double t){switch(k){
case 0:{desk(grape);head("Someone just said…");push(638,377,1+.16*e(1.5,1.22),-4);balloon(0,0,542,"Good idea!",butter,64);end();band("What did you notice?",5.31,mint);}break;
case 1:{desk(pine);head("Find another way through");route(t);band("Question the obvious route",15.85);}break;
case 2:{desk(indigo);head("Who thinks creatively?");paper(319,424,"Creative work",{"Art","Writing","Music"},{21.3,22.57,23.8},483);if(T>=24.77){enter(905,395,24.79);cog(0,-44,1.32,butter,T*31);tile(0,118,"Problem solvers",474,mint);end();}}break;
case 3:{slide("A different","angle","Personal computers",31.42,ocean);oldpc(917,371,1,t);}break;
case 4:{desk(teal);head("What if it were simpler?");oldpc(642,373,.92,40.23);band("Personal. Easy to use.",41.68);}break;
case 5:{slide("What are","we missing?","Look for a gap",45.44);for(int j=0;j<9;j++){double x=920+(j%3-1)*117,y=360+(j/3-1)*117;if(j==4){if(T<48.31)continue;enter(x+213*(1-e(48.36,1.6)),y,48.37);tile(0,0,"?",102,butter,102,58);end();}else rr(x,y,103,103,12,lav,ink,6);}}break;
case 6:{desk(pine);head("Creativity");row({"Job title","Personality trait","Habit of thinking"},351,t,1.33,2);strike(266,352,260,53.2);strike(638,352,321,54.58);band("When the standard answer falls short",56.45);}break;
case 7:{quad(t,false);}break;
case 8:{desk(ocean);head("What made the difference?");route(t);band("The habit of looking again",100.63);}break;
case 9:{chat("A prompt in seconds","How can we publicize a school play?","Put up posters around school.",t,106.54,"A starting point",109.16,indigo);}break;
case 10:{desk(pine);head("What’s missing?");note(335,361,"Posters","One location",peach,-4,396);if(T>113.81)arrow(562,362,142*e(113.86,1),0,cream,7);if(T>115.23){enter(938,374,115.24);note(0,0,"Audio trailers","School radio",mint,3,396);end();}band("Choose a direction",116.88);}break;
case 11:{slide("Build the","habit.","Practice daily",121.41,berry);pencil(920,410,1.48,32-12*sin(T*2));writeIn("What if…",916,561,52,403,t+1,2,white,HAND);}break;
case 12:{quad(t,true);}break;
case 13:{desk(grape);head("More options");row({"Posters","Audio trailers","A live scene"},350,t,.42);if(T>178.41)ring(642,351,177,76,178.46);band("Which one fits?",178.72);}break;
case 14:{ending("AI widens the options.","You still pick","the better angle.",t);}break;
}}
