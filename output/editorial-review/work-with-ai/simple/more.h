void lawnChat(){
 if(T<100){
 top("Summer business","THOUGHT PARTNER");
 if(T<70.29){
 say(true,208,{"I’d like to earn money this summer by starting a small business.","Can we talk through what might fit me?"},58.47);
 say(false,407,{"What are you already good at? And what problems do people","around you regularly need help solving?"},64.47);
 return;}
 say(true,153,{"I’m good with dogs and teaching younger kids math."},70.27);
 Lines response={"That gives us three realistic directions."};
 if(T>=77.92)response.push_back("Pet care, math tutoring, and a neighborhood errand service.");
 if(T>=81.30)response.push_back("Which sounds most interesting to you?");
 if(T>=82.84)response.push_back("And which would be easiest to start?");
 say(false,323,response,74.42);
 return;}
 if(T<180){
 top("Thinking about college","ONE QUESTION AT A TIME");
 say(true,189,{"I need to start thinking about college, but I don’t know where","to begin. Ask me one question at a time to help me figure out","what matters to me. Don’t recommend a college yet."},153.49);
 if(T>159.36)line(473,372,473+643*e(159.36,.53),372,penblue,5);
 say(false,419,{"Do you already have a field in mind, or do you want college","to help you explore different possibilities?"},162.5);
 return;}
 if(T<201.16){
 top("Early round");
 say(true,199,{"Give me ideas for a summer business."},188.91);
 say(false,354,{"Lawn care, pet sitting, tutoring, car washing","or selling crafts online."},193.91);
 if(T>197.05)line(78,454,78+162*e(197.05),454,jade,5);
return;}
 top("Later round");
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
 show(221.31);pill("I’ll keep Friday open for rain delays.",640,579,1040,butter,navy,38);end();
}
