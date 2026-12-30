if(T<36.85){T+=11.13;cloud();return;}
 if(T<57.5){
 bg(deep,2,muted);ledger(302,363,1.2,true);
 thoughtLines({"“Why did my expenses","jump in March?”"},903,231,44,637,cream,BOOK);
 if(T>45.8){show(45.8);txt("$94 − $56 = $38 more",898,393,43,butter,MONO,613);end();}
 if(T>49.4){show(49.4);thoughtLines({"March included a $38 train ticket.","That explains the whole increase."},885,528,36,648,mint);end();}
 if(T>48.5){show(48.5);rr(306,581,466,70,14,white);txt("March  ·  Train ticket  $38",305,581,31,jade,HEAVY,435);end();}return;}
 if(T<84.55){
 bg(0x30225a,2,lav);mid(T<63?"How does AI read the question?":T<67?"Tokens":T<74?"A vector for one token":"Context changes the numbers",151,51,cream);
 if(T<63){rr(640,382,1109,177,21,white);mid("Why did my expenses jump in March?",382,50,ink,BOOK);return;}
 for(int k=0;k<4;k++){
 double x=220+k*278;rr(x,294,255,104,16,k==3?butter:k==0?mint:paper);
 txt(Lines{"expenses","jump","in","March"}[k],x,294,40,ink,HEAVY);}
 if(T<67){mid("The model breaks the question into pieces.",478,44,cream,BOOK);return;}
 if(T>74){double p=e(74,2.4);path(220,237);Q(623,124,1054,237);stroke(mint,6);dot(1054,237,10,mint);alpha(.7+.3*p);}
 for(int j=0;j<5;j++){double x=216+211*j;rr(x,454,188,89,14,T>75+j*.7?mint:lav);
 txt((T>75+j*.7?Lines{"0.32","−0.16","0.44","0.71","−0.28"}:Lines{"0.12","−0.34","0.28","0.64","−0.19"})[j],x,454,43,ink,MONO);}
 mid(T<74?"A few of the numbers representing “March”":"“Expenses” helps connect “March” to the month.",587,38,cream,BOOK);return;}
 if(T<105.28){double u=T;T=u<88?96.64:u<94?104.4:112.3;cloud();return;}
 if(T<123.36){return classic(T+17.68);}
 if(T<129.61){
 bg(0x153958,2,muted);
 for(int k=0;k<4;k++)rack(149+142*k,382,.91);
 thoughtLines(T<125.67?Lines{"Where does all","that math happen?"}:Lines{"In a data center.","A building filled","with servers."},920,388,49,592,white,BOOK);return;}
 if(T<134.16){T=144.6+1.85*(T-129.61);cloud();return;}
 if(T<140.54){
 bg(0x075049,2);
 mid("How big can a data center be?",164,51,cream,BOOK);
 for(int j=0;j<3;j++){
 double t=134.42+j*.5;if(T<t)continue;show(t);push(282+358*j,369,1,0);
 rr(0,0,337,173,6,0x20815e,cream,4);
 for(int a=-5;a<=5;a++)line(a*28,-84,a*28,84,cream,3);
 for(int a=-4;a<=4;a++)for(int d:{-1,1})line(a*28+14,d*36,a*28+14,d*44,cream,3);end();end();}
 if(T>136.04){show(136.04);mid("Some cover several football fields.",563,49,butter,HEAVY);end();}return;}
 if(T<158.65){
 bg(0x152940,2,muted);
 for(int j=0;j<6;j++){rack(292+j*172,341,1.15);}
 double x=77+e(150.29,8)*154;
 push(x,489,.75);dot(0,-148,23,peach);rr(0,-66,59,110,24,sky);
 for(int j:{-1,1}){line(j*14,-24,14*j+13*j*sin(T*5),58,muted,18);line(j*23,-97,36*j+8*sin(T*5),-42,sky,14);}end();
 mid("Inside each rack, servers are stacked on top of one another.",609,37,cream,BOOK);return;}
 if(T<168.27){
 bg(0x075049,2);thoughtLines({"What does a data center mean","for the people who live nearby?"},640,358,58,1120,cream,BOOK);return;}
 if(T<223.39){
 int j=T<179.56?0:T<195.3?1:T<205.4?2:3;
 bg(j%2?0x163653:0x075049,2);numberedHeading(j+1,Lines{"Electricity","Cooling water","Noise","Jobs"}[j],152);
 push(345,378);rr(0,0,484,326,25,0xd8e6d5);
 path(-182,-163);Q(-89,-33,-187,163);stroke(0x50b6ce,64);
 for(int k=0;k<3;k++){int y=-114+k*56;rr(35,y,255,47,5,grey);rr(35,y-5,249,39,5,white);for(int a=0;a<6;a++) {push(-60+38*a,y-4,1,T*197);dot(0,0,15,0x7793a6);for(int d=0;d<3;d++){push(0,0,1,120*d);line(0,0,0,-10,deep,4);end();}end();}}
 for(int k=0;k<5;k++){int x=-81+62*k;rect(x,97,40,33,0xa84734);path(x-5,97);L(x+20,74);L(x+45,97);paint(0x56312e);}
 if(j==0){path(232,110);L(202,110);L(202,-60);L(163,-60);stroke(ink,6);dot(202,110-170*fmod(T*.7,1.),9,butter,ink,2);}
 if(j==1){line(-155,-51,-98,-51,penblue,12);for(int k=0;k<3;k++)dot(-157+58*fmod(T*.7+k/3.,1.),-51,5,white);}
 if(j==2)for(int k=0;k<3;k++){double p=fmod(T*.51+k/3.,1.);path(-85,31+p*60);Q(44,68+p*56,175,31+p*60);stroke(warn,4);}
 if(j==3){double p=e(211,2.8);rr(14,50,390,50,7,deep);for(int k=0;k<13;k++)if(k<13-10*p)dot(-148+k*27,50,8,butter);}
 end();
 Lines notes[]={T<175?Lines{"By 2030, data centers","could use about 12%","of U.S. electricity."}:Lines{"Extra demand can","raise household bills."},T<189?Lines{"A large facility can use","a million gallons on","a hot day."}:Lines{"Even reused water","can evaporate and","need replacing."},T<201?Lines{"Cooling fans can run","around the clock."}:Lines{"A constant hum can","keep neighbors awake."},T<212?Lines{"Many people help","build a data center."}:Lines{"Far fewer work there","once it opens."}};
 thoughtLines(notes[j],921,381,44,573,cream,BOOK);
 if(!j&&T<175)mid("Berkeley Lab projection  ·  2025 update",612,31,mint);
 if(j==3&&T>215)mid("The effects stay in the neighborhood.",603,40,mint);return;}
 if(T<234.34){
 bg(deep,2,muted);mid("How companies are adapting",155,50,white);
 for(int k=0;k<3;k++){double t=vector<double>{224.5,227.,229.1}[k];if(T<t)continue;show(t);rr(640,288+k*119,983,92,14,accents[k]);txt(Lines{"Secure more electricity","Reuse water for cooling","Design more efficient chips"}[k],640,288+k*119,43,ink,HEAVY);end();}return;}
 closeLesson({"Behind the answer on your screen","is a data center."},{"For someone else, that’s part","of their neighborhood."},237.67);
