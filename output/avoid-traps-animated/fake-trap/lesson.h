void principal(double x,double y,double s,double t){
 push(x,y,s,-2);label(0,0,666,361,25,cream);rr(0,-20,626,278,10,ocean,ink);push();clip(-310,-156,620,271);
 for(int j=0;j<8;j++){double a=-259+74*j;rr(a,-21,67,268,6,sky,ink,3);for(int i=0;i<3;i++)line(a-21,-118+i*9,a+21,-118+i*9,ink,3);rr(a+17,-4,6,39,3,ink);}
 end();dot(0,-34,62,butter,ink,6);path(-17,-66);L(29,-35);L(-17,-2);paint(ink);progressT(0,145,573,.07+.89*e(t,6),coral);end();}
void cup7(double x,double y,double s,double t){
 push(x,y+95-95*e(t,1.53),s,-5);rr(0,84,206,157,23,ice,ink);
 for(int i=0;i<4;i++){rr(0,36+38*i,202+i*7,35,7,sky,ink,4);for(int j=0;j<5;j++)line(j*36-81,38+38*i,j*36-61,38+38*i,white,5);}
 rr(0,-8,128,77,12,ice,ink);path(-141,-152);Q(-140,-48,0,-30);Q(140,-48,141,-152);paint(ice,ink,6);oval(0,-151,142,24,sky,ink);end();}
void channel7(string a,string b,string c,double t){bg(0x15284a);head(a,205,52);push();alpha(e(t+.31,.55));txt(b,639,358,58,butter,HEAVY,1107);end();push();alpha(e(t+1.11,.7));txt(c,640,495,44,white,BOLD,1086);end();}
vector<double> starts={0,4.26,8.13,15.27,19.69,23.02,28.82,32.06,37.56,43.46,47.46,54.71,60.85,67.81,71.58,75.04,80.24,84.54,89.76,96.42,100.38,106.97,110.1,115.11,122.94,129.18,135.85,142.09,146.05,150.86,154.19,159.97,167.34,173.74,181.54,187.67,191.91},wipes={15.27,47.46,106.97,154.19};
void draw(int k,double t){switch(k){
case 0:{desk(indigo);head("Can AI fake it?");beam(639,354,1.27,t);row({"Voice","Face","Video","Screenshot"},559,t+.86,.86);}break;
case 1:{slide("It looks","convincing.","What’s your next move?",t,teal);principal(926,358,.78,t);}break;
case 2:{slide("A clip hits","your feed","The next 10 seconds",10.48);clockFace(920,361,1.32,1.32+.32*(T-8));}break;
case 3:{desk(teal);head("A friend sends a clip");principal(626,364,.79,t);band("“School is closed next week.”",17.98,cream);}break;
case 4:{desk(ocean);head("It all seems familiar");principal(637,351,.70,t);chips({"The face","The voice","The hallway"},{19.91,20.55,21.15});}break;
case 5:{pairT("How would you check it?","Before AI",{"Study the pixels.","Does it look real?"},"Now",{"Where did the","clip come from?"},23.41,25.32,"Would you believe it?",28.03);}break;
case 6:{slide("It looks real.","Is that enough?","The first instinct",t);principal(919,357,.72,t);glass(968,373,.81);}break;
case 7:{pairT("Check the trail","Appearance",{"A familiar face","and a familiar voice"},"Source",{"Is there an official","school notice?"},t,33.09,"Go beyond the clip",35.19);}break;
case 8:{desk(grape);window(640,353,994,387,"School website");txt("Current announcements",642,285,43,ink,HEAVY);writeIn("No current closure notice",641,409,48,861,38.58,1.39,brick);band("Wait for confirmation",40.83,cream,602);}break;
case 9:{statement("Appearance can mislead.","Check the trail.","Where did the claim come from?",t,pine);}break;
case 10:{pairT("Two ways to get fooled","Believe it",{"It looks real,","so it must be true."},"Dismiss it",{"It could be fake,","so it must be false."},t,50.65,"Both skip verification.",52.45);}break;
case 11:{slide("A hockey team’s","inside joke","Everyone’s in on it",57.7);cup7(918,343,.96,t);stamp("JUST FOR FUN",923,525,59.5,teal,.77);}break;
case 12:{slide("Everyone knows","it’s a joke.","What if they don’t?",62.92,teal);principal(920,351,.71,t);caution(1054,445,.49,t);}break;
case 13:{desk(indigo);head("What drives harmful fakes?");row({"Money","Power","Fame","Cruelty"},338,t,.69);band("Look at who benefits.",70.2);}break;
case 14:{slide("1    Money","Outrage gets clicks","Ad revenue",t,pine);for(int j=0;j<7;j++){double h=42+(j+1)*31*e(t+j*.22,1.3);rr(742+j*57,492-h*.5,43,h,5,butter,ink);}cursor(952+88*e(72.8),382,.81);}break;
case 15:{desk(grape);head("2    Power");row({"Vote","Protest","Spend"},340,76.49,.95);band("Change what people believe",77.14);}break;
case 16:{slide("3    Fame","Viral attention","More followers",t);handset(922,370,.94,"Shared clip",{"100 views","5,000 views","1M views"},81.09);}break;
case 17:{slide("4    Cruelty","Humiliation","Especially at school",t,brick);handset(923,365,.97,"Group chat",{"Forwarded clip","…"},85.44);stamp("STOP",962,457,87.71,brick,.96);}break;
case 18:{desk(pine);head("Notice the emotional spike");beam(641,349,1.16,t);row({"Outrage","Fear","Excitement","Hope"},555,91.32,.85);}break;
case 19:{slide("Strong feeling?","Pause.","Check before sharing",t);push(923,350);dot(0,0,143,butter,ink,9);for(int j:{-1,1})rr(42*j,0,45,126*e(t+.19),5,ink);end();}break;
case 20:{desk(ocean);head("What about AI detectors?");monitor(339,342,.76,"Detector","Likely real",101);card(907,358,545,236,"A clue",{"Detectors can","get it wrong."},102.85,cream,2);band("Verify independently",104.71);}break;
case 21:{steps("Check a clip",{"Source","Context","Corroboration"},{107.42,108.32,109.14},t,teal);}break;
case 22:{slide("1    Source","Who posted it?","How would they know?",t);verifyT(917,376,1.07,t);}break;
case 23:{desk(pine);head("2    Context");principal(639,343,.69,t);row({"Before","The clip","After"},553,117.43,1.1,1);if(T>=119.54)ring(640,552,181,62,119.54);}break;
case 24:{pairT("3    Corroboration","A repost",{"The same clip","on another account"},"Independent check",{"A school notice","or the office"},t,125.31,"Look for a separate source.",127);}break;
case 25:{slide("School closed","next week?","Trace it back",131.7,teal);principal(925,365,.72,t);}break;
case 26:{desk(indigo);window(640,349,983,403,"School website");txt("Full announcement",640,275,46,ink,HEAVY);for(int j=0;j<7;j++){double x=286+j*117;rr(x,395,96,109,9,ice,ink,4);txt(Words{"M","T","W","T","F","S","S"}[j],x,395,39,ink,HEAVY);}ring(639,395,442,87,138.63,coral);band("Does it cover next week?",139.88,mint,598);}break;
case 27:{slide("Dates unclear?","Call the office.","Use a number you know",t,pine);handset(925,368,.95,"Saved contacts",{"School office","Call"},143.04);}break;
case 28:{slide("Still waiting","for confirmation?","Don’t share it yet.",t);principal(920,364,.72,t);stamp("UNVERIFIED",924,431,147.38,brick,.83);}break;
case 29:{statement("Verify somewhere","the sender can’t control.","Use an independent channel.",t,teal);}break;
case 30:{slide("A fake account","uses your name","Tell an adult you trust",157.21);handset(935,371,.96,"Profile",{"Your name","Wrong account"},155.44);}break;
case 31:{listT("If it’s safe, write down",{"The username","The link","The date"},{160.35,163.34,164.37},pine);}break;
case 32:{channel7("Sexual images of someone under 18","Even if the image is fake,","don’t copy or share it.",t);}break;
case 33:{listT("Even when reporting it",{"Don’t take a screenshot.","Don’t download it.","Don’t forward it."},{173.88,175.12,176.46},0x15284a);}break;
case 34:{channel7("Ask a trusted adult for help","Report it together.","Use the platform’s safety tools.",t);}break;
case 35:{channel7("NCMEC resources","Take It Down","CyberTipline",t);}break;
case 36:{ending("Seeing or hearing","isn’t proof.","Check the source.",t);}break;
}}
