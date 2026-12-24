void coast(){
 double p=e(73.2,1.8);
 if(p<1){
 bg(0x095572);for(int j=0;j<9;j++){
 double y=95+58*j+sin(T*.8+j)*10;
 for(int x=-60;x<1300;x+=57){double pos=x+18*sin(T+x);line(pos,y,pos+25,y+2,0x247e92,3);}
 }
 for(int side:{-1,1})for(int j=0;j<5;j++){
 double y=238+j*75+18*sin(T*1.6+j);
 for(int l=0;l<36;l++){double x=653+side*(113+l*17+26*cos(T+j)),a=y+12*sin(.012*x+j+T)+.00023*(x-662)*(x-662);
 oval(x,a,21,18,0x3db1b5);oval(x,a+9,19,7+7*jitter(j+l),0xfffce2);}}
 path(-20,578);Q(689,499,1300,592);L(1300,740);L(-20,740);paint(0xf7d094,cream,12);
 mid(T<43.52?"Where is the break in the waves?":"A calm gap can hide a current moving offshore.",636,37);
 if(T>=47.5)for(int k=0;k<3;k++){double y=504-fmod(37*(T-47)+70*k,228);arrow(642,y,0,-45,butter,8);}
 pill("VIEW FROM ABOVE",212,148,324,deep,white,24);
 }
 if(p>0){
 push();alpha(p);bg(fog);rr(640,376,1130,413,24,white);cap("AI REPLY    /    CHECK THE CLAIM",131,228);rule(127,274,1017);
 mid("A Stanford study found that music",330,43,navy,BOOK);
 mid("improved recall by 18%.",410,46,navy,BOOK);
 mid("Can you find the study behind this number?",520,33,jade);
 ribbon("This example uses a made-up study. A precise number can still be wrong.");end();}
}
void hoop(double x,double y,double a,double b,double start,C c){
 if(T<start)return;push(x,y,1,-6);path(a,0);
 for(int j=1;j<=90*ramp(start,.8);j++){double t=j*pi/44;L(a*cos(t),b*sin(t));}stroke(c,7);end();}
void study(){
 bool search=T>130;bg(fog);
 if(!search){
 rr(640,180,1136,132,18,navy);
 centerLines({"Will my hype playlist on Spotify help me study","for chemistry or will it distract me?"},640,155,1068,34,white);
 if(T>8.1){
 show(8.1);rr(640,422,1136,313,20,white);cap("AI REPLY",113,304);
 if(T>10.3)lt("A 2022 Stanford study of 1,200 high school students",111,359,37,navy,BOOK,1050);
 if(T>14.85)lt("found that familiar instrumental music improved recall by 18%.",111,421,37,navy,BOOK,1050);
 if(T>19)lt("Researchers recommend a volume below 60 decibels.",111,491,34,navy,BOLD,1050);
 if(T>28){underMark(258,384,178,28.4);underMark(594,384,109,33.42);underMark(1071,451,80,36.75);underMark(807,520,198,40.5);}
 end();}
 if(T>22.62)ribbon(T<25.23?"What makes this sound credible?":T<44?"Fictional example. The cited study does not exist.":"A study needs a paper you can open and check.",T<25.23?navy:warn);return;
 }
 doc("SOURCE CHECK   /   CHEMISTRY","FICTIONAL EXAMPLE");
 cap("THE REPLY",63,225);lines({"“A 2022 Stanford study of","1,200 high school students","found that familiar","instrumental music","improved recall by 18%.”"},64,303,493,34,navy,BOOK,1.43);
 if(T>141)hoop(435,496,55,34,141.81,warn);
 line(600,207,600,554,grey,2);cap("YOUR CHECK",654,225);
 lines({"What was measured?","Which students?","How big was the change?"},654,301,535,31);
 if(T>146.21){show(146.21);rr(930,468,571,66,12,white);inkIn("Stanford   2022   music   recall   18%",667,468,511,26,146.78,1.2);end();}
 if(T>150.1)lt("No matching paper located.",664,549,29,warn);
 ribbon(T<146.2?"Select a claim you can check.":T<154?"Find the original research. A citation by itself is not proof.":T<161?"Does the paper report 18% for this group and task?":"Without supporting evidence, the claim remains unverified.",navy,cream,32);}
void people(){
 doc("BUSINESS  /  SEARCH RESULTS","ILLUSTRATIVE LIST",fog);
 mid(T<105?"Who made the list of successful entrepreneurs?":"Who would you include outside technology?",224,40);
 Lines names={"Maya Chen","Eli Ford","Imani Reed","Arun Roy","Priya Bell","Jae Han","Elena Vega","Dev Shah","Zara Park","Omar Lee"};
 Lines sectors={"Cloud software","Mobile apps","Robotics","Cybersecurity","AI tools","Microchips","Web search","Databases","Digital payments","Online platforms"};
 for(int k=0;k<10;k++){double x=65+(k/5)*588,y=289+(k%5)*60;show(90.97+.29*k);
 rr(x+277,y,556,54,8,white);lt(names[k],x+18,y,28,navy,HEAVY,225);
 if(T>98.3)wash(x+245,y,295,98.34+.12*k,mark,41);
 lt(sectors[k],x+259,y,25,navy,BOLD,278);end();}
 ribbon(T<98?"What pattern do you see?":T<105?"All ten work in technology. What might be missing?":T<111?"Try looking at food, clothing, construction or transportation.":"The list shows a pattern. It cannot tell us what caused it.");}
void rules(){
 bg(0x173a34,2,teal);
 bool prompt=T>76&&T<114;bool late=T>=114;
 if(prompt){
 rr(640,183,1165,155,18,sheet);cap(T<93?"ORIGINAL QUESTION":"REVISED QUESTION",87,138);
 if(T<93)lt("How many fouls until I’m out of the game?",87,202,41,navy,BOOK,1096);
 else{lt("In tournament games, how many fouls are allowed?",87,188,34,navy,BOOK,1102);lt("Quote the rule and any exceptions.",87,231,33,navy,BOOK);underMark(130,209,309,94);}
 }else mid("Which rule applies to your game?",153,43,white,BOOK);
 double y=prompt?430:382;double ht=prompt?285:366;
 for(int j=0;j<2;j++){
 double x=356+568*j;rr(x+5,y+9,566,ht,11,ink);rr(x,y,566,ht,10,j?white:paper);
 lt("LEAGUE RULEBOOK   /   EXAMPLE",x-243,y-ht*.36,19,grey,MONO);
 lt(j?"Tournaments":"Regular season",x-243,y-ht*.16,37,navy,BOOK);
 rule(x-243,y,488,navy);double at=j?(prompt?99.95:late?139:40.9):33.74;
 if(!j&&prompt&&T>=93)at=200;
 wash(x-249,y+46,490,at,j?mint:mark,45);
 lt(j?"A player fouls out after six fouls.":"A player fouls out after five fouls.",x-238,y+46,30,navy,BOLD,476);
 txt(j?"184":"42",x,y+ht*.39,23,grey,MONO);}
 if(prompt)ribbon(T<83?"Which detail did the question leave out?":T<93?"Without “tournament,” the app may have found only the usual rule.":T<101?"Which passage supports the answer?":"Six fouls in tournaments. Check the wording on page 184.",butter,ink,31);
 else ribbon(late?"Open the original. Match the quote to the tournament rule.":T<40.9?"Read both sections before you decide.":T<50?"The five-foul answer missed the tournament exception.":"An uploaded rulebook can still be misunderstood.",butter,ink);}
void trust(){
 doc("COLLEGE DECISION","COMPARE THE REASONS");
 mid("Should I choose Michigan or Indiana?",238,46,navy,BOOK);
 for(int j=0;j<2;j++){int x=57+j*593;
 show(j?37.83:23.36);rr(x+285,444,571,286,13,j?pale:white);
 cap(j?"CHATBOT   /   MICHIGAN":"MOM   /   INDIANA",x+31,343,488,j?penblue:jade);
 if(j){wash(x+23,404,404,61.95);wash(x+23,456,479,63.16);}
 else if(T>52){wash(x+25,456,487,53,mark);}
 lines(j?Lines{"“World-class academics","and a vibrant campus community.","It could be an excellent fit.”"}:Lines{"“You seemed more comfortable.","You go quiet when you’re stuck.","Will you ask for help there?”"},x+34,404,506,32,navy,BOLD,1.6);end();}
 ribbon(T<45?"What is each recommendation based on?":T<52?"In this example, the chatbot hasn’t seen you struggle.":T<61?"Which details could describe almost any student?":"Mom connects a habit she’s seen to something you’ll need.",navy,white,32);}
void essay(){
 doc("ENGLISH  /  THE GREAT GATSBY","INTRODUCTION  •  STUDENT DRAFT",fog);
 if(T>=155){
 mid("Give the reader a standard.",253,49);
 rr(640,410,1110,202,18,white);
 centerLines({"Does my introduction make a claim a reader could debate?","Point to the exact sentence. If it’s missing, tell me why."},640,376,1020,34,navy,BOOK,1.7);
 ribbon("Without a clear standard, an AI may agree too readily.");return;}
 cap("DRAFT",62,216);lines({"People have thought about the American dream for years.","Some achieve it. Some don’t. In The Great Gatsby, Fitzgerald explores this idea."},62,269,1153,36,navy,BOOK,1.52);
 if(T>60)underMark(630,293,310,60.47,warn);
 rule(64,369,1148);
 if(T<70.51){
 for(int j=0;j<2;j++){double x=60+588*j;show(j?58.3:41.06);
 cap(j?"MARGIN COMMENT":"AI PRAISE",x,419);
 lines(j?Lines{"You named the topic. What does","Fitzgerald say about the dream?","Take a position a reader could test."}:Lines{"“Great start! You’ve identified","the central theme. This is a","strong foundation.”"},x,477,539,31,navy,BOLD,1.33);end();}
 ribbon(T<41?"What claim could a reader disagree with?":T<58?"Could this praise fit almost any Gatsby essay?":"The draft names a topic. Where is the argument?");
 }else{
 cap("ONE POSSIBLE REVISION",62,413);
 inkIn("In The Great Gatsby, Fitzgerald shows how inherited wealth",64,477,1150,37,70.57,1.23,navy,BOOK);
 inkIn("puts the American dream out of reach, even for Gatsby.",64,534,1150,37,71.8,1.2,navy,BOOK);
 ribbon("Now a reader can challenge the claim and look for evidence.");}}
void support(){
 if(T>=134){bg(0x15284a);
 mid("A mother’s account   /   2025",208,32,mint);
 if(T<161){mid("Sophie shared her distress in a chat.",342,45,white);mid("Her family didn’t know how much she was hurting.",458,39,cream);}
 else{mid("Her family found the conversations",334,44,white);mid("after Sophie died by suicide.",401,44,white);mid("Her mother described a “black box.”",545,33,cream);}return;}
 if(T>62){bg(0x15284a);mid("Three different situations",237,46,white);
 labelrow({"Venting","Preparation","Danger"},70,367,1140,91,39,2,sheet,mark);
 mid("If someone may be unsafe, get help from a person now.",537,37,mint);return;}
 doc("LUNCH TOMORROW","WHAT HAPPENS NEXT?");
 centerLines({"“I’ve been eating lunch alone for about two weeks.","I don’t like it, and I’m not sure what to do.”"},640,247,1139,36,navy,BOOK);
 for(int j=0;j<2;j++){double x=60+590*j;rr(x+279,463,557,225,18,white);
 cap(j?"CHATBOT":"OLDER SISTER",x+27,397);
 if(T>(j?34:22.76))lines(j?Lines{"“I’m sorry. Eating alone","can feel isolating.”"}:Lines{"“Come sit with me and Jess","tomorrow.”"},x+27,461,482,32);}
 ribbon(T<22?"Who can make space for you tomorrow?":"Your sister can save you a seat.",navy,white);}
void fake(){
 if(T>=167){
 bg(0x15284a);mid("Fake nude or sexually explicit images of anyone under 18",173,37,mint);
 centerLines({"Do not screenshot, download","or forward the image."},640,303,1150,47,white,HEAVY);
 mid("Ask a trusted adult to help you report it on the platform.",504,36,white);
 mid("NCMEC   /   Take It Down   •   CyberTipline",623,35,cream);return;}
 bool check=T>100;
 bg(fog);phoneFrame(304,393,394,545);
 cap("SCHOOL   /   SHARED CLIP",144,184,320,grey);rr(305,326,344,205,13,deep);
 for(int k=0;k<35;k++)rect(145+9*k,326-11-45*jitter(k),5,22+90*jitter(k),T>17+k*.1?mint:muted);
 centerLines({"“School is closed","next week.”"},305,492,329,32,navy,HEAVY);
 pill("Unverified",303,602,234,mark,navy);
 lt(check?"Follow the trail":"Would you believe it?",574,171,46,navy,HEAVY,650);
 Lines a=check?Lines{"1    Source","2    Context","3    Independent check"}:Lines{"A familiar voice","A second account","The school website"};
 Lines b=check?Lines{"Find the school’s full announcement.","Which week does the original cover?","Ask the office using a number you know."}:Lines{"The voice and hallway seem right.","A repost is still the same source.","No current closure notice appears."};
 for(int j=0;j<3;j++){double y=269+127*j;show((check?vector<double>{110,115,124}:vector<double>{19,30,37})[j]);lt(a[j],574,y,31,jade,HEAVY);lt(b[j],574,y+49,31,navy,BOLD,651);end();}
 if(check&&T>124)lt(T<136?"Two accounts reposting one clip give you one source.":"Wait for the school to confirm next week’s dates.",568,638,30,warn,HEAVY,655);
}
void revision(int i){switch(i){case 27:coast();if(T>=43.58){double p=e(73.2,1.8);hoop(649+211*p,373+37*p,mix(109,75,p),mix(148,50,p),43.57,p?warn:butter);}break;case 28:study();break;case 29:people();break;case 30:rules();break;case 31:trust();break;case 32:essay();break;case 33:support();break;case 34:fake();break;}}
