// Outside and inside the Chinese Room.
vector<double> starts={0,10.69,15,27.95,33,38.25,43.47,51.53,58.2,62.54,66.83,70.95,74.57,77.19,81.06,86.78,91.62,98.48,102.52,107.84,112,118.77,124.11,127.26,131.28,136.52,150.45,159.91,169.45,173.75,177.27,184.61,192.45};
vector<double> wipes={15,38.25,58.2,81.06,98.48,131.28,169.45,192.45};
string askCN="你好吗？",ansCN="我很好，谢谢！";
void noteCN(double x,double y,double s,bool reply,bool trans,double a=0){
 push(x,y,s,a);label(0,0,reply?436:337,trans?153:98,8,reply?mint:cream,5,7);
 txt(reply?ansCN:askCN,0,trans?-26:0,54,ink,ZH,403);
 if(trans)txt(reply?"I’m fine, thank you!":"How are you?",0,42,32,ink,BOOK,394);end();
}
void wall(bool reply){
 bg(blue,2);rect(640,81,640,639,sea);rect(0,554,1280,168,peach);line(0,554,1280,554,ink,6);
 label(639,302,54,427,2,berry,5,4);rr(601,361,28,19,6,gold,ink);dot(578,361,22,butter,ink);
 tag("OUTSIDE",273,150,27,butter);tag("INSIDE",982,150,27,mint);
 face(212,364,1.27,lav,ink,0xe7a471);face(367,387,1.06,butter,0x68302c,0xb46a43);
 face(959,354,1.27,blue,ink,peach);rr(960,493,472,26,5,butter,ink);rr(956,438,134,72,4,white,ink);txt("RULES",956,438,26,ink,HEAVY);
 if(T<51.52){reveal("Can’t read Chinese",945,582,472,44.92,cream,2,37);return;}
 double p=reply?e(74.59,2.13):e(52.53,2.94);
 noteCN(reply?975-671*p:291+651*p,579,reply?.84:.97,reply,false,3-6*p);
 if(!reply&&T>55.72)reveal("How are you?",943,221,354,55.72,butter,-2,35);
 if(reply&&T>77.45)reveal("I’m fine, thank you!",309,221,465,77.45,mint,1,35);
 if(reply&&T>78.47)tag("FLUENT?",931,537,28,butter);
}
void chart(int k){
 bg(sea,2);head(k==9?"Look up the symbols":"Match the reply",160);
 label(640,384,1081,303,20,white);string a[]={"早上好！",askCN,"再见！"},b[]={"早上好！",ansCN,"再见！"};
 for(int j=0;j<3;j++){double y=296+j*87;
 if(j==1&&T>64.6)rr(640,y,1048*e(64.6,.7)+1,80,11,butter);
 txt(a[j],358,y,48,ink,ZH);arrow(570,y,99,0,teal);txt(b[j],912,y,45,ink,ZH);}
 if(k==9){glass(382+134*e(65.12,.6),287+99*e(63.78,1.14),.71);}
 if(k==10){ring(919,381,211,49,67.72,russet);reveal("Follow the rulebook.",642,604,602,68.38,mint);}
 if(k==11){push(0,110*(1-pop(71.12)));noteCN(886,591,.78,true,false,-2);end();txt("I’m fine, thank you!",341,597,39,cream,HEAVY);}
}
void pizza(double x,double y,double s,double a){
 push(x,y,s,a);dot(0,10,147,ink);dot(0,0,151,0xe69346,ink,7);dot(0,0,127,coral,ink,4);dot(0,0,116,butter);
 for(int i=0;i<8;i++){push(0,0,1,i*45);line(0,0,0,-150,ink,4);dot(33,-84,17,russet,ink,3);oval(14,-46,8,13,teal,ink,2);end();}end();
}
void bubble(double x,double y,double w,string s,C c,double start){
 if(T<start)return;enter(x,y,start);balloon(0,0,w,s,c,34);end();
}
void example(int k,double t){
 bg(k<19?blue:plum,1);
 if(k<19){
 pizza(292,381,1.27,-12+e(98.6,3)*34);window(871,376,685,403,"Search");
 txt("How do I keep cheese",868,305,37,ink,HEAVY);txt("from sliding off my pizza?",868,356,38,ink,HEAVY);
 if(k==18){reveal("AI suggested glue.",869,463,567,102.68,rose,1,40);reveal("WRONG     •     DON’T TRY IT",866,590,594,102.82,butter,-1,34);cross(398,493,pop(103.42)*4.9,russet);}
 }else if(k==19||k==20){
 head("Where did that come from?",168);window(644,385,966,307,"Reddit comment");
 txt("A joke about glue in pizza sauce",641,367,43,ink,BOOK,858);line(266,447,737,447,smoke,8);line(268,479,504,479,smoke,8);
 if(k==19)glass(859-294*e(108.2,2.7),382,.82);
 if(k==20){tag("DEADPAN",935,462,30,butter,-6);reveal("It sounded like real advice.",645,598,770,112.87,mint);}
 }else{
 head(k==21?"What did AI miss?":"Real text. Wrong meaning.",166);
 for(int j=0;j<2;j++){double z=118.85+j*2.48;if(T<z)continue;enter(343+j*596,370,z,j?3:-3);label(0,0,522,240,19,j?rose:mint);txt(j?"The context":"The comment",0,-57,41,ink,HEAVY);
 if(j)cross(-128,37,1.59);else tick(-112,38,1.63);txt(j?"Missed":"Found",45,36,46,ink,HEAVY);end();}
 if(k==22)reveal("Real comment. Bad advice.",639,584,781,124.26,butter);
 if(k==23)reveal("Check what the source means.",639,584,859,127.44,butter);}
}
void compare(int k,double t){
 bg(k==25?grape:k==26?sea:blue,2);
 string labels[]={"You and AI","Experience and meaning","Choosing words","Uncertainty"};
 head(labels[k-24],155,56);
 double revealAt[]={133.48,145.32,155.63,165.53};
 for(int j=0;j<2;j++){
 double x=344+j*594;label(x,405,534,356,18,j?lav:cream);txt(j?"AI":"You",x,269,39,ink,HEAVY);line(x-240,313,x+240,313,ink,4);
 if(k==24){
 if(j){cog(x-49,423,.78,butter,42*T);cog(x+72,469,.69,sky,18-42*T);}else face(x,438,.85,blue,ink,peach);
 }else{
 double at=j?revealAt[k-24]:t+1.55;
 if(T<at){for(int h=-1;h<=1;h++)dot(x+31*h,439-6*sin(5*T+h),8,grape);continue;}
 enter(x,437,at);
 if(k==25){txt(j?"Learned patterns":"Memories",0,-64,42,ink,HEAVY,469);txt("+",0,-3,45,grape,HEAVY);txt(j?"Your prompt":"Lived experience",0,67,38,ink,HEAVY,469);}
 if(k==26){
 txt(j?"Predict the next word":"Choose what to say",0,-63,37,ink,HEAVY,472);
 string w=type("The pizza was hot.",at+.53,j?2.23:1.32);
 balloon(0,31,464,w,white,33);if(j&&T>158.26)tag("REPEAT",126,112,22,butter);}
 if(k==27){balloon(0,-26,461,j?"Definitely.":"I’m not sure.",white,40);
 if(T>at+1.14){txt(j?"Can still be wrong":"Can notice doubt",0,67,37,j?berry:teal,HEAVY,476);}}
 end();}
 }
}
void draw(int k,double t){
 if(k==0||k==1){bg(blue,1);window(640,381,995,476,"AI chat");bubble(863,269,459,type("How does a joke work?",.32,1.86),blue,.1);
 bubble(494,385,598,type("It sets up an expectation...",3.23,1.82),mint,3.06);bubble(852,477,481,"And then?",cream,6.34);
 bubble(435,551,490,"Sorry, I lost the punchline.",lav,8.47);if(k==1)reveal("Is someone in there?",629,403,739,11.69,butter,-4,51);}
 else if(k==2){bg(dark,2);title("Does AI",639,271,102);if(T>17)title("actually think?",639,398,104,butter,SERIF,1098);if(T>20.14)reveal("Does it understand the way you do?",637,553,910,20.14,mint,-1,42);}
 else if(k==3){bg(sea,2);head("What can it do?");lineUp(642,300,793,28.06,"Finish your sentence",1);lineUp(642,421,793,29.6,"Write code",2,mint);lineUp(642,541,793,31.08,"Explain a poem",3,lav);}
 else if(k==4)wipeText("Sounding human","doesn’t prove understanding.",t);
 else if(k==5){bg(grape,1);lead("The Chinese","Room",338,338,568,78);noteCN(912,279,1,false,false,-5);noteCN(945,444,1,true,false,4);tag("THOUGHT EXPERIMENT",635,583,28,mint);}
 else if(k==6||k==7||k==12||k==13)wall(k>=12);
 else if(k==8){bg(blue,2);face(306,395,1.71,lav,ink,peach);noteCN(845,316,1.18,false,false,-3);reveal("Can’t read the note",836,479,577,60.51,butter);}
 else if(k<=11)chart(k);
 else if(k==14)wipeText("A convincing answer","doesn’t prove understanding.",t,grape);
 else if(k==15){bg(blue,2);title("Producing an answer",640,283,69);txt("≠",640,388,83,butter,HEAVY);title("understanding it",640,488,69,cream,SERIF);}
 else if(k==16){bg(sea,1);lead("How an LLM","responds",313,333,528,67);
 if(T<94.5){bound(905,367,1.25,cream,"Rulebook",-6);strike(902,311,245,93.12);}
 else{for(int j=0;j<3;j++)page(777+j*130,274,pop(94.6+j*.3),accents[j],j*5-5);cog(903,446,1.01,butter,T*42);reveal("Learned patterns → prediction",647,591,837,95.8,mint,-1,41);}}
 else if(k<=23)example(k,t);
 else if(k<=27)compare(k,t);
 else if(k==28)wipeText("Similar answers.","Different processes.",t);
 else if(k==29||k==30){bg(grape,2);lead("AI can do","useful work.",312,363,547,66);page(900,337,1.71,cream,-5,1-e(177.53,1.44)*.58);if(T>=179.43){window(945,406,448,213,"Code");txt(type("print('Hello!')",179.4,1.35),947,427,33,ink,MONO);}reveal("Summarize",825,559,395,177.74,butter);}
 else if(k==31){bg(sea,2);head("Does the answer prove it?");noteCN(350,366,1.12,false,true,-4);routeLine(562,380,92,0,185.2,.67);noteCN(933,365,1.04,true,true,3);reveal("Sounding human isn’t enough.",642,570,832,187.8,butter);}
 else{bg(grape,2);title("Sounds human.",638,229,71);if(T>193.93)title("Works differently.",640,345,75,mint,SERIF);reveal("A convincing answer doesn’t prove understanding.",640,507,1146,195.6,butter,-2,42);}
}
