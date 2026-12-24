void lawnChat(){
 if(T<100){
 top("Summer business","THOUGHT PARTNER");
 if(T<70.29){
 say(true,182,{"I’d like to earn money this summer by starting a small business.","Can we talk through what might fit me?"},58.47);
 say(false,376,{"What are you already good at? What problems do people","around you regularly need help solving?"},64.47);
 bar("What would you tell it about yourself?");return;}
 say(true,193,{"I’m good with dogs and teaching younger kids math."},70.27);
 say(false,342,{"Three ideas to consider"},74.25);
 for(int k=0;k<3;k++){show(77.86+.84*k);pill(Lines{"Pet care","Math tutoring","Local errands"}[k],240+397*k,523,347,k<2?jade2:pale,navy,30);end();}
 bar(T<81.1?"Which options fit the student’s skills?":T<84.36?"Which sounds interesting? Which is easiest to start?":"A good conversation asks about you first.");return;}
 if(T<180){
 top("Thinking about college","ONE QUESTION AT A TIME");
 say(true,189,{"I need to start thinking about college, but I don’t know where","to begin. Ask me one question at a time to help me figure out","what matters to me. Don’t recommend a college yet."},153.49);
 if(T>159.36)line(473,372,473+643*e(159.36,.53),372,penblue,5);
 say(false,419,{"Do you already have a field in mind, or do you want college","to help you explore different possibilities?"},162.5);
 bar("Ask for a starting point.");return;}
 if(T<201.16){
 top("Summer business","EARLY ROUND");
 say(true,199,{"Give me ideas for a summer business."},188.91);
 say(false,354,{"Lawn care, pet sitting, tutoring, car washing","or selling crafts online."},193.91);
 if(T>197.05)line(78,454,78+162*e(197.05),454,jade,5);
 bar(T<194?"Where could this conversation go?":"Which idea is worth exploring?");return;}
 top("Summer business","LATER ROUND   /   LAWN CARE");
 if(T<220.14){
 say(true,182,{"I’m considering a lawn cutting business.","I’ll bike to nearby homes, use the customer’s","mower and work weekday afternoons.","I’ll charge by lawn size.","Find a weakness and ask me about it."},201.16,35,799,32);
 line(66,444,66+579*e(211.47),444,penblue,5);
 show(201.18);mower(1051+49*(1-e(201.19,1.2)),343,.77,e(201.19,1.2));end();
 for(int j=0;j<3;j++){show(204+j*2.4);txt(Lines{"Biking distance","Their mower","Weekday afternoons"}[j],1052,461+62*j,30,jade,HEAVY,383);end();}
 say(false,499,T<218.51?Lines{"How will you quote lawn sizes?"}:Lines{"How will you quote lawn sizes?","What happens when it rains?"},214.42,35,799,32);return;}
 top("What happens when it rains?","MY REVISED PLAN",navy,0x123d40);
 double p=e(220.75,.76);
 for(int j=0;j<6;j++){
 double x=144+j*197;push(x,317-48*p*(j==5));
 rr(0,0,172,104,10,j==5?peach:mint);txt("$50",0,0,42,navy,HEAVY);
 if(j==5){strike(0,0,148,220.89,warn);for(int k=0;k<15;k++){double a=-80+171*jitter(k),b=-125+fmod(T*156+157*jitter(2*k),223);line(a,b,a-7,b+16,sky,4);}}
 end();}
 txt(T<220.97?"6 lawns   ×   $50   =   $300 in sales":"5 lawns   ×   $50   =   $250 in sales",640,471,50,white,HEAVY,1180);
 show(221.31);pill("I’ll keep Friday open for rain delays.",640,611,1040,butter,navy,38);end();
}
void mapview(){
 double f=e(141.12,1.02);
 top("Dallas to two campuses",T<141.3?"REGULAR CHAT":"RESEARCH",navy,0xe5f2df);
 push(0,157);clip(0,0,1280,563);
 for(int i=0;i<14;i++)line(150*i-500,0,150*i-270,563,0xfdf6df,11);
 for(int i=0;i<8;i++)line(0,109*i,1280,109*i-255,0xfcf8ed,9);
 push(0,-46*f,1+.10*f);
 for(int k:{0,1}){
 int x=k?328:122,y=k?327:404;C col=k?jade:penblue;
 double p=e(135+k*.73,1.4);line(296,88,mix(296,x,p),mix(88,y,p),col,9);
 dot(x,y,16,col,white,4);txt(k?"Texas A&M":"UT Austin",x,y+47,28,navy,HEAVY,203);}
 dot(296,88,15,ink,white,4);lt("Dallas",325,82,31,navy,HEAVY,170);
 end();small("SCHEMATIC ROUTES",38,518,grey);end();
 double x=543-39*f;
 rr(x+360,430,711,498,19,sheet,0xc1ccc6,3);
 if(T<141.29){small("QUICK QUESTION",x+39,254,penblue);
 lines({"How long would it take to","drive from Dallas to each","campus?"},x+39,349,640,41,navy,HEAVY,1.35);
 show(137.26);lines({"Check a map for traffic","at your departure time."},x+39,555,619,34,jade);end();return;}
 show(141.34);small("REPORT EXCERPT    /    PHYSICS",x+32,224);
 for(int k=0;k<2;k++){
  double y=294+139*k;show(142.6+1.36*k);if(T>149.4+2.1*k)wash(x+26,y,647,149.4+2.1*k,mark,45);if(T>158.4)line(x+33,y+105,x+33+239*e(158.4,.55),y+105,jade,3);
  lt(k?"UT Austin":"Texas A&M",x+34,y,34,navy,HEAVY);lt(k?"PHY 108":"PHYS 291",x+650-184,y,28,penblue,MONO,185);
  lt(k?"An introduction to lab research.":"Research with a faculty supervisor.",x+34,y+48,32,navy,BOLD,635);
  lt(k?"catalog.utexas.edu":"catalog.tamu.edu",x+34,y+88,23,jade,MONO);end();}
 line(x+35,547,x+665,547,0xd0dadd,3);
 wash(x+24,596,640,156.84,jade2,43);lt("Also check admissions and costs.",x+34,596,33,navy,HEAVY,635);
 lt("Open each source and verify eligibility.",x+34,642,29,jade,BOLD,634);end();
}
void tools(){
 if(T>130){mapview();return;}
 if(T<65){
 top("Which model?","DEPENDS ON YOUR APP AND PLAN");
 bool harder=T>52.54;
 say(true,192,harder?Lines{"Help me plan a summer business. Include costs, pricing","and how many customers I’ll need."}:Lines{"Suggest a funny movie for tonight."},harder?52.55:47.76);
 for(int j=0;j<2;j++){
 bool sel=j==harder;double x=332+615*j;
 rr(x,487,566,154,21,sel?navy:sheet);
 txt(j?"More capable model":"Everyday model",x,451,37,sel?mint:grey,HEAVY,505);
 txt(j?"Work through the numbers":"Get a quick suggestion",x,520,30,sel?white:grey);}
 bar(harder?"Which costs change as you add customers?":"A quick recommendation can be enough.");return;}
 if(T<94.63){
 top("How much thinking?","SAME MODEL   /   LESS EFFORT");
 line(192,258,1086,258,0xc4cdd7,14);dot(637-443*e(81.5,1.06),258,26,penblue,white,4);
 txt("Less",191,206,30,navy,HEAVY);txt("More",1086,206,30,navy,HEAVY);
 small("MEETING NOTES",79,348);lines({"“Write a script, film it,","then cut the video.”"},80,421,510,36,navy,BOOK);
 arrow(556,442,85,0,penblue);
 for(int j=0;j<3;j++){double y=357+83*j;show(85.15+j*1.59);
 rr(724,y,38,38,7,white,penblue,3);lt(Lines{"Write the script","Film the scenes","Edit the video"}[j],776,y,35);end();}
 bar("A checklist puts existing notes in order.");return;}
 top("Divide the video project","SAME MODEL   /   MORE EFFORT");
 lt("One week. Four schedules.",57,220,43,navy,HEAVY,680);
 pill("Deadline   •   Friday 4 p.m.",998,222,478,navy,white,29);
 string days[]={"Mon","Tue","Wed","Thu","Fri"};
 for(int j=0;j<5;j++){double x=416+j*182;txt(days[j],x,302,29,navy,MONO);}
 int avail[]={3,6,12,24};
 for(int j=0;j<4;j++){
 double y=365+77*j;show(95+j*.68);lt(Lines{"Alex","Jo","Sam","Lee"}[j],56,y,32,navy,HEAVY);
 if(j>1)pill("Editor",238,y,139,jade,white,24);
 for(int k=0;k<5;k++){bool free=avail[j]&(1<<k);
 rr(416+k*182,y,170,65,8,free?jade2:0xd9e1eb);if(free)txt("Free",416+k*182,y,23,jade,MONO);}
 end();}
 for(int j=0;j<5;j++){int person=min(j,3);
 double x=416+j*182,y=365+person*77;show(100.53+j*1.79);
 rr(x,y,170,65,9,j<2?penblue:jade);
 txt(Lines{"Script","Film","First cut","Review","Send 2 pm"}[j],x,y,28,white,HEAVY,159);end();}
 txt(T<99.75?"Green shows when each person is free.":"Who can edit after filming and still meet the deadline?",640,675,31,navy,HEAVY,1160);
}
