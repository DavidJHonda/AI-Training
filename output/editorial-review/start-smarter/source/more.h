// Keep the product, costs, launch audience and visual language consistent through the whole assignment.
void stampWord(string text,double x,double y,double w,C c,double t){
 if(T<t)return;
 push(x,y+18*(1-e(t,.24)),1,-3);alpha(e(t,.22));
 rr(0,0,w,53,7,paper,c,4);txt(text,0,0,27,c,HEAVY,w-22);end();
}
void launch(){
 const C rail=0x1d2540;
 bg(0xe7e4d5);
 rect(0,80,1280,87,rail);
 bottle(65,124,.207,-11);
 left("REFILL",107,124,36,mint,HEAVY,170);
 line(287,105,287,143,0x8890ad,2);
 left("Bottle launch",323,125,32,white,BOLD);
 double t=T;
 int k=t<58.27?0:t<70.36?1:t<84.7?2:3;
 const char* tab[]={"01   /   PRICING","02   /   EMAIL","03   /   RESEARCH","LAUNCH REVIEW"};
 txt(tab[k],1209,124,26,butter,MONO,510,1);
 // Notebook and working documents
 for(int i=0;i<21;i++)rule(0,184+i*27,1280,0xd6d3c9);
 if(k<3){
  rr(264,403,432,420,14,0xaca99f);
  rr(260,397,432,420,14,paper,ink,3);
  rr(873,403,722,420,14,0xaca99f);
  rr(869,397,722,420,14,white,ink,3);
  rr(260,225,425,68,11,lav);rr(869,225,715,68,11,mint);
  left("Coworker",74,225,32,ink,HEAVY);
  left("You",544,225,32,ink,HEAVY);
  txt("AI draft",448,225,23,ink,MONO,142,1);
  txt(k==0?"MATH":k==1?"WRITING":"RESEARCH",1194,225,23,ink,MONO,250,1);
  if(k==0){
   bottle(150,414,.65,-7);txt("$10",332,367,83,ink,HEAVY,187);
   txt("per bottle",331,445,32,muted,BOLD);
   stampWord("ACCEPTED",310,541,230,grape,48.62);
   eyebrow("PRICE",554,315,muted);eyebrow("COST",796,315,muted);eyebrow("PROFIT",1000,315,muted);
   rule(547,345,636);
   for(int j=0;j<2;j++){
    double t0=j?54.14:46.7;int y=408+j*113;
    if(t<t0)continue;
    if(j)accent(541,y,652,t0+1.32,0xffdf81,92);
    for(int n=0;n<5;n++){
     double tt=t0+n*(j?.37:.45);if(t<tt)continue;
     push();alpha(e(tt,.28));txt((j?vector<string>{"$11","−","$6","=","$5"}:vector<string>{"$10","−","$6","=","$4"})[n],610+122*n,y,52,n==4&&j?teal:ink,MONO);end();
    }
   }
   if(t>51.6 && t<54.7){double f=e(51.6,.75);cursor(1120-480*f,535-103*f,.69);}
   if(t>=55.75)txt("At the same $6 cost, $11 earns $1 more per bottle sold.",640,650,32,ink,HEAVY,1174);
   else txt(t<51.7?"What would you check before setting the price?":"Try a different price. Keep the cost the same.",640,650,32,ink,HEAVY,1174);
  }else if(k==1){
   for(int j=0;j<2;j++){
    double x=j?554:77;eyebrow("SUBJECT",x,307,muted);
    if(!j){
     left("Announcing our",x,379,36,ink,BOLD,360);left("new bottle",x,428,36,ink,BOLD,360);
     stampWord("AS WRITTEN",250,532,239,grape,61.1);
    }else{
     left("Announcing our new bottle",x,367,36,ink,BOLD,628);
     double f=e(65.15,.52);if(f>0)line(x-4,370,x-4+494*f,365,rust,6);
     if(t>65.92){
      string words=type("Refill between classes.",65.92,1.95);
      left(words,x,462,49,blue,HEAVY,628);
      if(t<68.6){double z=tw(words,49,HEAVY);line(x+z+8,433,x+z+8,492,blue,4);}
     }
     if(t>68.08){line(x,510,x+510*e(68.08,.68),510,teal,6);left("A benefit the reader can picture.",x,558,30,teal,BOLD,628);}
    }
   }
   txt(t<65.18?"What does the customer get?":"Lead with what the bottle helps someone do.",640,650,33,ink,HEAVY,1160);
  }else{
   eyebrow("AUDIENCE",77,307,muted);
   txt("Everyone",260,401,53,ink,HEAVY,353);
   stampWord("UNCHECKED",259,532,242,grape,73.15);
   left("Who would buy it?",550,302,36,ink,HEAVY,620);
   rule(550,343,636);
   for(int j=0;j<2;j++){
    double tt=j?77.6:74.66;if(t<tt)continue;
    push(550,398+102*j+20*(1-e(tt,.4)));alpha(e(tt,.4));
    left(j?"Orders":"Survey",0,0,30,muted,BOLD,123);
    line(158,-29,158,29,0xc6c6d4,3);
    left(j?"Teams ordered in bulk.":"Players refill at practice.",186,0,33,ink,BOLD,430);
    if(t>=79.35+j*.53)line(187,27,187+357*e(79.35+j*.53,.55),27,teal,5);
    end();
   }
   left("Illustrative sources",550,568,22,muted,MONO);
   if(t<80.43)txt("What do the two sources suggest?",640,650,34,ink,HEAVY,1174);
   else{rr(640,650,848,63,8,navy);txt("First audience to test?  School teams.",640,650,34,mint,HEAVY,813);}
  }
 }else{
  rr(640,407,1192,442,14,paper,ink,3);
  rr(519,235,396,60,6,lav);rr(972,235,477,60,6,mint);
  txt("Coworker",519,235,34,ink,HEAVY);txt("You",972,235,34,ink,HEAVY);
  int focus=t<88?-1:t<91.4?0:t<94.5?1:t<98.3?2:3;
  for(int j=0;j<3;j++){
   double y=325+103*j;rule(78,y-51,1124);
   if(focus==j||focus==3)rr(972,y,477,80,7,0xffe5a1);
   left(vector<string>{"Price","Subject","Audience"}[j],82,y,33,muted,BOLD,211);
   txt(vector<string>{"$10","Announcing our new bottle","Everyone"}[j],519,y,34,ink,BOLD,387);
   txt(vector<string>{"$11","Refill between classes.","Test school teams first."}[j],972,y,35,ink,HEAVY,450);
  }
  rule(78,581,1124);
  txt(t<88.3?"Same tool. What changed?":t<94.7?"Two similar drafts became two different plans.":t<98.3?"Was it a better prompt?":"You checked the math, rewrote the email and compared sources.",640,660,32,ink,HEAVY,1190);
 }
}


// A study session a student can follow, with the last question checked against the source.
void study(){
 if(T<110){
  bg(0x144c4e,2);
  head("How would you check it?",166,52);
  label(334,385,484,281,14,paper);
  left("PRODUCT LAUNCH",141,299,26,blue,MONO);
  left("Check the price",141,377,41,ink,HEAVY,400);
  left("against the costs.",141,434,41,ink,BOLD,407);
  if(T>92.1){arrow(605,380,69*e(92.1,.48),0,butter,6);}
  if(T>92.62){
   enter(945,385,92.62);
   label(0,0,484,281,14,mint);left("STUDY SESSION",-193,-86,26,teal,MONO);
   left("Check the answer",-193,-8,41,ink,HEAVY,400);left("against your notes.",-193,49,41,ink,BOLD,410);
   end();
  }
  if(T>95.07)txt("If something doesn’t line up, ask your teacher.",640,610,38,butter,BOLD,1149);
  return;
 }
 bg(0xece7fd);
 rect(0,80,1280,87,0x32285b);
 bound(70,125,.20,mint,"",0);left("Study notebook",117,124,34,white,HEAVY);
 line(440,103,440,144,0x938ab4,2);left("World history",478,124,29,lav,BOLD);
 txt("1450s   /   PRINTING",1224,125,23,cream,MONO,403,1);
 if(T<163.26){
  rr(242,420,396,467,16,white,ink,3);
  left("Your sources",76,237,35,ink,HEAVY);rule(76,280,333);
  string names[]={"Class notes","Slides","Video"};
  for(int j=0;j<3;j++){
   double tt=j?142.4+j*1.34:132;if(T<tt)continue;
   push(76+25*(1-e(tt,.43)),337+j*100);alpha(e(tt,.43));
   rr(26,0,47,56,7,accents[j],ink,3);
   if(j==2){path(19,-11);L(36,0);L(19,11);paint(ink);}
   else for(int k=-1;k<2;k++)line(15,9*k,36,9*k,ink,2);
   left(names[j],73,0,29,ink,BOLD,205);tick(309,0,.77);end();
  }
  if(T>=135.7 && T<140.35){
   double p=e(138,1.13);push(76,494+87*p,1,4*p);alpha(1-p);rr(154,0,330,76,7,0xffdbdc);left("Algebra notes",23,0,31,rust,BOLD);cross(291,0,.72);end();
  }
  if(T<149){
   const bool second=T>=140.35;
   eyebrow(second?"02    /    MATERIALS":"01    /    ORGANIZE",508,248,grape);
   left(second?"Include the full unit.":"One subject per notebook.",508,330,49,ink,HEAVY,712);
   if(!second){
    left("A history quiz should draw on",508,431,36,muted,BOLD,687);left("your history materials.",508,485,36,muted,BOLD);
    if(T>136)stampWord("Keep math separate",740,583,426,grape,136);
   }else{
    for(int j=0;j<3;j++){
     double f=pop(142.38+1.29*j);if(f>0)page(653+141*j,497+9*abs(1-j),1.31*f,accents[j],12*(j-1));
    }
    if(T>146.3)txt("All three sources are ready.",858,614,32,teal,HEAVY);
   }
  }else{
   eyebrow("03    /    ACTIVE RECALL",494,229,grape);
   if(T<153.6){
    left("Can you answer",494,339,62,ink,HEAVY,706);left("without looking?",494,423,62,grape,SERIF,706);
    if(T>150.64)left("Ask for the quiz first.",494,551,38,muted,BOLD);
   }else{
    rr(855,463,752,379,18,white,ink,3);
    left("YOUR PROMPT",516,319,24,grape,MONO);
    string l[]={"Generate a 10-question quiz","from these sources only.","Don’t show the answers yet.","Wait for mine, then grade me."};
    for(int j=0;j<4;j++){
     double tt=154.1+j*.28;
     if(T<tt)continue;
     double y=383+57*j;
     if(j==1)accent(505,y,493,157.23,0xffdf83,48);
     if(j==3)accent(505,y,637,160.36,mint,48);
     push();alpha(e(tt,.3));left(l[j],518,y,39,ink,BOLD,673);end();
    }
    rr(1112,610,151,55,26,grape);txt("Send",1112,610,27,white,HEAVY);
    if(T>162.28){double f=e(162.28,.76);cursor(1184-64*f,489+120*f,.55);}
   }
  }
  return;
 }
 rr(329,422,571,471,16,white,ink,3);
 eyebrow("QUIZ    /    QUESTION 10 OF 10",78,237,grape,495);
 left("What sped up copying",78,307,39,ink,HEAVY,496);
 left("in Europe in the 1450s?",78,356,39,ink,HEAVY,497);
 rule(78,402,491);
 if(T<166.7){
  left("Your answer",78,450,26,muted,BOLD);
  string s=type("The printing press.",164.74,1.14);
  left(s,78,512,41,blue,HEAVY,479);
  if(T<165.99)line(84+tw(s,41,HEAVY),490,84+tw(s,41,HEAVY),537,blue,3);
  rr(323,595,489,68,10,T>165.8?grape:0xe0daee);txt("Submit all 10 answers",323,595,29,T>165.8?white:muted,HEAVY);
  if(T>165.55)cursor(581-104*e(165.55,.83),547+47*e(165.55,.83),.62);
  eyebrow("YOUR TURN",676,292,grape);
  left("Answer first.",676,380,56,ink,HEAVY,535);left("Then check.",676,463,56,grape,SERIF,535);
  return;
 }
 left("Your answer",78,449,26,muted,BOLD);left("The printing press.",78,505,41,ink,HEAVY,478);
 rr(325,595,493,72,9,0xc6efdd);
 tick(116,594,.81);left("Correct",155,595,32,teal,HEAVY);
 rr(492,595,103,55,8,butter,ink,3);txt("[1]",492,595,30,ink,MONO);
 if(T<171.19){
  eyebrow("04    /    TRACE IT BACK",673,280,grape);
  left("Where did that",673,365,57,ink,HEAVY,544);left("answer come from?",673,437,56,ink,HEAVY,544);
  left("Open the citation.",673,531,37,grape,BOLD,535);
  double f=e(168.55,1.88);
  cursor(957-453*f,591+13*f-53*sin(pi*f),.66);
  if(T>170.43)ring(491,594,65,40,170.43,grape,.48);
 }else{
  double f=e(171.19,.46);
  push(651+135*(1-f),186);alpha(f);
  rr(293,234,584,467,8,paper,ink,3);
  left("[1]   CLASS HANDOUT",36,51,25,teal,MONO);
  left("Printing in Europe",36,116,44,ink,BOOK,509);rule(36,164,506);
  string lines[]={"In the 1450s, the printing","press made it faster to","produce copies of a text."};
  for(int j=0;j<3;j++){
   double y=221+55*j;accent(28,y,520,171.82+j*.42,0xffdd80,48);left(lines[j],39,y,36,ink,BOLD,495);
  }
  if(T>173.34){tick(57,412,.72);left("The source supports it.",99,411,32,teal,HEAVY,435);}
  end();
 }
}
void later(int i){if(i==6)launch();else study();}
