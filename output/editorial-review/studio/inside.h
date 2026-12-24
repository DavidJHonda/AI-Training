void rail(int j,double pct=1){
 Lines a={"Your question","Tokens","Embeddings","Layers","Prediction","Your answer"};
 rect(0,80,1280,94,deep);
 for(int i=0;i<6;i++){int x=132+i*203;if(i<5)arrow(x+84,127,37,0,muted,3);
 if(j==i)rr(x,128,156,54,11,aqua);txt(a[i],x,128,22,j==i?navy:muted,HEAVY,143);}
 rect(0,171,1280*sat(pct),4,aqua);}
void machine(){
 bg(deep2,2,muted);double t=T<25?T-10:T-40;
 int j=clamp((int)(t/1.67),0,5);rail(j,(t+1)/11);
 if(T<10){
  rr(640,394,1086,359,28,sheet);cap("STUDY CHAT",140,260);
  inkIn("What should I name my new dog?",140,323,960,44,.2,1.9);
  rule(140,378,970);inkIn("You could name him Spot.",140,452,930,42,2.6,1.8,jade);
  if(T>5.1){show(5.1);mid("How can the same system also make obvious mistakes?",641,36,cream);end();}return;
 }
 mid("What should I name my new dog?",255,47,white);
 Lines words={"What","should","I","name","my","new","dog","?"};
 for(int k=0;k<8;k++){double x=136+k*144;
 enter(x,351,t>0?T-t+k*.12:34+k*.07);rr(0,0,131,63,9,k==7?butter:pale);txt(words[k],0,0,31,navy,HEAVY,113);end();
 if(t>2.7){for(int h=0;h<6;h++)rr(x-50+h*20,441,13,(14+42*jitter(19*k+h))*(1+.22*sin(T*3+h)),4,h%3==0?lav:aqua);}
 }
 if(t>4.9){for(int k=0;k<8;k++)sweep(136+k*144,478,640,523,T-t+5+k*.08,sky,3);}
 if(t>6.6){show(T-t+6.6);rr(640,590,930,82,17,white);inkIn("You could name him Spot.",336,590,650,44,T-t+6.8,1.87);end();
 path(1110,591);Q(1219,591,1219,467);stroke(butter,5);arrow(1219,468,0,-74,butter,5);mid("Each choice joins the context for the next prediction.",675,29,mint,BOLD);}
 else mid(T<22?"What happens between your question and the reply?":"Look inside a language model.",600,41,cream);
}
void dist(bool sample){
 double t=sample?36.84:121.1;bg(deep2,2,muted);rail(4);
 cap("ILLUSTRATIVE PROBABILITIES",68,215,600,aqua);
 if(!sample)txt("What should I name my new dog?",1210,215,29,white,BOLD,594,1);
 double pick=sample?999:143.6;bool next=T>=pick;
 mid(sample?"You could name him ___":T<128?"What should I name my new dog?":next?"You could name him Spot ___":"You could name him ___",278,48,white);
 if(T< (sample?40:134.62)){mid("What could come next?",455,48,butter);return;}
 Lines a=next?Lines{"Period","Exclamation","or","Other tokens"}:Lines{"Spot","Max","Buddy","Other tokens"};
 vector<int> val=next?vector<int>{62,14,6,18}:vector<int>{22,17,14,47};
 for(int k=0;k<4;k++){
 double y=364+65*k;lt(a[k],64,y,29,white,BOLD,189);double p=ramp(next?143.85+k*.17:(sample?41:134.68)+k*.62,.64);
 rect(272,y-17,347,34,deep);rect(272,y-17,347*val[k]*p/65,34,accents[k]);
 if(p>.45)txt(to_string(val[k])+"%",690,y,30,white,MONO);}
 rr(976,459,430,259,20,deep);
 if(sample&&T>=73.1){
 for(int k=0;k<5;k++){double time=vector<double>{75.2,77.85,79.7,81.74,83.67}[k];double y=365+47*k;
  txt(to_string(k+1),815,y,26,muted,MONO);
  rr(1011,y,290,39,7,T<time?deep2:accents[vector<int>{1,0,2,3,1}[k]]);
  if(T>=time)txt(Lines{"Max","Spot","Buddy","Rex","Max"}[k],1011,y,26,navy,HEAVY);
 }
 }else centerLines(sample?Lines{"Five separate draws.","Same prompt.","Same probabilities."}:next?Lines{"New context.","New probabilities."}:Lines{"One selection","changes the next","prediction."},976,408,395,32,white);
 mid(sample?(T<73.14?"Will the most likely name win every draw?":T<84.8?"Each run starts with the same unfinished sentence.":"Spot led the odds and came up once in these five draws."):(next?"Spot is now part of the sentence. Predict again.":"The words so far shape the odds."),654,33,mint);
}
void train(){
 bool locked=T>=179;stage(locked?"ORDINARY CHAT   /   APPLY":"TRAINING   /   ADJUST","MODEL WEIGHTS   •   ILLUSTRATION");
 mid(locked?"The trained weights stay fixed.":"Peanut butter and ___",223,50,white);
 Lines vals={"0.14","−0.37","0.81","0.26","−0.08","0.47"};
 for(int k=0;k<6;k++)for(int a=0;a<5;a++)line(163+191*k,326,249+a*195,465,deep2,5+2*sin(a+k+T*(locked?0:1)));
 for(int k=0;k<6;k++){
  double x=163+191*k;
  
  dot(x,318,14,sky);double p=locked?1:e(87.5+k*.25,.85);
  rr(x,395,170,66,14,p>.8?mint:p>0?butter:lav);
  txt(p>.5?vals[k]:Lines{"0.12","−0.32","0.76","0.25","−0.12","0.49"}[k],x,395,36,navy,MONO);
 }
 for(int a=0;a<5;a++)dot(249+a*195,463,12,aqua);
 if(!locked){mid(T<75?"Predict the next word.":T<79?"Guess     cloud":T<87?"Guess     cloud             Example     jelly":"The update makes “jelly” more likely here.",539,39,white);mid("These numbers show a few of the model’s many weights.",648,29,muted,BOLD);}
 else{rr(640,560,1112,94,18,sheet);inkIn("My dog’s name is Spot.",137,559,461,35,182.14,.85);inkIn("He loves the beach.",646,559,470,35,188.03,.92,jade);
 mid("Your messages change the context the model uses.",661,34,mint);}
}
void tokenizer(){
 bg(deep2,2,muted);rail(1);
 if(T<157.9){
 mid("The same word, two starting points",243,44,white);
 txt("When you read",326,332,28,aqua,MONO);txt("In this tokenizer",946,332,28,aqua,MONO);
 line(640,318,640,555,muted,2);txt("cat",326,420,61,white,SERIF);txt("cat",810,420,61,white,SERIF);
 if(T>144)txt("Fur, whiskers, an animal",326,524,33,cream,BOLD,560);
 if(T>148.5){sweep(886,420,978,420,148.55,butter);show(149.1);pill("4719",1094,420,175,butter,ink,42);txt("A vocabulary entry",945,524,33,cream);end();}
 mid("Another tokenizer may split or number the word differently.",644,31,mint);return;}
 bool back=T>181.68;
 mid(back?"Decode the reply":"Encode the question",235,40,mint);
 if(!back||T>189.15)mid(back?"You could name him Spot.":"What should I name my new dog?",309,43,white);
 Lines pieces=back?Lines{"You","·could","·name","·him","·Spot","."}:Lines{"What","·should","·I","·name","·my","·new","·dog","?"};
 double w=1136./pieces.size();
 for(int k=0;k<pieces.size();k++){double x=72+w*(k+.5);double id=back?182.05:171.32,word=back?185.7:164.84;
  if(T>word+.18*k){enter(x,409,word+.18*k);rr(0,0,w-10,72,13,white);txt(pieces[k],0,0,31,navy,HEAVY,w-24);end();}
  if(T>id+.18*k){enter(x,535,id+.18*k);rr(0,0,w-10,72,13,mint);txt(to_string((back?413:107)+319*k),0,0,32,navy,MONO);end();}
  if(T>max(word,id)+.18*k)arrow(x,back?488:454,0,back?-34:34,butter,3);
 }
 mid("Example token IDs. A dot before a word marks a space.",642,30,cream,BOLD);
}
void taste(){
 bool learn=T>113;
 stage(learn?"FROM RATINGS TO EMBEDDINGS":"TASTE LAB  /  RATE FROM 0 TO 10",learn?"SIMPLIFIED EXAMPLE":"STUDENT RATINGS");
 if(learn){
 mid("An embedding is a learned row of numbers for a token.",220,39,white);
 for(int j=0;j<2;j++){int y=320+j*170;
  cap(j?"TOKEN":"DRINK",69,y,126,aqua);lt(j?"cat":"Coke",68,y+55,41,white,HEAVY,137);
  labelrow(j?Lines{"0.12","−0.3","0.87","…","−0.16","0.02","…"}:Lines{"9","1","10","2","3","8","1"},240,y+47,966,60,31,-1,j?lav:mint);
  if(!j)for(int k=0;k<7;k++)txt(Lines{"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"}[k],309+138*k,y-13,24,cream);
  else lt("Values learned during training    /    often thousands of dimensions",248,y-13,28,cream,BOLD,940);
 }
 mid(T<149?"You named the drink traits. The model learned patterns in text.":"Learned dimensions rarely have simple names like “sweet.”",646,32,mint);return;}
 bool hidden=T>87.5&&T<95.7,extra=T>=95.63;
 mid(extra?"Citrus separates the two colas.":"What could help tell these two drinks apart?",228,42,white);
 for(int k=0;k<7;k++){
 if(!extra&&k==6)continue;int x=322+134*k;txt(Lines{"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"}[k],x,323,26,k==6?butter:white);
 for(int j=0;j<2;j++){
 if(k==6&&T<(j?104:102.36))continue;
 rr(x,400+j*95,120,72,11,k==6?butter:mint);txt(k==6?(j?"10":"1"):Lines{"9","1","10","2","3","8"}[k],x,400+j*95,39,navy,MONO);}}
 for(int j=0;j<2;j++)lt(hidden?(j?"B":"A"):j?"Pepsi":"Coke",67,400+j*95,38,white);
 mid(extra?"Same first six ratings. Different seventh rating.":"The first six numbers match exactly.",630,35,cream);}

void passage(double y=250){
 mid("The tired cat sat on the mat during the May rainstorm.",y,39,white,BOOK);
 mid("It soon fell asleep.",y+65,39,white,BOOK);}
void phraseLink(Lines chunks,int key,int other,double y,double start,string result,double ans){
 double width=0;for(string s:chunks)width+=tw(s,39,BOLD)+13;
 double a=67,b=700,x=65,z=min(39.,39*879/width);
 for(int j=0;j<chunks.size();j++){string s=chunks[j];double w=tw(s,z,BOLD);
  if(j==key)a=x+w*.5;if(j==other)b=x+w*.5;
  if((j==key||j==other)&&T>start)rr(x+w*.5,y,w+15,59,7,j==key?butter:mint);
  lt(s,x,y,z,navy,BOLD);x+=w+13*z/39;
 }
 if(T>start){push();clip(min(a,b)-12,y+28,(abs(a-b)+30)*ramp(start,.66),70);
 path(a,y+32);Q((a+b)*.5,y+121,b,y+32);stroke(jade,5);end();dot(a,y+32,6,jade);if(T>start+.64)dot(b,y+32,6,jade);}
 if(T>ans){enter(1092,y,ans);pill(result,0,0,240,navy,white,29);end();}}
void attention(){
 if(T<161.1){
 bg(deep2,2,muted);rail(3);passage(242);
 show(141.6);rr(326,473,553,218,22,sheet);cap("01   ATTENTION",89,401);
 lines({"Bring in clues from other words.","Here, “it” draws on “cat.”"},89,480,486,32);end();
 if(T>151.3){show(151.3);arrow(610,470,60,0,butter);rr(956,473,542,218,22,mint);
 cap("02   TRANSFORMATION",718,401);lines({"Use learned patterns to update","the numbers for this token."},718,480,481,31);end();}
 mid("Each layer repeats both steps.",652,33,mint);return;}
 bool cat=T>=182.82;doc("READ IN CONTEXT",cat?"02   /   PRONOUN":"01   /   MULTIPLE MEANINGS");
 mid(cat?"What does “it” refer to?":"Two meanings of “light”",232,43,navy,BOOK);
 if(cat){
 phraseLink({"The","cat","was thirsty, so","it","drank the milk."},1,3,335,187.15,"cat",188.38);
 phraseLink({"The","milk","was fresh, so the cat drank","it."},1,3,503,192.03,"milk",193.02);
 ribbon(T<198?"Trace each pronoun back to its noun.":"The surrounding words help resolve each reference.");
 }else{
 phraseLink({"Please","turn on","the","light."},1,3,335,166.14,"brightness",167.26);
 phraseLink({"The","empty","suitcase felt","light."},1,3,503,170,"not heavy",171.28);
 ribbon("Which words change the meaning?");
 }}
void layers(){
 bg(deep2,2,muted);rail(3,(T-77)/52);passage(235);
 int j=T<96.84?0:T<102.55?1:T<109.1?2:T<119.56?3:4;
 double p=e(97,2.4)*.42+e(103,2)*.32+e(111,8)*.26;
 if(p>0){push();alpha(p);path(334,257);Q(320,346,480,298);stroke(butter,5);end();}
 cap("IT   /   EXAMPLE VALUES",71,387,490,aqua);txt(Lines{"Starting vector","Layer 1","Layer 2","More layers","Result"}[j],1200,387,28,white,MONO,510,1);
 double a=.12+.06*e(96.82)+.07*e(102.56)+.16*e(110,9.6),b=-.34+.12*e(96.82)+.13*e(102.56)+.15*e(110,9.6);
 char s[40],t[40];snprintf(s,40,"%.2f",a);snprintf(t,40,"%.2f",b);
 labelrow({"…",s,t,"…"},65,476,1150,95,44,-1,mint);
 mid("These two sample numbers are part of a much longer row.",571,30,white,BOLD);
 mid(T<98?"Which word does “It” refer to?":"Each layer builds on the connection between “It” and “cat.”",648,34,butter);}
void spaceView(){
 if(T>160){
 bg(deep2,2,muted);rail(3);passage(226);
 double p=e(177.35,5.8);
 for(int i=0;i<87;i++)dot(80+jitter(i)*1105,359+jitter(i+729)*183,3,muted);
 double x=360+470*p,y=515-99*p;
 dash(360,515,830,416,19,mint,3);pill("cat",960,390,124,butter,ink,37);pill("It",x,y,98,white,ink,35);
 mid("Simplified map. Context changes the position of “It.”",608,31,white);
 mid("It stays a separate token, even when it moves closer to “cat.”",665,29,mint,BOLD);return;}
 doc("TASTE LAB   /   DISTANCE","SIMPLIFIED MAP   •   SEVEN RATINGS",fog);
 int change=T>=122.3;
 mid(change?"Which drink is closest to B?":T<103?"From ratings to a map":"Which drink is closest to A?",229,43);
 rr(350,433,575,304,17,deep);
 for(int k=0;k<6;k++)line(90+100*k,292,90+100*k,568,deep2,2);
 for(int k=0;k<4;k++)line(81,316+70*k,614,316+70*k,deep2,2);
 Lines names={"Coke","Pepsi","Hot coffee","A","B"};
 vector<double> times={82.93,85.35,91.51,103.38,122.33};
 for(int j=0;j<5;j++){if(T<times[j])continue;
 double x=vector<int>{141,300,510,273,475}[j],y=vector<int>{373,369,518,415,472}[j];
 enter(x,y,times[j]);dot(0,0,13,j>=3?butter:aqua);txt(names[j],0,(j==2||j==3)?35:-31,24,white,HEAVY);end();}
 if(T>117.43)sweep(273,415,300,369,117.43,butter,4);
 if(T>129.92)sweep(475,472,510,518,129.92,butter,4);
 cap("RATINGS   /   0 TO 10",675,310,511);
 for(int j=0;j<(change?2:3);j++){
 if(T<(change?(j?127:122.34):times[j==2?3:j]))continue;
 double y=375+j*79;
 lt(change?(j?"Coffee":"B"):Lines{"Coke","Pepsi","A"}[j],675,y,30,navy,HEAVY,115);
 Lines nums=change?(j?Lines{"1","9","0","9","8","10","0"}:Lines{"2","8","0","8","7","9","0"}):Lines{"9","1","10","2","3","8",j==2&&T<112.72?"?":Lines{"1","10","9"}[j]};
 labelrow(nums,793,y,441,53,27,change?-1:6,white,butter);}
 if(!change&&T>108)txt("Citrus",1201,312,23,jade);
 ribbon(change?(T<130?"Compare all seven ratings.":"B and hot coffee differ by at most one point per rating."):T<103?"Similar ratings put drinks closer together.":T<112.65?"The first six scores match. Which number would help?":T<117.4?"Which citrus score is closer to 9?":"Pepsi is closer. Its citrus score differs by 1, Coke’s by 8.");}
void answer(){
 bg(deep2,2,muted);bool loop=T>110;int j=T<19.9?0:T<24.91?1:T<30?2:T<86?3:T<136.34?4:5;
 rail(j);cap("SIMPLIFIED   /   ONE TOKEN PER WORD",60,209,721,aqua);
 if(!loop){
 if(T>12.26)inkIn("What should I name my new dog?",64,272,1144,46,12.3,1.52,white,HEAVY);
 if(T<19.94){mid("How does the answer begin?",464,45,butter);return;}
 Lines w={"What","should","I","name","my","new","dog","?"};
 if(T>61.7){
 for(int k=0;k<2;k++){int y=369+132*k;lt(k?"What should I eat for dinner?":"What should I name my new dog?",62,y,29,white,BOLD,535);
 pill("?",646,y,67,butter,ink,33);for(int a=0;a<18;a++)rr(731+a*28,y,19,16+jitter(8+a+k*3)*70,4,k?lav:aqua);}
 mid(T<86?"Same final token. Different information from each question.":"The updated vector helps predict the first answer token.",659,32,butter);return;}
 for(int k=0;k<8;k++){int x=136+k*144;
 if(T>19.95+k*.15){
 if(T>22.25)txt(to_string(k+1),x,355,26,mint,MONO);
 rr(x,413,133,58,9,k==7?butter:sheet);txt(w[k],x,413,32,navy,HEAVY,124);}
 if(T>24.9+k*.2){
 for(int a=0;a<7;a++)rr(x-53+a*18,518,12,12+51*mix(jitter(a+7*k),jitter(a+123*k),e(30,5)),3,aqua);
 if(k<7&&T>=51)sweep(x,548,1144,581,51+.42*k,sky,3);
 }}
 mid(T<25?"Each piece has a position.":T<30?"An embedding gives each token a starting vector.":T<47?"Layers update each vector using the context so far.":"The question mark now carries clues about naming a dog.",653,30,white);return;}
 lt("What should I name my new dog?",60,271,43,white,HEAVY);
 rr(640,372,1160,104,18,sheet);double x=100;
 Lines w={"You","could","name","him","Spot","."};vector<double> at={136.4,160.7,164.7,167.8,190.54,200.82};
 for(int k=0;k<6;k++){if(T<at[k])break;double width=tw(w[k],44,HEAVY);
 bool last=k==5||T<at[k+1];enter(x+width/2,371,at[k]);if(last)halo(0,0,width+26,68,butter);txt(w[k],0,0,44,navy,HEAVY);end();x+=width+(k==4?19:33);}
 if(T<136.38)lt("No answer tokens yet",98,372,33,grey);
 if(T>=125.9&&T<136.4||T>=181.45&&T<190.52){
 labelrow(T<140?Lines{"You   18%","A   14%","Great   9%","Other   59%"}:Lines{"Spot   22%","Max   17%","Buddy   14%","Other   47%"},60,516,1160,82,32,0,mint,butter);
 mid("Possible next tokens   /   illustrative probabilities",635,28,cream,MONO);}
 else{
 labelrow({"Read context","Predict","Select","Add to context"},60,516,1160,73,30,T>202?-1:int(fmod(T,4.0)),pale,mint);
 path(1074,560);L(1074,590);L(197,590);stroke(aqua,4);arrow(197,590,0,-31,aqua,4);
 mid(T>202?"An end token signals that the reply is complete.":T>178?"The next prediction uses the question and all the answer so far.":"Each new token becomes part of the context.",653,30,white);}
}
void revision(int i){switch(i){case 17:machine();break;case 18:dist(false);break;case 19:train();break;case 20:tokenizer();break;case 21:taste();break;case 22:attention();break;case 23:layers();break;case 24:spaceView();break;case 25:answer();break;case 26:dist(true);break;}}
