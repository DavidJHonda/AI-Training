
void lever(double x,double y,double t){push(x,y,1,-4);label(0,91,341,110,15,lav);rr(0,60,217,35,15,ink);push(0,64,1,-38+72*e(t+1.56,2.03));line(0,0,0,-202,ink,33);line(0,0,0,-202,white,17);dot(0,-205,52,coral,ink,7);dot(-15,-222,12,cream);end();for(int i=0;i<5;i++)dot(-80+i*40,110,9,T>t+2+i*.32?mint:smoke,ink,3);end();}
void letter(double x,double y,double t){push(x,y,1,-5);label(0,0,366,226,14,butter);path(-181,-102);L(0,47);L(181,-102);stroke(ink,6);if(T>=t){enter(152,-95,t);dot(0,0,47,peach,ink,6);txt("1",0,0,51,ink,HEAVY);end();}end();}

vector<double> starts={0,7.15,13.8,21.1,29.93,40.66,47.72,52.24,64.8,73.2,79.75,90.7,96.19,130.34,141.65,146.73,150.88,161.96,169.78,179.21,189.21,192.9},wipes={21.1,52.24,79.75,96.19,130.34,150.88};
void draw(int k,double t){switch(k){
case 0:{slide("Who makes","the call?","We do.",3.33);lever(925,382,t);}break;
case 1:{pairT("Two decisions","What should AI do?",{"Which tasks","do we automate?"},"Who is affected?",{"Who benefits?","Who could get hurt?"},t,10.15);}break;
case 2:{statement("Ethics","What should I do?","How will it affect others?",15.34,pine);}break;
case 3:{slide("A choice with","real stakes","A business model",23.45,grape);bars(919,411,1.04,e(t,3));reveal("Who pays?",920,552,338,26.75,peach);}break;
case 4:{desk(indigo);head("DraftKings");chips({"Casino games","Sports betting"},{31.45,33},303);if(T>34.37){arrow(640,378,0,87*e(34.37,.72),cream,8);}band("Customers’ losses generate revenue",35.01,peach,512);}break;
case 5:{slide("Gambling","addiction","A mental health condition",43.89,brick);caution(916,363,1+.12*beat(42,.91),t);}break;
case 6:{desk(berry);head("What can be affected?");row({"Finances","Health","Relationships"},341,t,1.13);progressT(640,493,975,e(48,3.85),peach);}break;
case 7:{desk(ocean);head("Every bet leaves a record");folder(296,400,.89,"Activity",t);for(int j=0;j<3;j++){double a=55.28+2.6*j;if(T<a)continue;enter(858,264+112*j,a);tile(0,0,Words{"How often?","How much per bet?","How much lost?"}[j],608,accents[j],93,38);end();}}break;
case 8:{desk(indigo);head("What if the goal is promotion?",158,52);monitor(331,369,.87,"Prediction","After an offer…",67.38);if(T>68.6)arrow(573,367,114*e(68.72,.6),0,cream,7);card(933,364,454,238,"Question",{"Who might gamble","and lose more?"},69.14,peach);}break;
case 9:{desk(brick);head("A hypothetical message");letter(324,359,75.15);card(862,362,643,228,"Promotion",{"An offer of bonus bets"},76.68);band("Who might be harmed?",77.83);}break;
case 10:{desk(pine);head("Change the goal");field(635,289,1032,"Look for","Early signs of a gambling problem",81.3,mint);field(635,437,1032,"Respond","Offer support",86.54,butter);band("Same data, different use",87.72,cream);}break;
case 11:{statement("When should a company","stop encouraging play?","Consider the risk of harm.",91.7,brick);}break;
case 12:{desk(indigo);head("The New York Times investigation",153,51);if(T<101.65){paper(632,417,"DraftKings",{"Targeted promotions","Customer protection"},{98.1,99.41},707);}else{card(340,366,535,271,"Targeted promotions",{"Predict higher losses","after bonuses."},101.66,peach,-1,3.25);if(T>=111.34)reveal("Put into use",337,564,409,111.38,cream);if(T>=114.9&&T<117.42)reveal("Development continued",924,568,512,114.91,cream,0,34);if(T<117.42){letter(924,382,105.87);if(T>108.2&&T<111.1)line(188,496,188+311*e(108.33,.8),490,brick,6);}else{card(931,366,534,271,"Customer protection",{"Flag signs of a","gambling problem."},117.4,mint,1,3.33);if(T>121.89&&T<126.27)line(736,487,736+379*e(122.05,.9),494,brick,6);reveal("Not put into use",925,564,470,126.35,cream);}}}break;
case 13:{desk(pine);head("DraftKings’ response");field(640,280,1092,"Disputes","Targeting based on losses",130.61,peach);field(640,416,1092,"Says","It already monitors risky behavior",133.92,mint);field(640,550,1092,"Cites","Insufficient evidence for the new system",137.39,sky);}break;
case 14:{slide("A goal can","cause harm.","Who chose the goal?",143.21,brick);lever(932,376,t);}break;
case 15:{desk(grape);head("Four moves for responsible AI",164,57);tiles(640,395,1,t);}break;
case 16:{slide("1. Consider","everyone.","Who benefits?",152.66,teal);paper(923,371,"Who might be…",{"Harmed?","Excluded?","Pressured?"},{157.51,158.7,159.8},516);}break;
case 17:{slide("2. Be clear","with people.","Explain the effects",165.27);handset(932,366,1,"How it works",{"What AI does","How it shapes","your choices"},164.42,mint,4);}break;
case 18:{listT("3. Build in protection",{"Test for harm.","Set boundaries.","Let people challenge mistakes."},{172.23,174.02,175.89},ocean);}break;
case 19:{desk(pine);head("4. Own the outcome");monitor(638,351,.81,"Monitor","What happened?",181.76);chips({"Change it","Stop it"},{185.68,186.91},566);}break;
case 20:{statement("Who has to live","with the decision?","Consider them.",189.5);}break;
case 21:{ending("We the people make the call.","What should AI do?","That’s our responsibility.",194);}break;
}}
