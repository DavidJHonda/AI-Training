// Keep the product, costs, launch audience and visual language consistent through the whole assignment.
void stampWord(string text,double x,double y,double w,C c,double t){
 if(T<t)return;
 push(x,y+18*(1-e(t,.24)),1,-3);alpha(e(t,.22));
 rr(0,0,w,53,7,paper,c,4);txt(text,0,0,27,c,HEAVY,w-22);end();
}
void launch(){
 double t=T;
 int k=t<58.27?0:t<70.36?1:t<84.7?2:3;
 bg(ocean,2);
 if(k<3)numberedHeading(k+1,startPoints::plan[k],133);
 else head("Launch review",133,55);

 // Keep the two roles in place as the assignment changes.
 push(0,21);
 if(k<3){
  label(260,397,432,420,16,paper);
  label(869,397,722,420,16,white);
  txt("Coworker",260,226,36,ink,HEAVY);
  txt("You",869,226,36,ink,HEAVY);
  line(72,263,448,263,ink,3);
  line(536,263,1202,263,ink,3);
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
   if(t>=55.75)txt("At the same $6 cost, $11 earns $1 more per bottle sold.",640,650,32,cream,HEAVY,1174);
   else txt(t<51.7?"What would you check before setting the price?":"Try a different price. Keep the cost the same.",640,650,32,cream,HEAVY,1174);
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
   txt(t<65.18?"What does the customer get?":"Lead with what the bottle helps someone do.",640,650,33,cream,HEAVY,1160);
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
   if(t<80.43)txt("What do the two sources suggest?",640,650,34,cream,HEAVY,1174);
   else txt("First audience to test?  School teams.",640,650,34,butter,HEAVY,900);
  }
 }else{
  label(640,391,1192,410,16,paper);
  rr(519,235,396,60,6,lav);rr(972,235,477,60,6,mint);
  txt("Coworker",519,235,34,ink,HEAVY);txt("You",972,235,34,ink,HEAVY);
  int focus=t<88?-1:t<91.4?0:t<94.5?1:t<98.3?2:3;
  for(int j=0;j<3;j++){
   double y=325+103*j;rule(78,y-51,1124);
   if(focus==j||focus==3)rr(972,y,477,80,7,0xffe5a1);
   pointNumber(j+1,102,y,24);
   const auto &name=startPoints::plan[j];
   auto split=name.find(' ');
   left(name.substr(0,split),144,y-17,29,ink,HEAVY,165);
   left(name.substr(split+1),144,y+17,29,ink,HEAVY,165);
   txt(vector<string>{"$10","Announcing our new bottle","Everyone"}[j],519,y,34,ink,BOLD,387);
   txt(vector<string>{"$11","Refill between classes.","Test school teams first."}[j],972,y,35,ink,HEAVY,450);
  }
  txt(t<88.3?"Same tool. What changed?":t<94.7?"Two similar drafts became two different plans.":t<98.3?"Was it a better prompt?":"You checked the math, rewrote the email and compared sources.",640,650,32,cream,HEAVY,1190);
 }
 end();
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
 // The move stays above the example, including while the citation opens.
 int move=T<140.35?1:T<149?2:T<163.26?3:4;
 pointLabel(move,startPoints::moves[move-1],640,136,1150,55,grape);
 if(T<163.26){
  push(0,24);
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
   left(second?"Include the full unit.":"One subject per notebook.",508,284,49,ink,HEAVY,712);
   if(!second){
    left("A history quiz should draw on",508,392,36,muted,BOLD,687);left("your history materials.",508,448,36,muted,BOLD);
    if(T>136)stampWord("Keep math separate",740,556,426,grape,136);
   }else{
    for(int j=0;j<3;j++){
     double f=pop(142.38+1.29*j);if(f>0)page(653+141*j,451+8*abs(1-j),1.13*f,accents[j],12*(j-1));
    }
    if(T>146.3)txt("All three sources are ready.",858,621,32,teal,HEAVY);
   }
  }else{
   if(T<153.6){
    left("Can you answer",494,317,62,ink,HEAVY,706);left("without looking?",494,404,62,grape,SERIF,706);
    if(T>150.64)left("Ask for the quiz first.",494,525,38,muted,BOLD);
   }else{
    // Show the complete prompt as a readable example, without chat controls.
    rr(855,420,752,467,16,white,ink,3);
    const string lines[]={"Generate a 10-question quiz","from these sources only.","Don’t show the answers yet.","Wait for mine, then grade me."};
    for(int j=0;j<4;j++){
     const double y=297+76*j+(j>=2?18:0);
     double w=min(tw(lines[j],42,BOLD),670.);
     if(j==1)accent(506,y,w+24,157.23,0xffdf83,56);
     if(j==3)accent(506,y,w+24,160.36,mint,56);
     left(lines[j],518,y,42,ink,BOLD,670);
    }
   }
  }
  end();
  return;
 }
 // Keep the question, the student's answer and the citation in one place.
 push(0,24);
 rr(329,422,571,471,16,white,ink,3);
 left("What sped up copying",78,279,41,ink,HEAVY,496);
 left("in Europe in the 1450s?",78,335,41,ink,HEAVY,497);
 rule(78,394,491);
 if(T>=164.74){
  push();alpha(e(164.74,.55));
  left("The printing press.",78,473,43,blue,HEAVY,497);
  end();
 }
 if(T>=166.7){
  tick(113,579,.85);left("Correct",153,580,34,teal,HEAVY);
  rr(492,580,103,55,8,butter,ink,3);txt("[1]",492,580,30,ink,MONO);
 }
 if(T<171.19){
  left("Where did that",673,322,57,ink,HEAVY,544);left("answer come from?",673,398,56,ink,HEAVY,544);
  if(T>=166.7)left("Open the citation.",673,515,39,grape,BOLD,535);
  double f=e(168.55,1.88);
  if(T>=168.55)cursor(957-453*f,577+13*f-53*sin(pi*f),.66);
  if(T>170.43)ring(491,580,65,40,170.43,grape,.48);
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
 end();
}
void later(int i){if(i==6)launch();else study();}
