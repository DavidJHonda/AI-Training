// Coordinates refer to the published animation's 1280 x 720 canvas.
using Lines=vector<string>;
void heading(int n,string name){
 double z=61,x=693;
 double left=x-tw(name,z,HEAVY)*.5-69;
 dot(left,154,43,accents[n-1],ink,6);
 txt(to_string(n),left,154,48,ink,HEAVY);
 title(name,x,154,z,cream,HEAVY);
}
void conversation(bool student,double y,double at,Lines lines,double z=39,double w=1010,double x=0){
 if(T<at)return;
 if(!x)x=student?675:605;
 double h=43+lines.size()*(z+9);
 enter(x,y,at);
 label(0,0,w,h,25,student?ice:cream,5,7);
 double a=student?w*.5-73:73-w*.5;
 rr(a,-h*.5,111,45,15,student?butter:mint,ink,4);
 txt(student?"YOU":"AI",a,-h*.5,26,ink,HEAVY);
 for(int i=0;i<lines.size();i++)txt(lines[i],35-w*.5,(z+9)*(i-(lines.size()-1)*.5)+4,z,ink,BOLD,w-70,0);
 end();
}
void cycleArt(double x,double y,double s,double phase){
 push(x,y,s);
 for(int j:{-1,1}){
  push(j*79,0,1,phase);
  dot(0,0,50,cream,ink,9);
  for(int k=0;k<6;k++){push(0,0,1,30*k);line(-45,0,45,0,smoke,2);end();}
  dot(0,0,6,ink);end();
 }
 path(-79,0);L(-31,-71);L(0,0);L(-79,0);L(-31,-71);L(51,-71);L(0,0);stroke(teal,8);
 line(79,0,45,-96,ink,7);line(45,-96,70,-98,ink,7);
 line(-32,-71,-42,-90,ink,7);line(-60,-90,-26,-90,ink,9);
 dot(0,0,13,cream,ink,6);line(0,0,10,16,ink,5);end();
}
void bus(double x,double y,double p){
 push(x,y,1.04);label(-16,-10,362,151,19,butter,6,6);
 rr(154,20,92,90,14,butter,ink,6);
 for(int j=0;j<5;j++)rr(-155+65*j,-35,49,57,5,ice,ink,5);
 line(-191,19,101,19,ink,8);rr(191,21,14,20,4,cream,ink,3);
 txt("SCHOOL",4,44,23,ink,HEAVY);rr(185,65,68,15,5,smoke,ink,4);
 for(int j:{-1,1}){push(j*121,65,1,p*600);dot(0,0,36,ink);dot(0,0,20,cream);line(-11,0,11,0,ink,5);end();}end();
}
void history(){
 desk(ocean);
 if(T<10.32){split("That’s only","the start.","",8.7);enter(908,395,8.78,3);bound(0,0,1.25,butter,"History");end();return;}
 head("How did students get to school in 1965?",154,54);
 double p=e(10.35,2.45),shift=e(16.15,1.22);
 double center=640-263*shift;
 push(center,361);
 line(-233,90,230,90,cream,6);
 bus(-1040*(1-p),-17,p);
 end();
 if(T>=13.3){
  enter(center,533,13.3,-2);
  if(T<20.24){
   label(0,0,580,99,12,white);
   txt("Everyone took the bus.",0,0,43,ink,HEAVY,525);
   if(T>19.05){
    double u=e(19.05,.75);line(-247,-3,-247+494*u,3,coral,9);pencil(-247+494*u,3,.91,32);
   }
  }else{
   label(0,0,602,125,13,mint);
   txt("Some took the bus.",0,-25,42,ink,HEAVY);
   txt("Others rode bikes.",0,26,42,ink,HEAVY);
  }end();
 }
 if(T>=16.68){
  double u=e(16.68,.82);
  push(941+608*(1-u),399,1,6-21*(1-u));label(0,0,427,345,5,cream,5,10);
  txt("1965 YEARBOOK",0,-120,32,ink,MONO);line(-173,-88,173,-88,ink,4);
  cycleArt(0,35,1.09,365*u);txt("“We biked to class.”",0,125,34,ink,BOOK,392);
  if(T>18.3)line(-154,150,-154+308*e(18.3,.5),150,coral,5);end();
 }
}
void thought(){
 desk(pine);heading(1,"Thought partner");
 if(T<58.56){
  push(0,37);split("A summer","business","You decide.",54.37);
  paper(923,366,"What fits me?",{"My skills","What people need","What I’d enjoy"},{48.12,50.17,52.38},518);end();
 }else if(T<70.25){
  conversation(true,303,58.55,{"I’d like to earn money this summer by starting","a small business. Can we talk through what","might fit me?"},39,1085);
  Lines l={"What are you already good at?"};
  if(T>=66.93)l={"What are you already good at? And what problems","do people around you regularly need help solving?"};
  conversation(false,513,64.48,l,39,1104);
 }else if(T<76.72){
  conversation(true,305,70.27,{"I’m good with dogs and teaching","younger kids math."},43,979);
  conversation(false,491,74.36,{"That gives us three realistic directions."},42,992);
 }else if(T<84.49){
  Lines l={"Pet care, math tutoring, and a","neighborhood errand service."};
  if(T>=81.29)l.push_back("Which sounds most interesting to you?");
  if(T>=82.92)l.push_back("And which would be easiest to start?");
  conversation(false,408,76.75,l,44,1044,640);
 }else{
  enter(640,392,84.5,-3);title("A good conversation",0,-64,74);
  title("asks about you",0,21,78,butter,SERIF);title("before it answers.",0,111,68);end();
 }
}
void learning(){
 desk(ocean);heading(2,"Learn with AI");
 if(T<101.45){
  push(0,48);split("Does it","make sense?","",88.52);
  paper(923,364,"Get unstuck",{"Ask for an example","Follow up","Explain it back"},{90.7,94.2,98.9},533);end();
 }else if(T<114.36){
  lawn(101.45);heading(2,"Learn with AI");
  if(T<104.8)txt("I might start a business this summer mowing lawns.",640,251,42,white,BOLD,1135);
  else{
   txt("What is profit and how do I calculate it?",640,224,45,white,HEAVY,1166);
   if(T>=107.11){
    txt("Explain it using simple numbers that apply",640,279,38,white,BOLD);
    txt("to a lawn mowing business.",640,327,38,white,BOLD);
   }
  }
 }else if(T<118.38){
  desk(teal);heading(2,"Learn with AI");
  enter(370,405,114.37,-2);
  title("Profit is what’s left",0,-79,53,cream,HEAVY,652);
  title("after you subtract",0,-5,54,cream,HEAVY,652);
  title("every cost from sales.",0,75,53,butter,SERIF,665);end();
  mower(979,442,.95,.45*e(114.45,3));
 }else if(T<126.1){
  desk(teal);heading(2,"Learn with AI");
  double u=e(121.24,1.33);
  for(int j=0;j<6;j++){
   if(T<118.35+j*.19)continue;
   double x=242+j*159+(j>2?49:-49)*u;
   enter(x,369-(j>2?54:0)*u,118.35+j*.19);
   label(0,0,141,104,11,j>2&&u>.25?peach:mint);
   txt("$50",0,0,42,ink,HEAVY);end();
  }
  if(T<121.24)reveal("$300 sales",640,509,423,119.05);
  else{
   reveal("$150 costs",930,444,397,121.56,peach,1,39);
   reveal("$150 profit",350,502,397,123.14,mint,-1,39);
  }
 }else{
  desk(teal);heading(2,"Learn with AI");
  for(int j=0;j<3;j++){
   double t=126.39+.77*j;if(T<t)continue;
   enter(252+385*j,400,t);
   note(0,0,vector<string>{"Sales","Costs","Profit"}[j],j?"$150":"$300",j==2?mint:j?peach:cream,0,281);end();
   if(j>0)title(j==1?"−":"=",60+385*j,400,69);
  }
 }
}
void college(){
 desk(indigo);heading(3,"Find a place to start");
 if(T<153.65){
  double u=e(135,7)*(1-e(147.6,2));
  push(317,407,1,-3);
  title(T<147.5?"A big":"One",0,-51,74);
  title(T<147.5?"decision.":"question.",0,40,72,butter,SERIF);end();
  for(int j=0;j<5;j++){
   push(934+(j-2)*78*u,410+(j%2)*20*u,1,(j-2)*14*u);
   page(0,0,1.75);end();
  }
  tag(T<140.5?"Where to begin?":T<147.45?"College?":"What matters?",923,411,34);
 }else if(T<162.47){
  Lines l={"I need to start thinking about college,", "but I don’t know where to begin."};
  if(T>=157.25){l.push_back("Ask me one question at a time to help");l.push_back("me figure out what matters to me.");}
  if(T>=160.8)l.push_back("Don’t recommend a college yet.");
  conversation(true,408,153.64,l,42,1030,640);
 }else if(T<169.64){
  Lines l={"Do you already have a career or field in mind,"};
  if(T>=166.23){l.push_back("or do you want college to help you explore");l.push_back("different possibilities?");}
  conversation(false,401,162.52,l,43,1127,640);
 }else{
  enter(640,405,169.64,-3);
  title("Don’t know where to begin?",0,-60,65,cream,HEAVY,1117);
  title("Ask AI for the first question.",0,46,66,butter,SERIF,1148);end();
 }
}
void revisions(){
 if(T<180.44){
  if(T<174.67)return;
  title("To iterate means to build something",640,280,50,cream,HEAVY,1150);
  if(T>177.03)title("in versions, using each version to improve the next.",640,347,43,butter,BOOK,1150);
  for(int j=0;j<3;j++){
   double at=175.2+1.35*j;if(T<at)continue;
   enter(291+j*348,492,at,4*j-4);
   label(0,0,245,157,11,white);
   for(int i=0;i<=j;i++)rr(0,-45+27*i,182-i*32,12,5,ink);
   txt("Draft "+to_string(j+1),0,47,31,teal,HEAVY);end();
   if(j<2)routeLine(425+j*348,492,80,0,at+.77,.55);
  }
 }else{
  double u=e(184.05,.68);
  push(640,385,1,-2);
  label(0,0,1022,292,13,white);
  txt("Give me ideas for a summer business.",0,-69,43,ink,HEAVY,943);
  if(u>0){
   line(-421,-66,-421+842*u,-71,coral,8);
   if(u<1)pencil(-421+842*u,-65,1,27);
   if(u>.7){
    txt("I’ll mow lawns on weekday afternoons.",0,26,42,teal,HEAVY,940);
    txt("Help me find weaknesses in my plan.",0,84,43,teal,HEAVY,938);
   }
  }else{txt("What kind? For whom? When?",0,51,46,russet,SERIF,938);}
  end();
 }
}
void later(){
 if(T<214.66){
  push(972,360);tag("Later round",0,173,36,peach,3);
  mower(29+42*e(203.1,2),25,.86,.62*e(203.1,2));
  if(T>205.09){
   line(-174,119,183,119,mint,6);
   
  }
  end();
  Lines l={"I’m considering a lawn cutting","business."};
  if(T>=205.1){l[1]="business. I’ll serve homes";l.push_back("within biking distance.");}
  if(T>=207.55){l.push_back("Use the customer’s mower,");l.push_back("work weekday afternoons,");}
  if(T>=210.04)l.push_back("and charge by lawn size.");
  if(T>=211.73){l.push_back("Help me find weaknesses in");l.push_back("the plan and improve it.");}
  conversation(true,418,202.72,l,34,666,391);
 }else{
  Lines l={"Let’s pressure-test it."};
  if(T>217)l.push_back("How will you quote lawn sizes?");
  if(T>218.56)l.push_back("What happens when it rains?");
  conversation(false,398,214.69,l,38,699,410);
  enter(994,402,214.92,3);
  notebook(0,0,352,295);
  txt("Lawn care",0,-91,36,ink,HEAVY);
  line(-137,-57,137,-57,ink,3);
  if(T<218.54){
   for(int j=0;j<2;j++){
    rr(-64+128*j,13,90,60+j*33,4,0x83ce6a,ink,4);
    txt("$?",-64+128*j,91,35,ink,HEAVY);
   }
  }else{
   for(int j=0;j<16;j++){
    double y=-44+fmod(335*(T-218.54)+jitter(j)*75,75);
    line(-108+j*15,y,-115+j*15,y+16,ocean,5);
   }
   txt("Rain backup",0,71,32,ink,BOLD);
   txt("Friday",0,110,38,teal,HEAVY);
  }
  end();
 }
}
void iteration(){
 desk(T<189?grape:T<202.7?teal:T<214.66?pine:ocean);heading(4,"Iterate with AI");
 if(T<189)revisions();
 else if(T<202.7){
  if(T<191.21){
   split("The first","round.","",189);paper(916,391,"My goal",{"Earn money","this summer"},{189,189.82},498);
  }else{
   conversation(true,303,191.25,{"Give me ideas for a summer business."},43,990);
   if(T>=194){
    Lines l={"Here are some ideas."};
    if(T>=195.53)l.push_back("Lawn care, pet sitting, tutoring,");
    if(T>=198.73)l.push_back("car washing, and selling crafts online.");
    conversation(false,495,194,l,37,982);
    if(T>=198.78)line(154,523,154+170*e(198.78,.45),523,coral,5);
   }
  }
 }else later();
}
void draw(int k,double t){
 if(k<2){push(0,21);published(k,t);end();}
 else if(k<5)history();
 else if(k<=6)published(k,t);
 else if(k<=16)thought();
 else if(k<=23)learning();
 else if(k<=31)college();
 else if(k<=38)iteration();
 else published(k,t);
}
