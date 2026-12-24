Words dogs={"Spot","Max","Buddy","Rex","Biscuit","Others"};
int vals[][6]={{36,21,15,6,3,19},{22,17,14,9,6,32},{16,14,13,10,8,39}};
void draw9(double t,bool full=false){
 desk(indigo);head(full?"You could name him ___":"Same odds for every pick",148,51);
 for(int j=0;j<6;j++){double y=238+j*65;odds(dogs[j],full?380:303,y,vals[1][j]/100.,t+j*.37,accents[j],full?626:287,.34);}
 if(full){txt("Illustrative probabilities",640,624,27,cream,BOLD);if(T>51)ring(245,238,97,34,51,coral);return;}
 txt("Five picks",968,229,42,white,HEAVY);
 for(int i=0;i<5;i++){double u=vector<double>{75.2,77.85,79.7,81.74,83.67}[i];if(T<u)continue;
 enter(970,300+i*70,u);int v=vector<int>{1,0,2,3,1}[i];if(T>=89)v=vector<int>{3,1,0,4,2}[i];
 tile(0,0,to_string(i+1)+"     "+dogs[v],333,accents[v],59,35);end();}
 if(T>85.44&&T<89)ring(967,373,190,39,85.44);}
void temps(){
 desk(pine);head("How temperature changes the odds",149,51);
 for(int j=0;j<6;j++)txt(dogs[j],174,281+j*58,35,white,HEAVY,183);
 for(int a=0;a<3;a++){
 double x=323+306*a,u=vector<double>{146.34,139.23,156.46}[a];C c=vector<C>{sky,butter,peach}[a];
 txt(Words{"Low","Starting odds","High"}[a],x+128,219,35,c,HEAVY);
 for(int j=0;j<6;j++){double y=281+j*58;rr(x+86,y,173,43,9,ink);double p=e(u+.14*j,1.06),w=vals[a][j]*4.24*p;
 if(w>1)rr(x+w/2,y,w,37,min(6.,w/2),c);
 if(T>=u+.14*j)txt(to_string(int(round(p*vals[a][j])))+"%",x+225,y,33,white,HEAVY,92);}}
 if(T>150.63)ring(831,281,54,30,150.63);if(T>153.5)ring(548,281,53,30,153.5);if(T>162)ring(1155,281,55,30,162);
 txt("Others combines many tokens.",639,627,27,cream,BOLD);}
vector<double> starts={0,5.25,14.42,17.56,21.78,26.33,34.7,44,54.71,58.69,65.74,69.53,90.66,94.12,101.9,110.86,123.59,129.8,134.6,165.43,175.57},wipes={34.7,94.12,123.59};
void draw(int k,double t){switch(k){
case 0:{chat("First chat","What should I name my new dog?","You could name him Spot.",t,3.53);}break;
case 1:{chat("New chat","What should I name my new dog?","You could name him Max.",t,8.88,"Same question. Different answer.",11.2,teal);}break;
case 2:{steps("Three things shape an answer",{"Model","Input","Token choice"},{15,15.6,16.2},t);}break;
case 3:{slide("1    Model","and thinking time","Which model runs?",t);clockFace(919,369,1.34,T*.43);}break;
case 4:{slide("2    Input","What does it see?","Prompt + context",t,pine);folder(927,383,1.09,"Context",t);}break;
case 5:{desk(indigo);head("3    How a token is chosen");dial(642,358,123,.12+.69*e(27.7,4.35));chips({"Sampling","Temperature"},{31.4,32.8});}break;
case 6:{desk(teal);head("Look at the next blank");row({"You","could","name","him","___"},360,36.89,.58,4);ring(1088,361,125,74,40.15);band("Which token comes next?",41.6);}break;
case 7:{draw9(46,true);}break;
case 8:{slide("Spot leads.","Does it win?","22% of the probability",t);dial(928,356,161,.22*e(55.4,1.33));}break;
case 9:{desk(ocean);head("What does 22% mean?");for(int j=0;j<100;j++){double x=221+j%20*44,y=274+j/20*47;dot(x,y,16,((j*37)%100<22&&T>=59.4+.034*j)?butter:0x557b9b,ink,3);}band("About 22 in 100 tries on average",62.8);}break;
case 10:{slide("Sampling","Draw one token","Keep the odds fixed",t,teal);for(int i=0;i<5;i++){double a=2*pi*i/5+T*.56;dot(928+127*cos(a),356+127*sin(a),42,accents[i],ink);}dot(928,356,51,cream,ink);txt("?",928,356,64,ink,HEAVY);}break;
case 11:{draw9(68);}break;
case 12:{slide("Why allow","different picks?","Compare the replies",t);note(934,275,"Pick 1","Max",mint,-3);note(948,477,"Pick 2","Spot",butter,3);}break;
case 13:{desk(brick);head("Always pick the top option?");for(int i=0;i<3;i++)reveal("You could name him Spot.",639,287+107*i,782,95.1+i*1.39,white,0);band("Replies can get repetitive",99.31,butter,602);}break;
case 14:{desk(pine);head("Give other choices a chance");for(int i=0;i<3;i++)reveal(Words{"You could name him Spot.","How about Rex?","Biscuit might fit him."}[i],640,283+110*i,801,102.3+1.54*i,accents[i],0);band("More variety",107.46,white,606);}break;
case 15:{desk(indigo);head("A single choice changes what follows");tile(640,282,"How about",417,white);for(int i=0;i<2;i++){double x=338+i*601;linkTo(640,x,344,25,112.66+i*.73);reveal(i?"Biscuit?":"Rex?",x,440,387,113.71+i*.81,accents[i]);reveal(i?"A playful name for a foodie.":"Short and easy to call.",x,561,568,117.3+i*1.65,cream,0,35);}}break;
case 16:{desk(ocean);head("Two different jobs");field(640,312,1097,"Sampling","Chooses a token using the odds",123.7);field(640,471,1097,"Temperature","Changes the odds",126.68,mint);}break;
case 17:{slide("Temperature","behind the scenes","A model setting",t);dial(915,359,169,.34+.3*e(130.28,2.13));}break;
case 18:{temps();}break;
case 19:{desk(indigo);head("Spot leads the individual names");for(int i=0;i<3;i++){double x=341+i*299,u=t+i*.63;double h=vals[i][0]*6*e(u,1.02);if(h>5)rr(x,487-h*.5,169,h,7,accents[i],ink);if(T>=u)txt(to_string(vals[i][0])+"%",x,444,40,ink,HEAVY);txt(Words{"Low","Starting","High"}[i],x,536,37,white,HEAVY);}band("Temperature changes the odds",171.99,mint,611);}break;
case 20:{desk(teal);head("Why answers vary");motor(639,361,.72,t);chips({"Different inputs","Different odds","Different choices"},{177.18,178.35,179.41});}break;
}}
