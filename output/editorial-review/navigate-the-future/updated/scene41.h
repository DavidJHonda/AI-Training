if(T<6.44)return classic(T);
if(T<13.43){bg(0x153958,2,muted);thoughtLines({"An AI agent can plan steps","and use tools you allow","to get a job done."},640,366,66,1135,cream,BOOK);return;}
if(T<59.25){
 bg(fog);bool start=T<34.8;bool ok=T>=41.32;
 double p=e(34.26,.7),x=932-27*p;
 push(x,377,.90+.12*p);
 phoneFrame(0,0,520,549);
 txt("What Is AI?",0,-183,52,navy,BOOK);
 lt("Watch the lesson",-225,-96,26,navy,HEAVY);
 if(!start){double f=e(40.19,1.13),pos=192-61*f;rr(pos,-96,234-38*f,63,15,ok?jade2:0xffcdcb);txt("Show transcript",pos,-96,27-5*f,ink,BOLD);if(!ok)line(259,-143,259,-51,warn,5);}
 rr(0,60,455,202,12,deep);dot(0,60,41,aqua);path(-10,38);L(23,60);L(-10,82);paint(navy);
 rect(-219,200,409,7,muted);rect(-219,222,292,7,muted);end();
 if(T<27.45){
 thoughtLines(T<19.6?Lines{"Could we build","this course with","an AI agent?"}:T<23.5?Lines{"We could describe","the layout we","wanted."}:Lines{"We let the agent","edit the lesson","and test it."},332,376,53,548,navy,BOOK);
 }else if(start)thoughtLines({"“Put the video first.","Make the transcript","easy to open","on a phone.”"},328,380,48,567,navy,BOOK);
 else if(!ok){thoughtLines({"The button runs","off the screen."},304,373,50,521,warn,BOOK);}
 else{thoughtLines(T<46.5?Lines{"Now it fits.","Is it easy to use?"}:Lines{"We review","the lesson before","we publish it."},302,376,51,538,jade,BOOK);}
 return;}
 if(T<66.97){bg(0x36296f,2);mid("What else can agents do?",217,57,cream);base::row({"Research","Service","Office work"},403,59.72,.65);return;}
 if(T<110.8)return classic(T+11.03);
 if(T<131.43){bg(deep,2,muted);thoughtLines({"If an agent can do much of a job,","what happens to the people","doing it today?"},640,365,60,1148,cream,BOOK);return;}
 if(T<135.62){bg(0x075049,2);mid("How does an agent do the work?",366,59,cream,BOOK);return;}
 if(T<173.95){
 int j=T<140.1?0:T<144.72?1:T<148.64?2:3;bg(0x15284a,2,muted);
 numberedHeading(j+1,Lines{"Goal","Plan","Act","Check"}[j],154);
 Lines a[]={{"Make the transcript","easy to open","on a phone."},{"Find the button.","Adjust its spacing.","Test the layout."},{"The agent edits","the lesson file."},{"Does the button fit?","Is it easy to use?"}};
 thoughtLines(T<162?a[j]:Lines{"Try again or ask","for help. You decide","when it’s ready."},342,399,46,586,cream,BOOK);
 push(943,404);phoneFrame(0,0,368,386);
 txt("What Is AI?",0,-130,35,ink,BOOK);
 double f=j<2?0:j==2?e(145,2.5):1;
 lt("Watch the lesson",-161,-57,20,ink);
 rr(137-45*f,-57,171-31*f,41,7,f>.95?mint:0xffcdcb);
 txt("Show transcript",137-45*f,-57,20-4*f,ink);
 rr(0,55,322,138,7,deep);dot(0,55,27,aqua);path(-7,40);L(13,55);L(-7,70);paint(ink);end();
 if(j==3){dot(1127,566,45,mint);tick(1127,566,1,ink);}return;}
 closeLesson({"Agents do the work,","but the name on it is yours."},{"You ask, it acts. You make it better."},177.1);
