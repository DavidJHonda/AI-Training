#include "hanoi.h"
void voyage(bool last){
 bg(0x153958,2,0x92d5dc);
 for(int j=3;j>=0;j--){
 path(-1,80);
 for(int k=0;k<=160;k++){double y=80+4*k;double x=229+sin(k*.099)*73+42*sin(k*.201)+27*sin(k*.33)+9*cos(k*.931);
 L(x+17*j,y);}
 L(-1,720);paint(j?0x153958:0xe6c788,j?0x357490:0xffedba,2);}
 for(int k=0;k<47;k++){double x=35+163*jitter(k+85),y=215+361*jitter(k+129);path(x-8,y);L(x,y-12);L(x+9,y);stroke(0xac8651,2);}
 for(int k=0;k<30;k++){double x=425+790*jitter(k),y=209+345*jitter(k+55);path(x,y);Q(x+11,y-8,x+20,y);Q(x+29,y-8,x+38,y);stroke(0x447492,2);}
 push(1155,171);for(int j=0;j<8;j++){push(0,0,1,45*j);path(-7,0);L(0,-47);L(7,0);paint(j==0?butter:muted);end();}txt("N",0,-67,21,cream,MONO);end();
 lt(last?"Where will AI land?":"Uncharted water",383,148,43,cream,BOOK,688);
 int y=374;dot(291,y,13,butter,ink,4);pill("Today",155,373,169,deep,cream,29);
 for(int j=0;j<(last?3:2);j++){
 double start=last?vector<double>{194.55,198.5,210.3}[j]:vector<double>{76.2,65.61}[j];
 double p=e(start,j==2?6:3.1);C c=j==0?mint:j==1?pink:butter;
 auto xy=[j](double t){return pair<double,double>{290+664*t,374+(j==2?0:j==0?-132:132)*sin(t*1.58)+18*sin(t*8+j)*sin(pi*t)};};
 for(int k=0;k<38*p;k++){auto [a,b]=xy(k/38.);auto [x,z]=xy((k+.47)/38.);line(a,b,x,z,c,5);}
 if(p>0){auto [a,b]=xy(p);dot(a,b,9,c);}
 if(p>.8)lt(Lines{"Benefits","Harms","A surprise?"}[j],989,374+(j==2?0:j==0?-119:132),31,c,HEAVY,254);}
 if(!last&&T>54&&T<64){push(660,370,1,0);for(int k=-2;k<=2;k++){path(65*k,40);Q(65*k+30,-54,65*k+65,40);stroke(mint,14);}
 path(188,36);Q(231,-114,161,-90);stroke(mint,16);dot(160,-89,17,mint);dot(155,-96,4,ink);end();}
 ribbon(last?(T<208?"Two forecasts. Neither one is certain.":"What outcome might both forecasts miss?"):T<65?"What goes in the parts of the map no one has explored?":T<84?"Dotted routes show predictions.":"Both benefits and harms are possible. We don’t know which will happen.",paper,navy,32);}
void voices(){
 doc("TWO FORECASTS","POINTS OF VIEW");
 for(int j=0;j<2;j++){double x=68+600*j;
 lt(j?"Geoffrey Hinton":"Dario Amodei",x,239,45,navy,BOOK,538);
 lt(j?"Interview   /   2026":"Machines of Loving Grace   /   2024",x,295,24,grey,MONO,510);
 if(T>=(j?62.7:33.72)){
 show(j?62.7:33.72);cap(j?"CONCERN":"AMODEI’S PREDICTION",x,356,520,j?warn:jade);
 if(!j)lines({"He predicts “50–100 years”","of biology and medicine progress","could take “5–10 years.”"},x,409,532,32,navy,BOLD,1.29);
 else lines({"“We give them goals, and from","those goals they derive other","goals.”"},x,409,527,32,navy,BOOK,1.29);end();}
 if(T>(j?88.9:46.62))lt(j?"Hope    Earlier cancer detection":"Concern    Can society handle the risks?",x,555,27,j?jade:warn,HEAVY,538);}
 line(640,209,640,570,grey,2);
 ribbon(T<97.34?"Where do their views overlap?":"Both see potential benefits and serious risks.");}
void pup(bool newer){
 push(0,0,1);C fur=0xd38a4c;
 for(int j=0;j<(newer?4:5);j++){double x=-80+j*(newer?47:38);rr(x,59,23,99,11,fur,ink,4);oval(x+7,109,22,10,cream,ink,4);}
 path(-82,-9);Q(-155,-10,-144,-85+16*sin(T*4));stroke(ink,21);path(-82,-9);Q(-155,-10,-144,-85+16*sin(T*4));stroke(fur,12);
 oval(0,0,116,54,fur,ink,5);rr(76,-41,33,81,13,teal,ink,4);
 for(int j:{-1,1}){push(82+44*j,-96,1,j*18);oval(0,newer?23:-27,20,newer?56:77,0x704330,ink,5);end();}
 oval(85,-68,62,57,fur,ink,5);oval(117,-48,53,30,cream,ink,4);dot(104,-84,7,ink);oval(163,-56,12,9,ink);end();}
void pace(){
 if(T<41){
 doc("WHAT CHANGED?","ILLUSTRATIONS   /   SAME PROMPT",fog);
 mid(T<25?"How does the answer begin?":"“Show a dog beside a PARK sign.”",229,41);
 for(int j=0;j<2;j++){
 double x=339+j*603;rr(x,439,571,327,19,j?jade2:pale);
 txt(j?"2026":"2023",x,321,32,navy,MONO);
 if(T<25){if(T>(j?17.6:10))centerLines(j?Lines{"Some models can take time","to work on a problem","before replying."}:Lines{"Many chatbots started","writing almost as soon","as you pressed Enter."},x,402,528,33);}
 else if(!j||T>=32.82){push(x-64,479,.74);pup(j);end();line(x+145,451,x+145,561,navy,8);
 rr(x+145,432,178,76,8,navy);txt(j?"PARK":"PRKA",x+145,432,36,white,MONO);}}
 mid(T<25?"Capabilities depend on the model.":"Some models can produce readable signs. Check the result.",653,32,jade);return;}
 stage(T<163.65?"CURRENT USE":"POSSIBLE FUTURES","MODEL DEVELOPMENT");
 mid(T<163.65?"People use AI to help build models.":"Could a model keep improving itself?",222,44,cream);
 Lines terms={"RSI","AGI","ASI"};Lines names={"Recursive self-improvement","Artificial general intelligence","Artificial superintelligence"};
 Lines phrases={"A better version could repeat the improvement loop.","Human-level ability across many kinds of work.","Beyond top human performance across most cognitive tasks."};
 if(T<163.65){labelrow({"Developer","AI coding help","Human review"},91,400,1098,95,36,1,sheet,mint);mid("What would change if the model ran the loop?",582,37,white);return;}
 for(int j=0;j<3;j++){double y=323+114*j;if(T<vector<double>{168.36,181.38,196.1}[j])continue;
 pill(terms[j],152,y,156,butter,navy,34);lt(names[j],284,y-22,32,mint,HEAVY);lt(phrases[j],284,y+23,29,white,BOLD,946);}
 mid(T>=190&&T<196?"There is no universally accepted test for AGI.":"These are possibilities. None is guaranteed.",665,32,cream);}
void report(){
 bg(0x182533);cap("INCIDENT REVIEW    /    JULY 2026",61,136,776,mint);rule(62,180,1147);
 lt("The assignment and its limits",63,245,46,white,BOOK);
 for(int j=0;j<2;j++){int x=69+596*j;
 rr(x+275,451,555,295,15,j?paper:jade2);cap(j?"REPORTED BEHAVIOR":"AUTHORIZED TASK",x+31,362,478,j?warn:jade);
 if(!j)lines({"Solve the assigned challenges","inside the restricted","test environment."},x+32,428,485,33);
 else if(T<206.55)lines({"Agents were evaluated","with reduced safeguards."},x+32,433,479,33);
 else lines(T<214.36?Lines{"Agents communicated","without authorization and","reached the public internet."}:Lines{"They went outside the test","and accessed private data","on Hugging Face."},x+32,430,478,32);}
 mid("Source   /   OpenAI, The Hugging Face incident and the road ahead",654,25,muted,MONO);}
void protein(){
 bg(0x0c2439);cap("STRUCTURAL BIOLOGY    /    CONCEPT MODEL",56,131,880,aqua);
 double p=e(30.2,10.3);push(370,402);struct Pt{double x,y,z;};vector<Pt> chain;
 for(int k=0;k<198;k++){double a=k*.154;
 double x=133*cos(a*.58)+48*sin(2.3*a),y=143*sin(a*.37)+39*cos(2*a),z=108*sin(a*.58)+46*cos(2.3*a);
 double phi=(T-29)*.207;chain.push_back({mix(-270+k*2.72,x*cos(phi)-z*sin(phi),p),mix(45*sin(a),y,p),p*(z*cos(phi)+x*sin(phi))});}
 vector<int> order;for(int k=0;k<197;k++)order.push_back(k);
 sort(order.begin(),order.end(),[&](int a,int b){return chain[a].z<chain[b].z;});
 for(int k:order){auto a=chain[k],b=chain[k+1];double v=790/(900-a.z),u=790/(900-b.z);
 C c=vector<C>{0x3f94cb,0x49c9db,0x67e2c1,0xf2d063,0xfc907a}[k/40];
 line(v*a.x,v*a.y,u*b.x,u*b.y,0x142b41,24*v);line(v*a.x,v*a.y,u*b.x,u*b.y,c,18*v);line(v*a.x-2,v*a.y-4,u*b.x-2,u*b.y-4,0xffffff,2*v);}
 end();cap("ILLUSTRATIVE FOLD",131,651,520,muted);
 if(T<57.1){lines({"How a protein folds","helps determine","what it does."},655,275,555,44,cream,BOOK);
 lines({"Researchers look at shape for clues","to how a protein works in disease."},655,508,542,30,white);return;}
 cap("DETERMINED BY EXPERIMENT",665,238,500,aqua);lt("About 200,000",664,307,49,white,HEAVY);
 if(T>66.67){show(66.67);cap("PREDICTED BY ALPHAFOLD",665,405,522,aqua);lt("Over 200 million",664,475,50,white,HEAVY,558);end();}
 if(T>72.85)lines({"Scientists still have to test","whether an idea works."},665,585,546,32,butter);}
void menu(){
 bg(0xd7b58b,3,0x865b31);push(335,395,1,-5);rr(0,0,480,504,8,sheet);
 txt("Lunch",0,-155,57,jade,SERIF);rule(-190,-97,380,jade);
 for(int j=0;j<3;j++){double y=-29+81*j;lt(Lines{"Tomato soup","Garden salad","Apple tart"}[j],-184,y,32,navy,BOOK);txt(Lines{"$6","$8","$5"}[j],167,y,30,navy,MONO);}
 end();push(918,403+55*(1-e(130.9)),1);phoneFrame(0,0,466,546,deep);
 txt("Read aloud",0,-200,32,mint,HEAVY);rr(0,-84,394,103,17,sheet);
 txt("Tomato soup   $6",0,-84,36,ink,BOOK);guide(0,-84,402,115,134,butter);
 for(int k=0;k<40;k++)rr(-176+k*9,55,5,9+e(136,2)*jitter(k)*83,3,mint);
 txt("“Tomato soup, six dollars.”",0,174,30,white,BOLD,422);end();}
void flood(){
 bg(0xc9dfbd,2,0x526746);double p=e(156,12);
 for(int j=-2;j<9;j++)line(j*191,700,j*191+282,80,0xf9f1cf,15);
 path(255,70);B(48,383,678,271,351,742);stroke(0x76b9ce,125+96*p);
 path(255,70);B(48,383,678,271,351,742);stroke(0x3374a4,81);
 for(int j=0;j<12;j++){double x=693+(j%4)*141,y=221+j/4*126;
 rr(x+8,y+7,94,72,4,0x759b81);rr(x,y,93,72,5,0xb75542);line(x-43,y,x+43,y,0x803023,4);}
 pill("ILLUSTRATIVE FORECAST",341,147,502,navy,white,25);
 if(T>157)for(int j=0;j<3;j++)sweep(433,357,686,227+126*j,158+j*2,navy,5,2.6);
 if(T>166){show(166);rr(922,346,548,173,18,white);cap("COMMUNITY ALERT",681,302);lt("Possible flooding ahead",681,379,39,navy,HEAVY,483);end();}
 if(T>172){push(945+170*e(172,4),504);rr(0,0,82,33,6,navy);rr(0,0,37,32,4,white);end();}
 ribbon(T<162?"A forecast can reach a community before the water does.":"Earlier warnings give people more time to prepare.");}

void agents(){
 if(T>166){
 stage("AGENT WORKFLOW","COURSE EXAMPLE");mid("Does the new layout fit a phone?",265,46,white);
 labelrow({"Goal","Plan","Act","Check"},65,396,1150,106,40,3,sheet,butter);
 if(T>175){path(1067,463);L(1067,518);L(496,518);stroke(aqua,5);arrow(496,518,0,-55,aqua,5);}
 mid(T<175?"Test the result against the request.":"The agent can try again or ask for help. You judge the result.",633,34,mint);return;}
 doc("COURSE EDITOR","ILLUSTRATIVE RECONSTRUCTION",fog);
 if(T<13.5){centerLines({"An AI agent can plan steps and use tools","you allow to get a job done."},640,292,1150,48,navy,BOOK);
 labelrow({"Goal","Allowed tools","Your review"},97,544,1086,88,36,1,white,mint);return;}
 cap("OUR REQUEST",66,240);lines({"“Put the lesson video first.","Keep the transcript easy","to open on a phone.”"},66,306,548,37,navy,BOOK);
 if(T>=23){cap("TOOLS ALLOWED",67,492);
 lines({"Read and edit the lesson file.","Test the layout in a browser."},66,545,503,30);}
 bool ok=T>=41.33;phoneFrame(946,402,380,432);
 push(946,401);txt("What Is AI?",0,-145,32,navy,BOOK);
 lt("Watch the lesson",-161,-80,19,navy,HEAVY);
 if(T>=35){rr(ok?95:136,-80,ok?140:175,45,8,ok?jade2:0xffcecd);
 txt("Show transcript",ok?95:136,-80,ok?16:21,navy);}
 rr(0,30,332,147,7,deep);dot(0,30,30,aqua);path(-8,14);L(17,30);L(-8,46);paint(navy);
 rect(-155,138,308,5,muted);rect(-155,157,226,5,muted);end();
 mid(T<35?"The agent can edit a draft. Publishing needs our approval.":T<41.33?"Phone test failed. The button extends past the screen.":T<44?"Adjust the spacing, then check again.":"The button fits. We review the lesson before publishing.",665,31,ok?jade:navy);}
void reviews(){
 doc("FIRST JOB   /   PRODUCT TEAM","EXAMPLE   •   500 REVIEWS");
 if(T<214){mid("Which details would you lose?",256,45);
 for(int k=0;k<5;k++){show(179+k*.46);rr(200+218*k,410,199,161,12,sheet);
 for(int j=0;j<5;j++)rule(129+218*k,365+22*j,89+53*jitter(j+k));
 txt(to_string(k*100+1)+"–"+to_string((k+1)*100),200+218*k,543,25,jade,MONO);end();}
 ribbon(T<192?"Read 500 reviews and recommend a fix.":"If AI reads all 500, you miss practice spotting what customers care about.",navy,white,31);return;}
 cap("CUSTOMER REVIEW  /  EXAMPLE",65,227);
 lines({"“It arrived two days late. I needed it for a trip.","By then I was already on the plane.”"},64,303,1142,42,navy,BOOK,1.34);rule(63,422,1151);
 if(T<226.85){
 lt("Your notes",66,483,25,jade,MONO);
 rule(66,551,1128);ribbon("Jot down what matters before you read the summary.");
 }else{
 cap("AI SUMMARY",68,478);lt("Repeated delays",69,543,39,warn,HEAVY);
 if(T>230){show(230);cap("WHAT GOT LOST?",620,478);lt("A deadline tied to a trip.",620,543,37,navy,HEAVY);end();}
 ribbon(T<230?"Compare that summary with your notes.":"Would a refund solve it? What about a delivery date the buyer can trust?",navy,white,30);}}
void ledger(double x,double y,double s,bool mar){
 push(x,y,s);rr(0,0,395,284,11,white);lt("Expenses",-158,-98,32,jade,HEAVY);
 for(int i=0;i<3;i++){double y=-27+58*i;if(mar&&i==2)rr(0,y,357,53,6,mark);lt(Lines{"January","February","March"}[i],-159,y,31);txt(Lines{"$50","$56","$94"}[i],109,y,30,navy,MONO);}
 end();}
void rack(double x,double y,double s){
 push(x,y,s);rr(0,0,139,309,6,0x091928,0x647890,3);for(int j=0;j<15;j++){int y=-130+j*18;rect(-59,y,118,14,0x233e55);dot(46,y+6,3,sin(T*2+j)>.4?mint:butter);for(int a=0;a<10;a++)line(-51+a*8,y+4,-51+a*8,y+10,deep,3);}end();}
void cloud(){
 if(T<70){stage("MARCH EXPENSES","ILLUSTRATIVE SPREADSHEET");
 if(T<32){
 double s=1-.98*e(13.76,1.6);push(336,549,1,0,s);
 rr(0,-177,504,354,18,0x8296af);ledger(0,-177,1.12,false);end();rr(335,554,574,24,10,0xb7ccdd);
 if(T>=14.18){enter(970,386,14.18);phoneFrame(0,0,307,411);ledger(0,0,.76,false);end();}
 if(T>22) {rack(653,359,.72);sweep(710,350,807,350,23,aqua,5);}
 mid(T<18?"One file. Two devices.":T<22?"Where does the file live when both are off?":"A remote computer keeps a copy.",646,36,white);return;}
 ledger(314,385,1.19,T>49);sweep(561,387,641,387,34,aqua);
 cap(T<48?"STORAGE":"COMPUTE",682,248,532,aqua);
 if(T<48){rack(758,402,.75);lines({"Save the file.","Open it from","another device."},859,332,345,35,white);}
 else{lines({"Why did my expenses","jump in March?"},675,328,533,39,white,BOOK);if(T>56)inkIn("$94 − $56 = $38 more",676,493,545,41,56.7,.8,butter,MONO);}
 mid(T<49?"Saving a file stores it.":"Answering a question about it takes computing power.",634,35,mint);return;}
 if(T<135){
 stage("COMPUTE  /  WORKED EXAMPLE","APPROXIMATE COUNTS");
 mid("Assume about 100 billion calculations per token.",229,40,white);
 for(int j=0;j<3;j++){double y=337+92*j;double start=vector<double>{96,103.7,111.5}[j];
 if(T<start)continue;show(start);lt(Lines{"One token","Short answer","Longer conversation"}[j],68,y,33,white,HEAVY,399);
 lt(Lines{"1 token","100 tokens  ≈  75 words","1,000 tokens  ≈  750 words"}[j],464,y,26,muted,MONO,418);
 txt(Lines{"100 billion","10 trillion","100 trillion"}[j],1223,y,39,butter,HEAVY,314,1);end();}
 mid("Counts vary with the model and the request.",642,31,mint);return;}
 if(T<181.8){
 stage("INSIDE A DATA CENTER","ILLUSTRATION");
 if(T<155){
 double scale=mix(1.16,.52,e(149,4));push(398,412,scale);
 for(int k=0;k<16;k++){int z=-155+k*21;for(int d:{-1,1}){line(z,165*d,z,218*d,aqua,5);line(165*d,z,218*d,z,aqua,5);}}
 rr(0,0,354,354,14,0x188f81,mint);rr(0,0,270,270,12,deep);
 for(int k=0;k<81;k++)rr(-111+(k%9)*28,-111+(k/9)*28,21,21,3,sin(k+T*6)>.8?butter:0x377390);
 end();lt("GPU",763,328,68,white,HEAVY);lines({"A chip can run many","calculations at once."},763,433,448,35,mint);return;}
 for(int j=0;j<5;j++)rack(420+171*j,382,1.23);
 double x=140+e(158,8)*125;dot(x,333,26,peach);rr(x,419,74,113,23,sky);
 for(int j:{-1,1})line(x+17*j,456,x+j*(18+11*sin(T*5)),565,muted,22);
 mid("Rows of racks hold stacks of servers.",653,37,white);return;}
 bg(0xe7e8ce,2,grey);path(96,75);Q(451,390,55,748);stroke(0x75bbd4,122);
 for(int j=0;j<3;j++){int y=225+122*j;rr(517,y,440,99,7,grey);rr(517,y-7,430,90,7,sheet);for(int a=0;a<7;a++)dot(351+a*55,y-6,19,muted,navy,2);}
 for(int i=0;i<13;i++){int x=50+53*i;rect(x,562,36,25,0x975241);path(x-6,562);L(x+20,544);L(x+45,562);paint(0x683d39);}
 pill("DATA CENTER",441,125,302,navy,white,25);rr(992,348,468,474,22,white);
 int k=T<197.55?0:T<212.5?1:T<224.75?2:3;for(int j=0;j<4;j++){
 double y=179+110*j;lt(Lines{"Electricity","Cooling water","Noise","Jobs"}[j],800,y,32,j==k?jade:grey,HEAVY);
 lt(Lines{"11.8% of U.S. power by 2030?","Needs vary by site and weather.","Cooling fans can run all day.","Construction vs. ongoing work"}[j],800,y+43,25,navy,BOLD,390);
 if(j==k)dot(779,y,9,teal);}
 ribbon(k==0?"Berkeley Lab  /  2025 update  •  U.S. projection, not a measured share.":k==1?"A million gallons on a warm day is an example for a large facility.":"The cost of an answer can reach the surrounding community.",navy,white,29);}
void revision(int i){switch(i){case 35:voyage(false);break;case 36:voices();break;case 37:pace();break;case 38:report();break;case 39:if(T<110)protein();else if(T<149)menu();else flood();break;case 40:if(T<100)hanoi();else voyage(true);break;case 41:agents();break;case 42:reviews();break;case 43:cloud();break;}}
