void counter(C wall=teal){
 bg(wall,3);rect(0,532,1280,188,0xffd6a4);line(0,531,1280,531,ink,6);checks(637,42,cream,coral);line(0,636,1280,636,ink,6);}
void intro(){
 counter();
 double b=pop(5.93,.52);
 push(341,320,1,-5);
 tag("FINISH THE PHRASE",0,-167,23,butter,1);
 title("Peanut",0,-68,120,cream,HEAVY,528);
 title("butter",0,33,120,cream,HEAVY,508);
 txt("and", -143,149,74,cream,SERIF);
 line(-34,202,218,202,cream,6);
 if(T<5.93){for(int i=0;i<3;i++){double t=2.34+i*.56;dot(47+42*i,153,10*pop(t,.2),butter);}}
 else{push(96,141,b,-5);title("jelly",0,0,95,butter,SERIF);end();}
 end();
 oval(926,570,265,32,0xd99764);
 push(823-32*b,391,1.33,-6);jar(0,0,1);end();
 if(T<5.93){push(1090,340,1,8);title("?",0,0,220,butter,HEAVY);end();}
 else{jar(1061,399+285*(1-b),1.26*b,true,7); }
 if(T>7.43){double t=e(7.43,.5);push(928,133-225*(1-t),.86,-2);label(0,0,452,76,38,mint);gear(-174,0,.29,70*T);txt("A learned pattern",29,0,34,ink,HEAVY);end();}
}
void chat(){
 bg(blue,1);double p=e(15.15,.73);push(640,399+525*(1-ramp(10.4,.56)),1-.245*p);
 if(p>0){label(0,90,813,494,45,mint,6,12);for(int i=0;i<4;i++)dot(i%2?378:-378,i<2?202:304,9,ink);
 gear(-264,230,.93,40*T);gear(-115,249,.69,-53.333*T+14,coral);txt("LLM",130,225,117,ink,HEAVY);txt("THE ENGINE",132,297,31,ink,HEAVY);}
 push(0,-170*p);label(0,0,829,378,31,cream,6,13);line(-411,-117,411,-117,ink,5);
 for(int i=0;i<3;i++)dot(-369+33*i,-153,10,i==0?coral:i==1?butter:mint,ink,3);
 txt("ChatGPT",0,-152,29,ink,HEAVY);
 push(88,-39,pop(11.47,.36));rr(0,0,537,89,38,blue);txt("What goes with peanut butter?",0,0,31,white,BOLD);end();
 if(T>12.42){push(-233,86,pop(12.42,.28));rr(0,0,249,100,43,mint,ink,4);if(T<12.99)for(int i=0;i<3;i++)dot(23*i-23,4*sin(T*12+i),7,ink);else txt("Jelly!",0,0,43,ink,HEAVY);end();}
 if(T>13.8){push(341,-182,pop(13.84),-5);tag("THE APP",0,0,32);end();}end();end();
}
void acronym(){
 bg(coral,1);for(int i=0;i<3;i++){double b=pop(17.4+.08*i),z=pop(18.57+.465*i);
 push(249+388*i,354-31*z+480*(1-b),1,(i-1)*5*(1-z));label(0,0,323,320,45,i==0?butter:i==1?mint:lav,7,11);
 txt(i==2?"M":"L",0,0,246,ink,FAT);if(z>0){push(0,224,z);txt(i==0?"Large":i==1?"Language":"Model",0,0,61,white,HEAVY);end();}end();}
}
void definition(C c,string term,vector<string> lines){
 bg(c,2);push(327,389,1,-2);
 title(term,0,-126,122,cream,HEAVY,551);line(-243,-26,243,-26,butter,6);
 for(int i=0;i<lines.size();i++)txt(lines[i],0,45+i*59,42,cream,BOLD,565);
 end();
}
void scaleScene(){
 definition(teal,"Large",{"Contains a huge number","of internal settings","learned during training."});
 // A bank of controls represents values learned during training.
 push(942,394+716*(1-ramp(20.38,.59)),1,3);
 label(0,0,502,455,39,cream,6,11);
 for(int i:{-1,1})for(int j:{-1,1}){dot(i*219,j*197,9,ink);line(i*219-4,j*197+3,i*219+4,j*197-3,cream,2);}
 rr(0,-164,402,70,14,ink);
 for(int i=0;i<20;i++){
   int bars=1+int(3*jitter(i+24)+1.18*sin(6*T+i*.68)*(1-e(23.7,.9)));
   for(int b=0;b<3;b++)rr(-176+i*18.5,-151-13*b,13,8,2,bars>b?(b==2?butter:mint):0x46405b);
 }
 for(int i=0;i<8;i++)for(int j=0;j<5;j++){
   int n=i+j*8;
   double active=pop(20.46+n*.029,.36);
   if(active<=.001)continue;
   double f=e(21.03+.89*jitter(35+n),1.93+.42*jitter(n));
   push(-195+56*i,-78+57*j,active,mix(-124,117-239*jitter(92+n),f)+80*sin(f*pi)*sin(4*f+n));
   dot(0,0,22,ink);dot(0,0,18,j==4?butter:(i%3==0?peach:mint));line(0,-14,0,-4,ink,4.5);end();
 }
 if(T>23.66){push(0,225,pop(23.66,.38));tag("LEARNED DURING TRAINING",0,0,21,butter,-5);end();}
 end();
}
void language(){
 definition(grape,"Language",{"Works with language","to read, write, summarize,","translate, and explain."});
 push(928,399,.96,-4);label(0,0,488,513,17,cream,5,11);
 for(int i=0;i<10;i++){dot(-203+44*i,-225,8,ink);rr(-203+44*i,-251,11,53,5,mint,ink,3);}
 double ts[]={27.26,27.78,28.29,28.94,29.63};string ss[]={"Reads","Writes","Summarizes","Translates","Explains"};
 for(int i=0;i<5;i++){double y=-146+81*i;line(-211,y+37,210,y+37,0xdac9af,2);double u=ramp(ts[i],.3);
 if(u>0){push(-150,y,u);txt(ss[i],0,0,49,ink,HEAVY,350,0);end();dot(-189,y,16,mint,ink,3);path(-197,y);L(-190,y+7);L(-178,y-9);stroke(ink,4);}}
 double p=0;for(int i=0;i<5;i++)p+=e(ts[i]-.19,.31);
 pencil(170+5*sin(T*3),-124+71*p,.49+.23*e(27.7,2.2),23+3*cos(4*T));end();}
void model(){
 definition(blue,"Model",{"A mathematical system","that uses learned patterns","to predict what comes next."});
 push(937,392);gear(-49,-39,1.83,22*T,butter);gear(190,5,.84,-48*T+14,coral);
 label(0,107,531,126,23,cream,6,9);txt("Roses are", -84,106,46,ink,BOLD);if(T<35.05)txt("…",117,108,51,berry,HEAVY);else{push(126,107,pop(35.05));rr(0,0,144,83,19,coral);txt("red",0,0,48,white,HEAVY);end();}end();}
void press(){
 bg(teal,2);
 txt("Before you type a prompt",640,143,59,cream,HEAVY);
 for(int i=0;i<8;i++){
 double p=fmod(.37*T+i*.125,1.);double x=mix(-140,815,p);
 page(x,383+33*sin(p*10),.89-.33*p,10*sin(p*11),i%2?cream:dark,i%2==0);}
 push(902,370);label(0,0,486,254,51,mint,6,11);for(int i:{-1,1})for(int j:{-1,1})dot(i*202,j*92,8,ink);
 gear(-93,-1,1,-62*T);gear(87,9,.95,65*T+14,coral);end();
 if(T>38.25){push(902,560,pop(38.32));tag("TRAINING",0,0,41,butter,-2);end();}
 txt("Examples",310,551,37,cream,BOLD);arrow(459,554,116,0,butter,7);
}
void familiar(){
 bg(dark,2,0x8985b4);
 double m=e(42.32,.62);
 push(640,375-199*m,1-.24*m);
 title("What comes next?",0,0,95,cream,HEAVY,1110);end();
 string prompts[]={"Twinkle, twinkle, little","Once upon a","Better late than"};
 string answers[]={"star","time","never"};
 C colors[]={butter,mint,lav};
 double starts[]={42.89,45.42,48.62},fills[]={44.76,46.27,50.24};
 for(int i=0;i<3;i++){
  double f=ramp(starts[i],.37),u=ramp(fills[i],.26);
  if(f<=0)continue;
  push(640,310+135*i+21*(1-f));alpha(f);
  line(-534,64,534,64,0x575377,2);
  txt("0"+to_string(i+1),-495,0,32,colors[i],MONO);
  txt(prompts[i],-417,0,54,cream,BOLD,622,0);
  arrow(241,0,64,0,colors[i],5);
  if(!u){
   line(361,35,521,35,colors[i],4);
   if(fmod(T-starts[i],.68)<.43)line(361,-23,361,20,colors[i],3);
  }else{
   push(440,0,.9+.1*u);alpha(u);
   rr(0,0,204,85,16,colors[i]);txt(answers[i],0,-2,54,ink,SERIF,174);end();
  }
  end();
 }
}
void patterns(){
 bg(blue,2);
 if(T<58.94){
 for(int j=0;j<4;j++)for(int i=0;i<9;i++){
 double p=fmod(.14*T+.11111*i+j*.47,1.),x=1770*p-240;
 push(x,147+j*145+8*sin(i+T),.87,5*sin(x*.009));page(0,0,.91,0,(j+i)%3?cream:mint);end();}
 push(640,393,1,-3);label(0,0,930,296,36,ink,4,11);rr(0,0,898,266,24,ink,cream,2.4);
 if(T<54.3){txt("Beyond familiar",0,-53,78,cream,HEAVY);txt("phrases",0,51,111,butter,SERIF);}
 else{txt("Billions",0,-53,110,butter,SERIF);txt("of sentences",0,59,77,white,HEAVY);}end();
 }else{
 double ts[]={58.94,61.55,62.82,64.26};string a[]={"Explain an idea","Ask a question","Solve a problem","Even misspell a word"};
 string b[]={"Ice floats because…","Why does ice float?","2, 4, 8, 16, 32…","definately"};C cols[]={mint,butter,lav,peach};
 for(int i=0;i<4;i++){double p=ramp(ts[i],.42);if(p<=0)continue;push(640-1320*(1-p),168+141*i);label(0,0,1106,115,18,cream,5,7);rr(-526,0,49,110,15,cols[i]);txt(a[i],-456,0,40,ink,HEAVY,463,0);arrow(15,0,61,0,ink,5);
 txt(b[i],310,0,i==3?55:40,i==3?berry:ink,SERIF,418);if(i==3){path(177,32);for(int j=0;j<39;j++)L(177+7*j,32+3*(j%2?1:-1));stroke(coral,3.2);}end();}
 }}
void conveyor(double x,double y,double w){
 label(x,y,w,61,31,ink,3,3);for(int i=0;i<int(w/62);i++){double xc=x-w/2+35+i*62;dot(xc,y,22,cream);push(xc,y,1,180*T);line(-12,0,12,0,ink,5);end();}}
void how(){
 bg(grape,2);
 push(640,161,ramp(66.19,.45));label(0,0,962,110,43,cream,5,8);txt("How do I make a sandwich?",0,0,59,ink,HEAVY,910);end();
 double b=ramp(67.8,.55);
 push(640,352+570*(1-b));gear(-351,0,1,62*T);gear(-194,27,.72,-86*T,coral);
 txt("Learned patterns",-271,125,31,cream);txt("+",-10,5,88,butter,HEAVY);
 if(T>=69.67){push(286,0,pop(69.75));page(-11,0,.95,-12,mint);page(23,0,.95,8);txt("Words so far",0,125,31,cream);end();}
 end();double pr=ramp(71.27,.59);push(640,591+300*(1-pr));
 label(0,0,997,131,27,mint,5,8);
 string words[]={"Start","with","two","slices","of","bread."};double on[]={73.59,74.86,75.34,75.69,75.92,76.12};double x=-427;
 for(int i=0;i<6;i++){double w=tw(words[i],54,HEAVY);if(T>=on[i]){push(x+w*.5,0,pop(on[i],.25));txt(words[i],0,0,54,ink,HEAVY);end();}
 else{if(fmod(T,.62)<.4)line(x, -29,x,29,ink,5);break;}x+=w+25;}
 end();}
void context(){
 bg(cream,3,0xc76e39);
 double split=e(80.46,.74);double slide=138*split;
 txt("Peanut butter and",364,342-slide,63,ink,HEAVY,625);
 if(T>78.58){push(763,342-slide,ramp(78.58));arrow(-56,0,109,0,ink,8);end();}
 if(T>=79.78){push(1024,337-slide,pop(79.78),-4);jar(-102,0,.55,true,-7);txt("jelly",82,0,69,berry,SERIF);end();}
 if(T>80.52){
 line(70,325,1210,325,0xc9af8c,3);
 push(0,560*(1-ramp(80.76,.65)));
 txt("Peanut butter and",366,417,63,ink,HEAVY,625);
 if(T>82.8){push(363,517,pop(82.8,.45),-4);rr(0,0,473,98,42,butter,ink,5);banana(-126,-2,.54);txt("banana",75,1,61,ink,HEAVY);end();}
 if(T>84.04){push(763,476,ramp(84.04));arrow(-56,0,109,0,ink,8);end();}
 if(T>86.45){push(1020,454,pop(86.45,.5));sandwich(0,0,.58,40+31*(1-e(86.62,.61)));txt("sandwich",0,116,58,teal,SERIF,382);end();}
 end();}
 if(T>87.45){push(640,660,pop(87.5));tag("Different context, different prediction",0,0,31,mint,0);end();}}
void phone(){
 bg(teal,1);
 double a=e(97.15,.72);
 push(850-523*a,396+792*(1-ramp(90.83,.72)),.93-.06*a,-2*(1-a));
 label(0,0,512,603,53,ink,6,10);rr(0,0,487,578,45,white);
 rr(0,-257,119,23,14,ink);txt("Sam",0,-198,31,ink,HEAVY);line(-237,-166,237,-166,ink,2);
 rr(-54,-112,322,68,30,0xece6ef);txt("What’s for lunch?",-54,-112,30,ink,BOLD);
 double tap=e(96.33,.18);rr(0,-18,450,78,39,cream,ink,3);
 string s="Peanut butter and";string m=s.substr(0,size_t(s.size()*e(93.37,.89)));if(tap>.3)m+=" jelly";
 txt(m,-200,-19,31,ink,BOLD,389,0);if(fmod(T,.66)<.43)line(-193+tw(m,31),-35,-193+tw(m,31),-1,blue,3);
 rr(0,149,456,221,22,lav);
 string opts[2][3]={{"honey","jelly","jam"},{"on","for","with"}};
 for(int i=0;i<3;i++){double xx=(i-1)*142;push(xx,81,1-.15*beat(96.2,.27)*(i==1));
 if(T>94.55){rr(0,0,132,60,12,i==1?butter:cream,ink,3);
 txt(opts[tap>.38][i],0,0,27,ink,HEAVY);}end();}
 for(int j=0;j<3;j++){string keys[]={"QWERTYUIOP","ASDFGHJKL","ZXCVBNM"};string k=keys[j];for(int i=0;i<k.size();i++){double x=(i-(k.size()-1)/2.)*42,y=142+42*j;
 rr(x,y,36,36,6,cream);txt(k.substr(i,1),x,y,19,ink,HEAVY);}}
 if(T>95.38 && T<97.19){double u=e(95.38,.76)-e(96.62,.56);
 if(T>96.26 && T<96.65){pen(ink,2);CGContextStrokeEllipseInRect(g,CGRectMake(-92*e(96.25,.38),81-92*e(96.25,.38),184*e(96.25,.38),184*e(96.25,.38)));}
 push(189*(1-u),81+323*(1-u),1-.16*beat(96.17,.31),-24);
 path(0,126);L(-25,88);Q(-49,57,-28,53);L(-13,66);L(-13,8);Q(0,-13,13,8);L(13,46);Q(29,36,38,53);Q(59,46,64,63);Q(93,61,82,98);L(73,126);paint(peach,ink,5);end();}end();
 if(T<97.15){push(311,348,1,-4);title("You",0,-14,131,cream);title("tap.",0,119,146,butter,SERIF);end();
 }
 else{push(919+813*(1-a),382);
 title("An LLM",0,-146,104,cream,HEAVY,565);title("keeps going.",0,-40,97,butter,SERIF,595);
 conveyor(0,161,590);
 string w[]={"jelly","for","lunch"};double on[]={100.30,100.98,101.68};
 for(int i=0;i<3;i++){if(T>=on[i]){push((i-1)*183,73-280*(1-pop(on[i],.48)));label(0,0,165,88,18,i==0?lav:i==1?mint:butter);txt(w[i],0,0,47,ink,HEAVY,148);end();}}
 end();}
}
void order(){
 bg(blue,3);
 double shift=e(124.5,.65);
 push(640,353+630*(1-ramp(103.45,.46))-29*shift);
 label(0,0,1101,438,36,cream,6,11);
 for(int i=0;i<32;i++){double x=-515+i*33.2;dot(x,-193,6,ink);}
 tag("LUNCH ORDER",0,-142,24,butter,-2);
 txt("I want to buy",0,-48,65,ink,HEAVY);
 line(-476,10,476,10,0xe7c8a4,2);line(-476,103,476,103,0xe7c8a4,2);
 txt("peanut butter and",-457,57,54,ink,HEAVY,492,0);
 double times[]={108.15,119.03,123.68},adds[]={111.28,120.31,124.66},xx[]={125,258,396};
 double widths[]={138,107,151};string names[]={"jelly","for","lunch"};C cs[]={lav,mint,butter};
 int n=T<111.5?0:T<120.53?1:T<124.9?2:3;
 if(n<3){double d=(n==0?103.65:n==1?111.58:120.61);if(T>d){
 double k=ramp(d,.39);push(xx[n],57,k);
 if(T<adds[n]){line(-widths[n]*.42,35,widths[n]*.42,35,berry,5);txt("?",0,-3,53,berry,HEAVY);}end();}}
 if(shift<.99){
 push(0,295+shift*350);gear(-317,2,.56,T*136,butter);txt("Next word", -111,0,47,cream,BOLD);arrow(48,2,88,0,cream,6);
 rr(269,0,194,92,18,ink,white,3);
 if(n<3 && T<times[n])for(int i=0;i<3;i++)dot(244+25*i,6*sin(9*T+2*i),7,cream);
 end();}
 for(int i=0;i<3;i++){if(T<times[i])continue;double u=e(adds[i],.52);
 double x=mix(269,xx[i],u)+83*sin(u*pi),y=mix(295,57,u);
 push(x,y,pop(times[i],.31)*(1.14-.14*u),-8*sin(u*pi));rr(0,0,widths[i],76,13,cs[i],ink,3.5);
 txt(names[i],0,0,46,ink,HEAVY,widths[i]-12);end();}
 if(T>112.3 && T<118.2){
 double v=e(112.3,.28)-e(117.8,.4);double u=e(112.3,1.1);
 push(-210,157,v);rr(0,0,479,58,26,mint);txt("The updated sentence",0,0,31,ink,HEAVY);
 path(249,1);Q(332,5,332,-45);stroke(teal,5);path(321,-35);L(332,-48);L(343,-35);stroke(teal,5);end();
 if(T>113 && T<115.86){double f=e(113,.8)-e(115.03,.8);line(-427,93,-427+601*f,93,teal,5);}}
 if(T>121 && T<124.4){
 push(-209,157,pop(121.04)*(1-e(124.04,.34)));rr(0,0,479,58,26,mint);txt("Now it includes “for”",0,0,31,ink,HEAVY);end();}
 end();
 if(T>124.95){string s[]={"Add a word","Use all the words","Predict again"};for(int i=0;i<3;i++){double p=pop(i==0?125:i==1?125.89:127.48,.38);if(p<.01)continue;
 push(230+i*413,611,p);label(0,0,338,95,18,cs[i]);txt(s[i],0,0,37,ink,HEAVY,311);if(i<2)arrow(188,0,41,0,cream,6);end();}}
}
void branches(){
 bg(grape,1);
 txt("I want to buy peanut butter and jelly for",640,155,56,cream,HEAVY,1145);
 for(int i=0;i<3;i++){double z=pop(129.04+i*.55,.5);if(z<.001)continue;double x=240+i*400;
 push(640,229,z);double d=x-640;path(0,-17);Q(0,16,d/2,23);Q(d,31,d,71);stroke(cream,6);path(d-13,60);L(d,74);L(d+13,60);stroke(cream,6);end();
 push(x,432,z,-4+4*i);label(0,0,335,185,29,i==0?butter:i==1?mint:lav,5,8);
 txt(i==0?"lunch.":i==1?"tomorrow.":"the picnic.",0,0,55,ink,SERIF,285);end();}
 if(T>131.27){push(640,624,pop(131.27));txt("Same start. Different answers.",0,0,52,cream,HEAVY,1070);end();}
}
void finale(){
 counter();push(640,178,1,-2);title("Training builds the patterns.",0,0,76,cream,HEAVY,1167);end();
 double h=ramp(136.89,.46);
 if(h>0){push(640,280,h);txt("The model uses those patterns to build your answer,",0,0,40,cream,BOLD,1154);end();}
 oval(660,555,463,42,0xda9668);
 jar(303,459+386*(1-pop(135.07,.56)),.94,false,-6);jar(985,459+386*(1-pop(135.47,.56)),.94,true,6);
 oval(641,550,237,46,cream,ink,6);oval(641,547,191,28,peach,ink,3);
 if(T>136.3){sandwich(640,459+404*(1-ramp(136.3,.72)),.78,49*(1-e(140.15,.95)),true);}
 if(T>140.1){push(641,620,pop(140.1,.47),-2);
 label(0,0,708,116,20,butter,5,9);
 string words[]={"one","word","at","a","time."};double x=-312,ts[]={140.10,140.50,140.79,140.98,141.12};
 for(int i=0;i<5;i++){double w=tw(words[i],62,SERIF);if(T>ts[i]){push(x+w/2,0,pop(ts[i],.2));txt(words[i],0,0,62,ink,SERIF);end();}x+=w+19;}end();}
 
}
void scene(){
 if(T<10.4)intro();else if(T<17.4)chat();else if(T<20.38)acronym();else if(T<25.21)scaleScene();else if(T<30.57)language();else if(T<36.33)model();else if(T<40.64)press();else if(T<51.12)familiar();else if(T<66.3)patterns();else if(T<76.75)how();else if(T<90.85)context();else if(T<103.47)phone();else if(T<128.94)order();else if(T<134.82)branches();else finale();
 for(double t:{10.4,17.4,36.33,51.12,66.3,76.75,90.85,103.47,128.94,134.82}){
 if(abs(T-t)<.26){push(-1160+3590*q((T-t+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();}}
}
