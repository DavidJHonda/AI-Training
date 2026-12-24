
vector<double> starts={0,7.95,17.4,24.09,32.6,40.94,48.4,54.29,62.48,70.6,78.58,82.17,92.5,103.38,111.33,122.56,129.09,133.03},wipes={17.4,32.6,48.4,78.58,111.33};
void draw(int k,double t){switch(k){
case 0:{desk(pine);head("History project");folder(311,394,.78,"Final draft",t);paper(892,422,"Examples",{"Example 1","Example 2","Example 3"},{0,.94,2.03},539);if(T>3.63)ring(911,541,212,33,4.01);reveal("Maya spots a problem",308,566,542,4.84,butter,0,36);}break;
case 1:{desk(grape);head("The group discussion");field(639,290,1060,"Maya","I think the third example…",t-.35,mint);field(639,436,1060,"Teammate","We’re done. No more suggestions.",9.87,peach);if(T<13.36)beam(616,559,.49,t);else{for(int j=0;j<3;j++)dot(591+48*j,553,11,mint);line(541,587,541+201*e(13.5,1.8),587,peach,5);}}break;
case 2:{slide("Maya goes","quiet.","What do you do?",20.46,indigo);push(937,373);for(int j=0;j<33;j++){double z=1-e(17.76+j*.05,1.28);rr(12*(j-16),0,8,10+162*z*abs(sin(j*4+T)),5,mint);}end();reveal("A change in tone",928,522,414,19,cream,1,34);}break;
case 3:{desk(teal);head("Make space for Maya");card(637,366,1013,248,"You",{"Maya, we didn’t hear the rest of your idea.","Do you want to finish?"},24.34,cream,-1,3.44);band("Her input matters",29.71);}break;
case 4:{desk(ocean);head("What Maya noticed");paper(344,416,"Assignment",{"Check the instructions","Check each example"},{33.6,35.6},510);for(int j=0;j<3;j++){enter(921,286+107*j,t+.7*j);tile(0,0,"Example "+to_string(j+1),435,j==2&&T>36?peach:cream,78);if(j<2)tick(164,0);else if(T>36.4)cross(164,0);end();}if(T>37.5)reveal("Check the instructions",911,588,546,37.6,butter,0,34);}break;
case 5:{pairT("Two different decisions","Hear the idea",{"Let Maya finish."},"Use the idea",{"Decide together."},41,45.32,"Her idea deserves a hearing either way.",46.24);}break;
case 6:{slide("Beyond the","group project","People skills",50.63);folder(923,379,.98,"History",t);}break;
case 7:{desk(pine);head("How do you stand out?");for(int j=0;j<3;j++){double a=55.26+j*.83;if(T<a)continue;enter(314+325*j,353,a,j*5-5);page(0,0,1.29);end();}band("How you work with others",60.44,mint);}break;
case 8:{desk(ocean);head("Who earns your trust?");row({"Listens","Keeps promises","Treats you well"},364,65,1.79,-1,1133,142,39);for(int j=0;j<3;j++)if(T>65.5+j*1.79){enter(262+j*378,496,65.5+j*1.79);tick(0,0,1.43,cream);end();}if(T<65)beam(640,373,.68,t);}break;
case 9:{slide("People need","connection.","AI can help with work",71.63,teal);paper(934,358,"Do I feel…",{"Heard?","Understood?","Valued?"},{75.33,76.47,77.32},504);}break;
case 10:{desk(indigo);head("Four ways to practice");tiles(640,393,.94,t);}break;
case 11:{desk(teal);head("1. Listen to understand",159,56);field(635,303,1079,"Hold off","Planning your reply",84.06,peach);strike(728,300,403,85.81);field(635,454,1079,"Ask first","What did you notice in example three?",88.18,mint);}break;
case 12:{slide("2. Notice","the change.","If you’re unsure, ask.",99.32,grape);beam(924,316,1-e(96,3)*.66,t);reveal("Tone • Hesitation",925,503,456,95.08,cream);}break;
case 13:{desk(pine);head("3. Show people they matter",163,54);field(633,296,1067,"Recall","You were worried about example three.",104.79);field(633,443,1067,"Credit","Maya spotted that. Thanks, Maya.",107.63,mint);}break;
case 14:{desk(indigo);head("4. Challenge the idea",165,59);card(636,365,1020,241,"Keep it calm and direct",{"This example doesn’t match the instructions.","Could we try another?"},113.23,cream,-1,4.7);band("Name the concern. Offer a way forward.",116.37,mint);}break;
case 15:{desk(ocean);head("The group fixes example three");tile(640,319,"Example 3",455,mint);if(T>123.53){enter(818,321,123.62);tick(0,0);end();}reveal("How would you give Maya credit?",640,471,915,124.48,butter);for(int j=0;j<3;j++)if(T>126+j*.83)dot(595+45*j,579,10,white);}break;
case 16:{statement("AI can write it.","It can’t be the person","in the room.",t,grape);}break;
case 17:{ending("Listen well. Speak clearly.","Be someone people","want to work with.",t);}break;
}}
