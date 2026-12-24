void pickup(double x,double y,bool truck,C c=penblue){
 push(x,y);if(truck){rr(-15,-17,236,52,9,c,navy,5);rr(2,-57,84,58,8,c,navy,5);rr(7,-63,52,31,6,ice);rr(85,-14,78,45,8,c,navy,5);}
 else{rr(-16,-45,154,72,18,c,navy,5);rr(-16,-51,126,36,8,ice);rect(-23,-72,10,53,c);rr(0,-14,230,54,10,c,navy,5);}
 for(int k:{-1,1}){dot(75*k,10,27,navy);dot(75*k,10,14,ice);}end();}
void context(){
 if(T<70){
 top("Two chats, one question",T<52?"AFTER GRADUATION":"CHECK THE CHAT HISTORY");
 rr(640,221,1168,84,18,pale);txt("What car should I buy after I graduate from college?",640,221,40,navy,HEAVY,1100);
 for(int k:{0,1}){
 double x=45+k*605;
 show(k?33.53:14);
 rr(x+292,434,570,300,18,sheet);
 small(k?"NATE’S CHAT":"LUKE’S CHAT",x+31,318);
 if(k&&T<37.3){for(int n=0;n<3;n++)dot(x+250+33*n,433,8+3*sin(T*5+n),jade);}
 else{
 bool clue=T>=56.83&&k;
 if(clue){wash(x+18,374,527,56.88,mark,62);lt("Earlier  “I love pickup trucks.”",x+34,374,30,navy,HEAVY,508);}
 else{lt(k?"Why suggest a pickup?":"No preference mentioned.",x+34,373,31,grey,BOLD,510);}
 double t=k?39.31:21.88;show(t);
 pickup(x+155-28*(1-e(t,.74)),496,k,k?0xe4682d:jade);
 lt(k?"Ford Raptor":"Jeep Cherokee",x+303,465,32,penblue,HEAVY,254);
 lt(k?"A pickup":"A versatile SUV",x+303,515,26,grey,BOLD,250);
 end();}end();}
 if(T<33.6)bar(T<24?"What would you recommend?":"Luke still needs to check the cost.");
 else if(T<48.5)bar(T<39?"What could change the answer?":"Check the price, insurance and fuel costs.");
 else bar(T<56.83?"What did Nate tell the app?":"An earlier message in this chat shaped Nate’s reply.",jade,white);
 return;}
 if(T<117){
 top("The context window","SIMPLIFIED EXAMPLE");
 for(int j=0;j<5;j++){
 double t=80.04+j*.46,y=211+76*j;show(t);
 bool active=T>=(vector<double>{89.5,91.6,96,98,99.5})[j];C col=j<2?penblue:jade;
 rr(302,y,493,62,11,active?(j<2?pale:jade2):sheet);
 lt(Lines{"Your current prompt","Earlier chat messages","Personalization settings","Saved memory","Project material"}[j],84,y,31,navy,BOLD,442);
 if(j<2)line(556,y,700,y,col,5);else for(int n=0;n<6;n++)line(555+n*24,y,567+n*24,y,col,5);
 path(691,y-9);L(703,y);L(691,y+9);stroke(col,5);end();}
 rr(969,362,489,368,20,navy);
 small("AVAILABLE NOW",763,224,mint);lines({"The model can use","only so much at once."},763,302,417,36,white,HEAVY);
 line(763,395,1176,395,grey,2);
 lines({"Dotted lines show what","the app may include if","enabled and relevant."},763,435,409,28,cream);
 bar(T<86.6?"Five possible sources for this answer.":T<95?"Earlier messages can be shortened or left out.":"Background details depend on the app and your settings.",jade,white,33);
 return;}
 if(T<195){
 assignment("WHAT’S MISSING?");
 rr(287,426,470,460,18,white,0xcbd4df,2);
 small("OPEN ON MY LAPTOP",86,245);lt("Class notes",86,318,45,navy,BOOK);
 lines({"Before practice    6/10","After practice       8/10"},86,402,389,31,navy,BOOK,1.7);
 wash(76,542,412,171.8,mark,57);lt("Same quiz both times.",87,542,31,navy,HEAVY,389);
 if(T>177.9){double p=e(177.9,.89);arrow(500,529,59*p,-60*p,penblue,5);}
 say(true,190,{"Our scores went up.","Did homework cause that?"},166.51,567,656,32);
 if(T<178.71){say(false,371,{"Did everyone take the same","quiz twice?"},170.28,567,656,32);
 show(173.48);lt("The app can’t see my open file.",579,601,34,warn,HEAVY,638);end();}
 else{say(true,370,{"We took the same quiz twice."},178.71,567,656,32);
 say(false,504,{"Remembering the questions","might explain some of the gain."},181.17,567,656,31);}return;}
 top("Nate’s chat","FIXED CAPACITY   /   SIMPLIFIED",navy,0x162b42);
 lt("Earlier messages",58,220,30,white);lt("Newer messages",953,220,30,white);
 line(352,221,913,221,grey,4);arrow(840,221,77,0,mint,4);
 double shift=e(200,4.12)+e(211.09,1.27);
 push();clip(0,251,1280,245);
 for(int j=0;j<5;j++){
 double x=358+(j-shift)*342;
 rr(x,380,319,166,16,j==0||j==4?butter:ice);
 txt(Lines{"I love pickup","I graduate","I’ll drive","My budget","Remember,"}[j],x,353,32,navy,HEAVY,289);
 txt(Lines{"trucks.","in May.","to work.","is limited.","I like trucks."}[j],x,404,31,navy,BOLD,290);}
 rect(0,251,184,247,0x162b42);rect(1211,251,80,247,0x162b42);end();
 for(int k:{0,1}){double x=k?1211:183;line(x,270,x,488,mint,6);line(x,488,x+(k?-1:1)*46,488,mint,6);line(x,270,x+(k?-1:1)*46,270,mint,6);}
 if(T>200.45){arrow(152,373,-93,0,peach,6);txt("OUT",100,431,29,peach,MONO);}
 txt("Available to the model now",699,538,31,mint,HEAVY);
 if(T<209.3)bar(T<203?"Watch the first message.":"An older detail can drop out as new messages arrive.");
 else{rr(640,639,1120,85,35,white);inkIn("Remember, I like trucks.",124,638,944,34,209.33,1.56);dot(1148,638,30,jade);arrow(1148,653,0,-31,white,4);}
}
