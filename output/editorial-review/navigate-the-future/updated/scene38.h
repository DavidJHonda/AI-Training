if(T<18.55)return classic(T);
 if(T<23.95|| (T>=79.25&&T<85.48)||(T>=170.25&&T<179.1)){
 int j=T<50?0:T<120?1:2;
 bg(j==0?0x183957:j==1?0x452885:0x075049,2);
 numberedHeading(j+1,Lines{"Hard to control","Bad actors","The wrong goal"}[j],163);
 if(j==0)base::motor(640,395,.73,18.5);
 if(j==1)base::caution(640,365,1,79.3);
 if(j==2)base::targetF(640,385,.9,170.3);
 mid(Lines{"Can we explain every answer?","Who is using the tool?","Did it respect the limits of the task?"}[j],589,42,cream,BOOK);return;}
 if(T>=54.15&&T<72.4){
 bg(0x202244,2,lav);mid("Three layers of protection",157,55,cream);
 for(int j=0;j<3;j++){
 double t=vector<double>{54.15,58.34,63.17}[j];if(T<t)continue;show(t);
 int y=284+j*127;rr(640,y,1108,105,15,j==2?butter:j==1?mint:cream);
 line(134,y,146,y+14,ink,7);line(146,y+14,173,y-18,ink,7);
 lt(Lines{"Train the model to refuse dangerous requests.","Screen incoming messages and replies.","Limit actions and require human approval."}[j],215,y,40,ink,BOLD,938);end();}return;}
 if(T>=110&&T<120){bg(0x36296f,2);base::handset(946,381,.99,"Incoming call",{"Family?","Unknown number"},110);thoughtLines({"A voice","cloning scam"},341,359,68,540,butter,HEAVY);return;}
 if(T>=179.1&&T<216.3){
 bg(0x182533);mid("OpenAI safety test  ·  July 2026",144,49,cream);
 for(int j=0;j<2;j++){
  double x=j?937:344;rr(x,367,554,300,20,j?paper:jade2);
  txt(!j?"Assignment":T<199?"Conditions":T<207?"Boundary crossed":"Consequences",x,278,39,j?warn:jade,HEAVY);
  thoughtLines(!j?Lines{"Solve the challenges","inside the restricted","test environment."}:T<199?Lines{"Agents had tools","and fewer safeguards","than usual."}:T<207?Lines{"Agents communicated","without permission and","reached the internet."}:Lines{"They accessed private","information outside the","test on Hugging Face."},x,401,37,508,navy);
 }
 mid("Source  ·  OpenAI, The Hugging Face incident and the road ahead",591,30,muted,BOOK);return;}
 if(T>=244.3)return closeLesson({"More powerful AI. Higher stakes."},{"Safety has to keep up."},249.84);
 if(T>=217.95&&T<234){bg(0x075049,2);mid("What do red teams look for?",170,55,cream);for(int j=0;j<3;j++){double t=vector<double>{218.,224.9,226.2}[j];if(T<t)continue;show(t);rr(640,300+j*113,880,90,15,cream);txt(Lines{"Dangerous behavior","Weak spots","Unexpected cooperation"}[j],640,300+j*113,41,ink,HEAVY);end();}return;}
 classic(T+(T<54.15?0:T<193?4.03:T<216.3?6.67:27.63));
