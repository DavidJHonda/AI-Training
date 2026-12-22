// The Homecoming playlist. The same records reappear in the login and the messy note.
vector<double> starts={0,10.57,19.26,27.4,30,39.31,46,49.77,59.78,84.46,88.19,94.21,99.64,104.57,111.72,118.32,122.26,127.83,138,147,153.86,162.03,168.98,175.04,180.72,191,199.97,207.57,212.43,216.87,225.31,229.83,235.04,244.22,250.49,253.48};
vector<double> wipes={27.4,46,88.19,99.64,147,175.04,216.87,253.48};
string songs[]={"Blinding Lights","Levitating","As It Was","Shake It Off"},artist[]={"The Weeknd","Dua Lipa","Harry Styles"};
void lp(double x,double y,double s,C c=butter){
 push(x,y,s,32*T);dot(0,0,118,ink,white,5);for(int j=0;j<6;j++){double r=57+j*9;pen(0x504869,3);CGContextStrokeEllipseInRect(g,CGRectMake(-r,-r,2*r,2*r));}
 dot(0,0,50,c);dot(0,0,8,white,ink);line(-20,-31,20,-31,ink,5);for(int j:{-1,1})line(j*35,j*49,j*57,j*84,lav,6);end();
}
void list(double x,double y,double s,double t,int col=-1,bool bug=false){
 push(x,y,s);label(0,0,587,352,11,white);rr(0,-133,574,76,8,lav);double a[]={-174,42,224};
 if(col>=0)rr(a[col],0,col==2?120:204,342,8,butter);
 for(int j=0;j<3;j++){line(-290,-92+88*j,290,-92+88*j,ink,3);txt(vector<string>{"Song","Artist","Play order"}[j],a[j],-134,28,ink,HEAVY,j==2?122:195);}
 for(double z:{-64.,155.})line(z,-175,z,175,ink,3);
 for(int j=0;j<3;j++){double p=pop(t+j*.52);if(!p)continue;double yy=-48+88*j;push(0,yy);alpha(p);if(bug&&j==1)rr(0,0,570,76,7,rose);
 txt(songs[bug&&j==1?3:j],a[0],0,27,ink,BOLD,200);
 txt(bug&&j==1?"—":artist[j],a[1],0,27,ink,BOLD,196);txt(to_string(j+1),a[2],0,31,grape,HEAVY);end();}end();
}
void memo(double x,double y,double s,double a,double t,bool active){
 push(x,y,s,a);notebook(0,0,516,445,cream);txt("Homecoming",0,-144,44,grape,HAND);
 for(int j=0;j<4;j++){
 double h=-70+70*j;line(-225,h+23,225,h+23,0xccc2ae,2);
 push(-214,h,1,j%2?-2:1);txt(songs[j],0,0,33,ink,HAND,180,0);if(j!=3)txt(artist[j],198,0,25,ink,HAND,124,0);end();}
 if(T>t){txt("start here!",179,-103,27,blue,HAND);if(T>t+.13)arrow(117,-108,-204*ramp(t,.64),14,blue,4);}
 if(T>t+2.8){txt("play this last!",158,104,25,blue,HAND,167);if(T>t+2.93)arrow(63,103,-182*ramp(t+2.8,.62),-17,blue,4);}
 strike(-123,141,208,t+7.3,russet);
 if(active){if(T<203.7)ring(-122,-70,102,30,201.3,teal);else if(T<207.57)ring(-131,67,92,29,204.92,teal);else ring(-124,141,114,40,210,russet);}
 end();
}
void password(bool result){
 bg(grape,1);lp(267,355,1.51,mint);tag("SPOTIFY",263,535,31,butter);
 window(856,355,652,412,"Sign in");txt("Password",601,275,30,ink,BOLD,0,0);
 rr(855,356,529,89,12,cream,ink);for(int j=0;j<8;j++){if(T>31.32+j*.19)dot(641+43*j,356,11,j==7?coral:ink);}
 if(!result){if(T>=33.82)balloon(858,475,495,T<36?"Close enough?":"Creative spelling?",butter);cursor(1043,379,.86);}
 else{cross(1072,354,1.14);txt("Password doesn’t match.",855,468,38,russet,HEAVY);reveal("Only an exact match gets you in.",639,602,886,42.28,mint,-1,42);}
}
void algorithm(double t){
 bg(dark,2);tag("IF",639,153,29,butter);balloon(637,263,709,"Does the password match?",white,44);
 double a=65.08;for(int j=0;j<8;j++)if(T>a+j*.21)dot(487+43*j,352,10,(j==7&&T>74.34)?coral:cream);
 for(int j=0;j<2;j++){double z=j?74.15:67.83;C c=j?rose:mint;double x=j?945:332;
 if(T<z)continue;routeLine(638+(j?191:-191),327,j?124:-124,90,z,.91,c);
 if(T>z+.47){enter(x,515,z+.47);label(0,0,529,151,20,c);
 txt(j?"ELSE":"THEN",0,-35,29,ink,MONO);txt(j?"Try again.":"Open the app.",0,24,44,ink,HEAVY);end();}
 if(T>z+1.33)tag(j?"NO":"YES",x+(j?131:-131),386,24,c);}
 if(T>79.59)txt("Password doesn’t match.",945,628,30,white,BOLD);
}
void dish(double x,double y,double s,int v){
 push(x,y,s);oval(0,9,135,65,sky,ink,6);oval(0,-4,134,63,white,ink,5);oval(0,-6,108,44,cream,ink,3);
 if(v==0){for(int i=0;i<4;i++){oval(0,-15-12*i,78,27,0xbe6837,ink,4);oval(0,-20-12*i,78,25,0xf7ba58,ink,4);}rr(0,-63,49,22,6,butter,ink,3);}
 else if(v==1){for(int i=0;i<3;i++){push(-24+17*i,-6-21*i,.92,-3);rr(0,0,127,34,11,i==1?mint:gold,ink,4);end();}}
 else for(int j=0;j<10;j++)dot(-64+32*(j%5),-6-26*(j/5)+9*sin(j*4),22,j%2?coral:mint,ink,4);end();
}
void cook(double x,double y,double s,bool chef){
 push(x,y,s);
 if(chef){face(0,9,1,coral,ink,0xd18b5b);rr(0,-92,124,61,7,white,ink);
 for(int j=-1;j<=1;j++)dot(j*45,-127+11*abs(j),38,white,ink);
 rr(0,-102,113,59,5,white);for(int j=-1;j<=1;j++)line(j*30,-115,j*30,-96,lav,5);}
 else{rr(0,71,168,98,20,lav,ink,6);rr(0,-41,153,130,19,mint,ink,6);rr(0,-52,116,60,15,ink);
 for(int j:{-1,1})dot(j*28,-52,11,butter);rr(0,-2,70,11,3,ink);line(0,-106,0,-139,ink,8);dot(0,-139,13,coral,ink);cog(0,65,.39,butter,60*T);}
 end();
}
void kitchen(int k,double t){
 bg(sea,3);rect(0,496,1280,224,peach);line(0,496,1280,496,ink,7);checks(661,31,cream,coral);
 cook(253,345,1.32,false);cook(1020,362,1.09,true);
 tag("WRITTEN STEPS",240,137,26,lav);tag("LEARNED PATTERNS",1027,134,25,butter,3);
 if(k==12||k==13){page(543,344,1.44,white,-5,e(100,2));dish(744,412,.78,1);if(T>107)ring(545,344,120,154,107.4,butter);}
 if(k==14||k==15){double p=.5-.5*cos((T-112)*2.51);push(590,306,1,-24-38*p);rr(0,0,111,134,8,sky,ink);rr(72,-1,41,53,9,mint,ink);for(int j=0;j<4;j++)line(-46,-41+26*j,-11,-41+26*j,ink,4);end();
 for(int j=0;j<7;j++)dot(637+5*sin(13*j),369+fmod(127*T+11*j,88),6,cream);
 path(497,446);L(795,446);Q(762,564,647,558);Q(521,565,497,446);paint(blue,ink,7);
 for(int j=0;j<2;j++){double a=pop(115.4+j*1.98);if(a>0)dish(213+843*j,547,a,0);}}
 if(k==16){for(int j=0;j<3;j++){double a=pop(123+j*1.3);if(a>0)dish(565+j%2*149,294+109*j,.7*a,j);}}
 if(k==17){lineUp(636,241,491,128.14,"Pair ingredients",1,mint);lineUp(636,362,491,132,"Try a method",2,lav);lineUp(636,482,491,134.8,"Make a swap",3,butter);}
 if(k==18){for(int j=0;j<3;j++){double a=pop(138.2+1.64*j);if(a>0)dish(386+252*j,492,.92*a,j);}}
 if(k==12)reveal("Two ways to cook",640,579,545,100,butter);
 if(k==13)reveal("Follow the recipe.",640,579,545,105.28,butter);
 if(k==15)reveal("Same recipe. Same result.",640,589,641,118.53,white,1);
 if(k==18)reveal("Different dishes",642,594,592,142.78,butter);
}
void draw(int k,double t){
 if(k==0||k==1){
 bg(blue,2);head(k?"Two differences":"What happens on a second try?");
 if(!k){for(int j=0;j<2;j++){double a=.39+3.43*j;if(T<a)continue;enter(346+583*j,409,a,j?3:-3);label(0,0,492,287,19,j?mint:white);txt(j?"AI":"Calculator",0,-86,38,ink,HEAVY);txt(j?"Suggest a song.":"6 × 7",0,-8,48,ink,BOLD,424);if(T>a+1.25)txt(j?(T<7.48?"Levitating":"Blinding Lights"):"42",0,83,44,grape,SERIF,440);end();}}
 else{lineUp(640,310,902,12.3,"Learn patterns from examples",1,butter,42);lineUp(640,468,902,16.84,"Work with messy information",2,mint,42);}
 }else if(k==2){
 bg(grape,1);head("Unstructured data");for(int j=0;j<3;j++){double a=19.74+1.83*j;if(T<a)continue;enter(237+402*j,403,a,j*4-4);label(0,0,350,310,18,accents[j]);
 if(!j){txt("“What should",0,-53,39,ink,BOOK);txt("we play?”",0,-5,39,ink,BOOK);}
 if(j==1)lp(0,-28,.74,rose);if(j==2)txt("start here!",0,-37,51,ink,HAND);txt(vector<string>{"Language","Images","Handwriting"}[j],0,102,34,ink,HEAVY);end();}
 }else if(k==3||k==6){bg(sea,2);lead("Traditional","software");cog(844,326,1.67,butter,T*26);cog(1047,457,1.28,lav,-T*26+18);}
 else if(k==4||k==5)password(k==5);
 else if(k==7){bg(blue,1);head("Written instructions");for(int j=0;j<2;j++){if(T<50+j*2.48)continue;enter(349+j*574,398,50+j*2.48,j?2:-2);label(0,0,487,269,17,white);txt(j?"Spreadsheet":"Calculator",0,-83,38,grape,HEAVY);txt(j?"=SUM(20,22)":"6 × 7",0,0,40,ink,MONO);if(T>51.03+j*2.4)txt("42",0,80,57,teal,HEAVY);end();}}
 else if(k==8)algorithm(t);
 else if(k==9)wipeText("Same input. Same rule.","Same result.",t,sea);
 else if(k==10||k==11){bg(grape,2);lead(k==10?"Learn from":"People write",k==10?"examples.":"the code.",316,311,542,68);
 for(int j=0;j<3;j++){double p=pop(88.42+j*.48);if(p)page(762+132*j,277+22*abs(j-1),1.04*p,accents[j],(j-1)*8);}
 cog(907,455,1.01,butter,T*47);reveal(k==10?"Use the patterns.":"AI generates the answer.",645,597,731,k==10?91.16:96.8,mint);}
 else if(k<=18)kitchen(k,t);
 else if(k==19||k==20){bg(blue,2);head("Structured data");list(640,410,1.09,147.67);if(k==20){if(T<156.7)ring(640,456,341,57,154.36,butter);else ring(399,421,132,223,156.93,butter);}}
 else if(k==21||k==22){bg(grape,1);lead("Unstructured","data",314,331,530,61);memo(921,390,.99,4,162.65,false);if(k==22)reveal("Use what you have.",325,504,518,169.43,mint);}
 else if(k>=23&&k<=29){
 bg(sea,2);head(k==28?"How does AI know to skip it?":k==29?"Clues in the handwriting":"Same playlist. Different formats.",157,55);
 int col=T>=186.86&&T<191?min(2,int((T-186.86)/1.33)):-1;
 list(333,398,.96,k==23?175.38:0,col);
 memo(934,417,.865,2,k>=25?200.31:0,k>=26&&k<=28);
 if(k<25){tag("STRUCTURED",317,592,23,butter);tag("UNSTRUCTURED",934,623,22,mint);}
 if(k==28){reveal("Skip it or play it?",333,610,493,213.35,butter,-1,34);}
 if(k==29){glass(805+127*e(217.4,3),298+205*e(220.3,3),.73);reveal("Arrows and edits matter.",334,605,554,221.53,butter,-1,32);}
 }else if(k==30){bg(grape,2);memo(316,380,.83,-4,0,false);routeLine(555,379,125,0,225.55,.73);list(978,376,.86,226.46);reveal("What did the writer mean?",639,615,746,227.38,butter,-1,40);}
 else if(k==31||k==32){bg(dark,2);head("What could go wrong?");for(int j=0;j<2;j++){double z=230.29+j*3.64;if(T<z)continue;enter(342+j*596,394,z,j?2:-2);label(0,0,532,268,21,j?lav:mint);txt(j?"Learned pattern":"Written rule",0,-75,38,ink,HEAVY);txt(j?"Interpret the note":"Exact match?",0,1,36,ink,BOLD);txt(j?"Harder to predict":"Easy to check",0,82,40,ink,SERIF,464);end();}if(k==32)reveal("Check the result.",637,609,576,240.46,butter);}
 else if(k==33||k==34){bg(berry,1);head("Spot the mistake.",150,54);memo(323,417,.87,-3,0,false);list(928,387,.95,244.43,-1,true);if(T>246.71)ring(764,427,111,40,246.71,butter);if(k==34)reveal("Looks good. Still wrong.",876,599,663,250.6,butter);}
 else {bg(blue,2);lp(955,377,1.38,mint);lead("Different jobs","need different tools.",333,309,574,66);reveal("Choose the tool that fits the work.",394,506,699,255.9,butter,-2,38);}
}
