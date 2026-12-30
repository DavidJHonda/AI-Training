if(T<14.94)return classic(min(T,14.19));
Lines names={"Investigate disease","Find cancer","Read a menu","Prepare for a flood"};
if(T<23.3){
 bg(0x1b3656,2,muted);mid("What can AI help us do?",142,51,cream);
 for(int j=0;j<4;j++){double t=vector<double>{14.95,17.36,20.04,21.26}[j];if(T<t)continue;
 show(t);double x=334+j%2*615,y=307+185*(j/2);
 rr(x,y,579,154,20,sheet);pointNumber(j+1,x-228,y,34);
 txt(names[j],x+40,y,40,navy,HEAVY,442);end();}return;}
 if(T<28.7)return classic(max(23.5,T));
 if(T<79.65){protein();numberedHeading(1,names[0],140);return;}
 if(T<109.9){bg(0x30225a,2);
 numberedHeading(2,names[1],149);
 push(35,83,.91);base::scanF(97,T>=96.8);end();
 thoughtLines(T<89.1?Lines{"Can you spot a","tiny change in","this scan?"}:T<96.8?Lines{"In the Swedish trial,","doctors using AI","found more cancers."}:Lines{"AI flags an area.","Doctors examine it","and decide what","care is needed."},333,392,44,564,cream,BOOK);return;}
 if(T<125.3){bg(0x075049,2);numberedHeading(3,names[2],156);
 if(T<118.1){for(int j=0;j<3;j++){double t=113.2+j*1.35;if(T<t)continue;show(t);push(247+j*393,393,1,j*3-3);label(0,0,352,190,16,accents[j]);txt(Lines{"Menu","Food label","Street sign"}[j],0,0,40,ink,HEAVY);end();end();}
 if(T<113.2)mid("What have you read today?",382,54,white,BOOK);}
 else thoughtLines({"Everyday print can be hard to access","if you’re blind or have low vision."},640,398,49,1100,cream,BOOK);return;}
 if(T<145.3){T=T<133.6?T+5.94:max(139.54,T+3.34);menu();rr(640,125,569,106,18,deep);numberedHeading(3,names[2],125,640,520);return;}
 if(T<173.16){T+=T<158.6?3.36:4.61;flood();rr(568,130,784,99,18,deep);numberedHeading(4,names[3],130,568,735);return;}
 if(T<187.07){bg(deep,2);mid("What connects the four examples?",170,51,white);
 for(int j=0;j<4;j++){double x=349+j%2*595,y=311+j/2*119;pointNumber(j+1,x-233,y,31);lt(names[j],x-180,y,40,mint,HEAVY,427);}
 mid("Computing power supports human effort.",584,43,cream,BOOK);return;}
 closeLesson({"The big upside is happening today."},{"AI is already accelerating work","that protects and improves lives."},189.32);
