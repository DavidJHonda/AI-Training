void decisions(int active,double y){
 for(int k=0;k<3;k++){double x=224+416*k;bool hi=active==k;
  pill(Lines{"Use it","Fix it","Walk away"}[k],x,y,353,hi?jade:0xd9e1eb,hi?white:grey,32);
  if(hi)tick(x+127,y,.74,white);}}
void evaluate(){
 if(T<34){
 top("Two questions, every time","REVIEW");
 for(int k=0;k<2;k++){
  show(25.5+3.27*k);int y=280+173*k;small(k?"USEFULNESS":"ACCURACY",56,y-50);
  lt(k?"Is it good enough for what I need?":"Is it right?",56,y+14,55,navy,HEAVY,1160);end();}
 bar("A correct answer can still miss the point.");return;}
 if(T<59.69){
 top("Evaluate the answer","THREE STEPS");
 for(int j=0;j<3;j++){
 double t=vector<double>{40,46.86,54.21}[j];show(t);double y=257+140*j;
 dot(109,y,41,j==0?penblue:j==1?jade:navy);txt(to_string(j+1),109,y,39,white,HEAVY);
 lt(Lines{"Quick review","Closer look","Your move"}[j],199,y,42,navy,HEAVY,349);
 lt(Lines{"Does it answer your question?","Check the facts and the reasoning.","Use it, fix it or walk away."}[j],605,y,33,navy,BOLD,625);end();}
 bar("Match the checks to the task.");return;}
 if(T<104){
 top("Quick review",T<82?"MAYA’S CLASS DEBATE":"PLANNING AN OUTING",navy,sheet);
 rect(0,157,327,563,0xe2ecfa);
 for(int j=0;j<3;j++){
  double y=247+j*113;bool checked=T>vector<double>{69.7,81.29,92.72}[j];bool current=T>vector<double>{59.7,70.69,81.97}[j];
  rr(55,y,38,38,9,checked?jade:white,checked?jade:grey,3);if(checked)tick(55,y,.65,white);
  lt(Lines{"Read","Understand","Validate"}[j],100,y,32,current?navy:grey,current?HEAVY:BOLD,212);}
 if(T<82){
 small("YOU   /   MY REQUEST",379,205,penblue);lines({"Use my quiz scores. Give one claim and one","limitation. We took the same quiz twice."},379,260,853,34);
 small("AI   /   SAMPLE REPLY",379,391,jade);
 wash(371,465,804,67.7,jade2,51);lt("Scores rose from 6/10 to 8/10 after homework.",380,465,35,navy,BOLD,842);
 if(T>71.8){show(71.8);small("WHAT DOES THAT MEAN?",379,553);lt("The class gained two points.",380,612,38,navy,HEAVY,818);end();}
 }else{
 small("YOU",379,201,penblue);lt("Suggest three outings under $50 each.",379,252,37,navy,HEAVY,856);
 lt("Include the price of each one.",379,305,37,navy,HEAVY,852);
 small("AI",379,377);bool fix=T>96.72;
 for(int j=0;j<3;j++){double y=439+64*j;
 if(j<2||fix)lt(Lines{"Visit the gallery","See a movie","Pack a picnic"}[j],381,y,35);
 if(fix){show(96.72+.28*j);lt(Lines{"$12","$15","$8"}[j],890,y,34,jade,HEAVY);tick(1154,y,.75,jade);end();}
 else if(T>88.94+.68*j){show(88.94+.68*j);if(j<2){line(691,y,864,y,warn,3);lt("Price missing",895,y,30,warn,HEAVY);}else{rr(716,y,683,52,8,0xffe4d8);lt("Third idea missing",386,y,29,warn,HEAVY);}end();}}
 if(T>92.92){pill(fix?"Recheck all three":"Fix it",796,653,419,jade);if(T>95.32&&!fix)cursor(1010-91*e(95.32),690-41*e(95.32),.72);}
 else lt("What’s missing?",379,649,31,jade,HEAVY);}
 return;}
 assignment(T<194.97?"YOUR MOVE":"IF THE FIX FAILS");
 if(T>=194.97){
  say(true,189,{"Add one limitation. We took the same quiz twice."},194.92);
  say(false,331,{"Homework definitely caused the improvement."},195.28);
  if(T>197.03){strike(498,407,829,197.03,warn);lt("That claim goes beyond the evidence.",79,480,26,warn,HEAVY);}
  decisions(T>197.75?2:-1,560);bar("Try another approach or ask someone who knows the subject.");return;
 }
 small("MY REQUEST",57,212,penblue);small("AI   /   SAMPLE REPLY",662,212,jade);
 lines({"Use my quiz scores.","Give one claim and one","limitation. We took the","same quiz twice."},57,286,525,35);
 lt("My notes     6/10 before  •  8/10 after",57,477,26,penblue,MONO,521);line(612,209,612,478,0xc5cbd3,3);bool fixed=T>=190.89;
 lines({"Scores rose from 6/10 to 8/10","after homework."},662,286,555,34);
 if(T>=183.15){show(183.15);tick(1193,331,.8);lt("Accurate",664,393,26,jade,HEAVY);end();}
 if(!fixed&&T>185.34){show(185.34);lt("Missing the limitation",664,447,31,warn,HEAVY);end();}
 if(fixed){show(190.89);wash(649,458,585,191.06,jade2,93);lines({"Repeating the quiz might have","helped us remember the answers."},662,437,555,31);end();}
 decisions(T<188.39?-1:T<193.02?1:0,560);
 bar(T<183.15?"Would you use this reply as it stands?":T<188.39?"It’s accurate. Did it do both jobs?":T<190.89?"My edit request     “Add one limitation.”":T<194.97?"Check again. One claim and one limitation.":"If it still misses the point, try another approach.",navy,butter,32);
}
