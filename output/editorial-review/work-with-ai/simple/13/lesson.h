vector<double> starts={0,5.4,8.2,12.85,19.7,25.8,33.52,38.9,48.4,53,57.12,61.17,66.36,70.45,75.4,80.1,86.78,95,103.6,109,116.4,123.65,131.9,140.76,147.1,155.9,162.4,166.45,174.1,181.7,191.64,195.69,201.2,208.9,215.55,220.25};
vector<double> wipes={12.85,53,66.36,80.1,116.4,131.9,147.1,166.45,195.69,220.25};
void car(double x,double y,double s,bool truck,double u){
 push(x,y,s);oval(0,83,229,13,ink);
 C c=truck?peach:mint;
 path(-216,51);L(-216,-47);L(truck?-57:-189,-47);L(truck?-48:-161,-121);L(67,-121);L(132,-49);L(206,-38);L(222,15);L(214,51);paint(c,ink,7);
 path(22,-106);L(57,-106);L(107,-49);L(22,-49);paint(ocean,ink,5);
 path(7,-106);L(truck?-31:-147,-106);L(truck?-39:-168,-49);L(7,-49);paint(ocean,ink,5);
 if(!truck){line(-83,-105,-83,-48,mint,8);rr(-48,-128,207,12,5,ink);}else line(-205,-55,-67,-55,ink,10);
 line(-45,-43,-45,33,ink,4);line(15,-43,15,33,ink,4);line(37,-23,59,-23,ink,7);
 rr(196,-16,31,20,6,butter,ink,4);rr(-203,-11,21,33,4,coral,ink);rr(214,40,47,21,5,white,ink,4);
 for(int j:{-1,1}){push(137*j,47,1,u*230);dot(0,0,51,ink);dot(0,0,32,white,ink,4);
 for(int a=0;a<5;a++){push(0,0,1,a*72);line(0,0,0,25,ink,7);end();}dot(0,0,11,butter,ink,3);end();}end();}
void garage(int k){
 desk(indigo);if(T<19.7)head("Two people. One question.",157,54);else head("What car should I buy after college?",157,54);
 for(int j=0;j<2;j++){
 double x=339+600*j;label(x,394,545,363,20,cream);tag(j?"Nate":"Luke",x,244,27,j?peach:mint,0);
 double start=j?40.4:26.37;bool ready=T>=start;
 if(!ready){if(k==3){writeIn("What car should I buy?",x,363,37,467,14.9,1.44,ink,HEAVY);writeIn("After college",x,441,37,451,17.2,.87,teal,SERIF);}else txt("?",x,386,99,ink,HEAVY);if(T>=(j?33.5:20.7))txt(j?(T>=39?"Loves trucks":"Same prompt"):"No preference given",x,513,34,ink,BOLD,486);}
 else{double p=ramp(start,1.25);push();clip(x-264,270,527,287);car(x-461*(1-p),388,.85,j,p);
 txt(j?"Ford Raptor":"Jeep Cherokee",x,508,35,ink,HEAVY,479);end();}
 }
 if(k==5||k==7)reveal("Check price, insurance and fuel.",640,590,849,k==5?29:43.7,butter,0,33);
 if(k==8)reveal("Different context. Different answers.",640,591,963,49.31,mint,0,34);}
void tray(double t){
 desk(ocean);head("The context window",156,57);
 string a[]={"Current prompt","Earlier messages","Personalization","Saved memory","Projects"};
 double ts[]={89.7,91.4,97.9,99.7,100.66};
 for(int j=0;j<5;j++){
 double y=249+80*j;bool lit=T>ts[j];double z=lit?e(ts[j],.8):0;
 label(306,y,459,66,12,lit?accents[j]:white,4,4);txt(a[j],306,y,34,ink,HEAVY,414);
 if(z>.01)arrow(558,y,124*z,0,butter,5);
 }
 window(950,412,470,409,"Working memory");
 for(int j=0;j<5;j++){if(T<ts[j])continue;
 double x=950-194*(1-e(ts[j],.79)),y=308+j*63;rr(x,y,405,51,8,accents[j],ink,3);txt(a[j],x,y,29,ink,BOLD,365);}
 if(T<89.7){txt("What fits?",950,403,47,ink,HEAVY);pulse(950,507,.55,teal);}
 if(T>104.3)tick(1120,241,1.08,teal);}
void chatWindow(){
 desk(pine);split("One long","conversation",T<208.9?"Limited space":"Restate what matters.",201.8);
 window(929,367,515,501,"Active context");
 double offset=92*e(198,2)+92*e(202,2)+92*e(205,2)+92*e(210.6,2);
 push();clip(678,181,502,430);
 for(int j=0;j<8;j++){double y=234+92*j-offset;
 balloon(929,y,418,vector<string>{"I love trucks.","Next question","More details","Another reply","A new question","Another message","More details","I love trucks."}[j],j==0||j==7?butter:j%2?ice:mint,29);}
 end();}
void draw(int k,double t){
 switch(k){
 case 0:case 1:desk(teal);split("2 + 2","on your phone",k==1?"Same answer.":"",5.6);
 push(915,366,1,-6);label(0,0,314,441,28,ink);rr(0,-127,269,121,14,mint);
 txt(T<4?"2 + 2":"4",0,-127,71,ink,MONO);
 for(int j=0;j<9;j++){double x=j%3*88-88,y=j/3*83-7;rr(x,y,74,67,11,j==8?butter:white);txt(vector<string>{"1","2","3","4","5","6","0","+","="}[j],x,y,40,ink,HEAVY);}
 cursor(T<2?2:91,T<2?3:151+12*sin(6*T));end();break;
 case 2:wipeText("What happens","when you ask AI?",t,grape);break;
 case 3:case 4:case 5:case 6:case 7:case 8:garage(k);break;
 case 9:case 10:case 11:desk(teal);head("Earlier in Nate’s chat");balloon(383+(1-e(53,.86))*405,302,571,"I love pickup trucks.",butter,40);
 if(k==9)glass(359+130*sin(T),466,.87);
 if(k==10)ring(381,305,299,76,t+.2);
 if(k==11){routeLine(401,374,252,91,t,.88);car(921-162*(1-e(t,1)),404,1.07,true,e(t,1));tag("Ford Raptor",922,569,31,peach);}break;
 case 12:wipeText("What can the model see","as it answers?",t,indigo);break;
 case 13:case 14:desk(teal);split("Context","window",k==13?"Working memory":"Limited capacity",t+.3);window(918,366,512,365,"In view");
 for(int j=0;j<4;j++){double w=402*e(71.6+j*1.23,1);if(w>1)rr(718+w/2,290+j*64,w,43,8,accents[j],ink,3);}break;
 case 15:case 16:case 17:case 18:tray(t);break;
 case 19:desk(indigo);split("Give AI a","head start.","",t);folder(929,423,1.04,"Context",t+1);break;
 case 20:desk(ocean);split("1   Set your","preferences.","",t);paper(920,369,"Personalization",{"My interests","My experience","Answer format"},{117.4,119.9,121.4},530);break;
 case 21:chat("Personalization","I’m learning to code.","Use plain language.",t,127.65,"Explain new coding terms.",129);break;
 case 22:desk(teal);split("2   Saved","memory","For future chats",136);folder(912,433,1.08,"Useful details",133.7,mint);break;
 case 23:desk(pine);head("A saved preference");note(304,375,"I love","pickup trucks.",butter,-6,459);routeLine(589,358,91,0,143,.8);car(941+250*(1-e(143.3,1.4)),386,1,true,e(143.3,1.4));reveal("One clue for the next answer",640,575,812,144.6);break;
 case 24:case 25:desk(grape);folder(313,439,1.03,k==24?"3   Projects":"Summer job",t);
 paper(921,371,k==24?"Keep together":"Job search",k==24?vector<string>{"Instructions","Files","Related chats"}:vector<string>{"Résumé","Applications","Interview practice"},{t+.66,t+2.4,t+3.77},522);break;
 case 26:wipeText("Pick up","where you left off.",t);break;
 case 27:case 28:case 29:desk(indigo);head("Outside the window",152,58);
 window(319,392,479,355,k==29?"Another chat":"Your laptop");window(965,392,482,355,"This chat");
 if(k==27){reveal("Open here ≠ shared with AI",640,575,745,169.8,peach,0,35);}if(k==29){balloon(316,370,379,"An old detail",lav);if(T<185.8){txt("?",961,402,89,ink,HEAVY);cross(641,399,1.39,peach);}else{routeLine(574,402,118,0,185.8,1.23);writeIn("Some details",961,378,41,388,186.5,.66);writeIn("may carry over",961,449,38,397,187.2,.76,indigo,SERIF);}reveal("Supply missing details.",638,575,648,188.5);}
 else{double u=e(178.1,1.43);if(u<.05)cross(641,399,1.5,peach);page(318+647*u,417-81*sin(u*pi),1.29,white,12*sin(u*pi));if(u>.99)tick(1103,413,1.13);reveal("Share the relevant part.",636,573,724,177.7);}
 break;
 case 30:wipeText("Does AI have","what it needs?",t,teal);break;
 case 31:case 32:case 33:chatWindow();break;
 case 34:desk(ocean);split("Different task?","Fresh chat.","",t);phone(917,376,1.11,"+","New chat",216.85);break;
 default:ending("With the right context,","AI gives better answers.","Control the context, control the quality.",t);
 }
}
