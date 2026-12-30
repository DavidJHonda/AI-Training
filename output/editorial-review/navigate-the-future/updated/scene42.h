if(T<27.06)return classic(T);
 if(T<40.34){bg(0x075049,2);mid("Your first job",181,57,white);
 thoughtLines({"Start with the tasks AI handles well.","What sets you apart is what you know."},640,407,53,1140,cream,BOOK);return;}
 if(T<44.24)return classic(T);
 if(T<53.81){bg(deep,2,muted);mid("Your manager asks",175,45,mint);rr(640,402,1128,343,20,paper);
 thoughtLines({"“We’re getting bad customer feedback","on our new product. Read the last 500 reviews","and tell us what’s happening and","how we should fix it.”"},640,402,44,1057,navy,BOOK);return;}
 if(T<56.33){bg(0x36296f,2);numberedHeading(1,"Routine work",272);numberedHeading(2,"Judgment and decisions",471);return;}
 if(T<133.35){
 bool second=T>=91.4;bg(second?0x075049:0x36296f,2);
 numberedHeading(second?2:1,second?"Judgment and decisions":"Routine work",150);
 if(!second&&T<60.31){mid("What are customers saying?",395,57,cream,BOOK);return;}
 if(!second&&T<76.43){
 bool ai=T>=69.33;
 mid(ai?"AI groups the reviews. You check its work.":"You group the complaints.",263,43,cream,BOOK);
 Lines cols={"Delivery","Charging","Packaging","Arrived late","Won’t charge","Box crushed","Took weeks","Cable broke","Dented box"};
 for(int k=0;k<9;k++){double u=(ai?69.33:60.3)+(k<3?0:(k-2)*(ai?.28:.94));if(T<u)continue;show(u);int x=252+388*(k%3),y=360+102*(k/3);rr(x,y,358,82,14,k>=3?cream:accents[k]);txt(cols[k],x,y,37,ink,HEAVY,328);end();}return;}
 if(second&&T<99){thoughtLines({"What should we do","about the problem?"},640,392,55,1102,cream,BOOK);return;}
 for(int j=0;j<2;j++){
 if(second&&j&&T<105.5)continue;
 double x=second&&T<105.5?640:346+j*586;
 rr(x,376,550,259,16,j?mint:cream);
 txt(second?(j?"With AI":"Before AI"):(j?"AI summary":"Customer"),x,301,38,ink,HEAVY);
 thoughtLines(!second?(j?Lines{"“The battery failed.”"}:Lines{"“The cable broke.”"}):j?Lines{"AI suggests options.","You evaluate them."}:Lines{"Find the causes.","Compare possible fixes."},x,412,38,510,ink,BOOK);}
 mid(!second?"Does the summary match the review?":T<119?"You make the recommendation.":T<126?"Same assignment. Same responsibility.":"Less sorting leaves more time for judgment.",596,41,cream);return;}
 if(T<166.06){
 bg(paper);mid("Two ways AI changes work",154,52,navy,HEAVY);
 bool duo=T>=150.31;for(int j=0;j<=int(duo);j++){int x=duo?340+600*j:640;
 rr(x,384,556,323,18,j?jade2:pale);
 txt(j?"Augment":"Automate",x,290,52,navy,HEAVY);
 txt(j?"AI helps you do more.":"AI takes over a step.",x,379,38,navy,BOOK);
 if(T>(j?157:143))thoughtLines(j?Lines{"You explore more causes","and compare possible fixes."}:Lines{"AI groups the reviews","and drafts a summary."},x,469,34,498,jade); }
 return;}
 if(T<176.8){bg(0x075049,2);mid("Automate or augment?",264, 50,cream,BOOK);if(T>172.14){show(172.14);mid("The work still has your name on it.",444,54,butter,HEAVY);end();}return;}
 if(T<212.35){
 bg(paper);mid(T<191?"How do you learn what matters?":T<197?"What if AI reads all 500 reviews?":"Productivity can come before expertise.",147,48,navy,BOOK);
 double p=e(189,6);for(int k=0;k<40;k++){int c=k%8,r=k/8;
 double v=e(189+k*.13,3.25);if(v>=1)continue;
 push(mix(128+146*c,640,v),mix(241+78*r,382,v),1-v*.62,4*sin(k+T*.49));alpha(1-v);
 rr(0,0,133,70,6,white,muted,2);for(int m=0;m<3;m++)line(-49,-17+17*m,19+29*jitter(m+k),-17+17*m,m==0?jade:muted,5);end();}
 if(T>190){show(190);rr(640,395,424+443*p,154,18,navy);
 txt("AI summary",640,356,30,mint,HEAVY);txt("Delivery is a common complaint.",640,428,41,white,BOOK,378+411*p);end();}
 if(T>200)mid("Can you judge a fix without reading the reviews?",593,39,jade);return;}
 if(T<236.59){
 bg(0xf8f0de);thoughtLines({"“It arrived two days late. I needed it for a trip.","By then I was already on the plane.”"},640,239,47,1141,navy,BOOK);
 line(99,367,1181,367,0xc4bda9,3);
 if(T<229){mid("What mattered to this customer?",484,46,jade);mid("Write down what you notice.",573,37,grey,BOOK);}
 else{lt("AI summary",100,430,34,warn,HEAVY);lt("Repeated delays",100,504,43,navy,BOOK);if(T>232){show(232);lt("What got lost?",629,430,34,jade,HEAVY);lt("A deadline tied to a trip.",629,504,43,navy,BOOK,596);mid("Would a refund have saved the trip?",625,38,jade);end();}}return;}
 if(T<245.55)return classic(T-2.17);
 closeLesson({"AI is changing the work you will do."},{"Now it’s on you to LEARN."},248.83);
