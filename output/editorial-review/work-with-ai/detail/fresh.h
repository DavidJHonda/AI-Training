// Extra scenes on the review timeline.
void fresh(int i){
 if(i==9){
 bg(0x122e44);
 if(T<100){
 txt("AI does some things",640,315,76,white,HEAVY,1160);
 show(9.47);txt("better than others.",640,426,83,butter,HEAVY,1160);end();
 }else{
 for(int j=0;j<3;j++){
 show(299.91+1.03*j);txt(Lines{"Same AI.","Different jobs.","Different results."}[j],640,241+124*j,83,j==2?butter:white,HEAVY,1185);end();}}
 return;}
 if(i==12){
 if(T<60){
 top("1. Share your situation");
 rr(640,394,1130,394,22,sheet);small("COLLEGE ESSAY",127,265);
 for(int k=0;k<3;k++){double y=345+k*83;show(37.84+k*1.95);
 lt(Lines{"What?","Who?","For whom?"}[k],126,y,35,jade,HEAVY);
 lt(Lines{"My application essay","High school senior","College admissions readers"}[k],448,y,41,navy,BOLD,670);end();}return;}
 if(T<120){
 top("3. Describe the answer you want","",navy,0x152d49);
 for(int k=0;k<3;k++){show(99.35+2.9*k);
 double y=286+123*k;lt(Lines{"Format","Length","Tone"}[k],144,y,48,mint,HEAVY);
 lt(Lines{"Photo caption","One sentence","In my own voice"}[k],565,y,49,white);
 line(145,y+52,1124,y+52,grey,2);end();}return;}
 top("4. One job at a time");
 if(T<140.6){for(int k=0;k<3;k++){double x=255+385*k;show(130.24+k*.69);
 rr(x,325,331,115,17,k?sheet:navy);txt(Lines{"Thesis","Outline","Draft"}[k],x,325,43,k?grey:white,HEAVY);end();}
 show(135.68);arrow(256,462,0,-60,jade,6);lt("Stop here for my review.",305,458,47,jade,HEAVY);end();}
 else{say(true,215,{"Write me a 5-page paper on the Cold War with","an outline, thesis, research, MLA citations,","and a conclusion."},140.6,58,1164,42);
 show(146.21);txt("That’s a lot to review at once.",640,538,40,warn,HEAVY);end();}
 return;}
 if(i==13){
 top("A new chat");
 say(true,209,{"What kind of car should I look for?"},167.98,62,826);
 say(false,355,{"Have you considered an SUV?"},169.36,61,827);
 show(169.6);pickup(1063,438,false,jade);end();
 if(T<174.56){show(170.86);lt("Nate’s preference is missing.",91,564,39,warn,HEAVY);end();}
 else{say(true,496,{"I prefer pickups."},174.58,61,827);show(176.29);pickup(1063,574,true,0xe4682d);end();}
 return;}
 if(i==14){
 top("Make your move");
 bool fix=T>=181.9,quit=T>=189.03;double exit=e(191.36,.72);
 rr(640,299,1154,211,17,sheet);
 small("MY DRAFT",99,238);
 lt("Quiz scores rose from 6/10 to 8/10.",97,297,39,navy,BOOK,1064);
 double p=fix?e(187.29,.88):e(178.02,1.1);
 if(fix)lt("The gain was",97,360,37,navy,BOOK);
 if(quit)lt("two points.",114+tw("The gain was",37,BOOK),360,37,jade,HEAVY);
 push(-exit*1280,0);
 rr(640,528,1154,185,20,pale);
 small("AI",100,481,penblue);
 if(quit){lt("Homework always improves everyone’s scores.",96,558,39,navy,BOLD,1050);strike(420,557,146,190.19,warn);cross(1163,484,.89,warn);}
 else if(!fix){if(p>.97)lt("Quiz scores rose from 6/10 to 8/10.",97,555,39,navy,BOOK,1080);if(T>177.5)tick(1154,489,ramp(177.5));}
 else if(T<185.1){lt("The gain was three points.",96,554,40);strike(441,554,111,183.65,warn);}
 else{lt("8 − 6 = 2",96,556,39);if(T>186.6)tick(1160,481,ramp(186.6));}
 end();
 if(!fix){rect(86,262,1093,72,sheet);lt("Quiz scores rose from 6/10 to 8/10.",97,555-p*258,39,navy,BOOK,1050);
 if(T<178.02)lt("Check against my notes     6/10  →  8/10",97,326,36,jade,HEAVY,1070);}
 if(fix&&!quit&&T>=185.1)lt("two points.",114+tw("The gain was",37,BOOK)+65*(1-p),554-p*194,37,jade,HEAVY);
 if(exit>0){push(1280*(1-exit),0);rr(640,527,1153,177,19,jade2);small("ASK MY TEACHER",100,488);lt("What else could explain the change?",96,555,43,navy,HEAVY);end();}
 return;}
 if(i==15){
 bg(0xeee9db);
 rr(641,385,1149,465,9,sheet);small("GROUP HISTORY PROJECT",111,210);
 lt("How did students get to school in 1965?",109,280,48,navy,BOOK,1082);
 line(111,328,1168,328,0xccc8be,3);
 if(T<19.82){
 inkIn("Everyone took the bus.",113,424,1000,46,10.55,1.52,navy,HEAVY);
 strike(228,424,221,19.03,warn);}
 else{show(19.82);lines({"Some students","rode bikes."},113,412,494,49,jade,HEAVY);end();}
 show(17.57);push(923,467,1,-2);rr(0,0,480,218,1,0xeadabb);
 txt("1965 yearbook   “We biked to class.”",0,-70,26,navy,BOOK,449);
 line(-209,-42,209,-42,navy,2);
 for(int j:{-1,1}){push(j*114,44,.8);dot(-65,0,41,0xeadabb,navy,6);dot(65,0,41,0xeadabb,navy,6);
 path(-65,0);L(-21,-66);L(0,0);L(-65,0);L(-21,-66);L(43,-66);L(0,0);stroke(jade,7);
 line(65,0,39,-86,navy,6);line(39,-86,64,-86,navy,6);line(-37,-68,-9,-68,navy,7);end();}end();end();
 }
}
