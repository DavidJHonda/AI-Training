if(T<84.35){hanoi();
 if(T>48.4&&T<62.8){
 double x=mix(32,491,e(48.4,3.6))+880*e(57,5.8);
 push();alpha(e(48.4,1.2));oval(x,302,113,12,0x302525);rat(x,264,1.96,1,false);end();
 if(T>54.3&&T<57.7){push();alpha(e(54.3,.44));CGContextAddEllipseInRect(g,CGRectMake(x-139,212,96,96));stroke(butter,5);end();}}
 return;}
 if(T<99.66){bg(0x075049,2);thoughtLines(T<94?Lines{"The city wanted fewer rats.","It paid for more tails."}:Lines{"What did people expect?","What actually happened?"},640,369,59,1154,cream,BOOK);return;}
 if(T<174.25){
 int j=T<120.4?0:T<149?1:2;bg(j==1?0x075049:0x36296f,2);
 numberedHeading(j+1,Lines{"Text messaging","GPS","Wider highways"}[j],146);
 if(j==0){
 if(T<110.35){base::handset(332,407,.86,"Network",{"Service update"},100.24);
 thoughtLines({"A phone company","could send customers","short updates."},861,393,48,657,cream,BOOK);}
 else{base::handset(331,388,.77,"Alex",{"Meet at 4?"},110.35);base::handset(945,388,.77,"Sam",{"Sounds good!"},113.5);
 arrow(489,342,275*e(111.3,1.5),0,mint,7);if(T>=113.5)arrow(788,428,-276*e(113.5,1.6),0,butter,7);mid("Texting became an everyday conversation.",603,40,white);}
 }else if(j==1){globe(321,390,1.04);
 if(T<128.84)thoughtLines({"The military needed","a way to pinpoint","locations."},884,380,49,632,white,BOOK);
 else{txt("Precise timing also helps",875,253,39,cream,BOOK,647);
 for(int k=0;k<3;k++){double start=vector<double>{132.8,137.9,139.3}[k];if(T<start)continue;show(start);txt(Lines{"Banks process payments","Power grids stay in sync","Deliveries arrive on time"}[k],879,348+k*87,40,accents[k],HEAVY,658);end();}}}
 else{double p=e(156.8,3.8),slow=e(163,5.8);int n=4+int(2.01*p);
 for(int j=0;j<n;j++){double y=366+(j-(n-1)*.5)*55;rr(640,y,1112,53,0,ink);for(int h=0;h<12;h++)line(105+90*h,y-26,154+90*h,y-26,cream,2);for(int i=0;i<12;i++){if(i%3&&slow<(i%3==1?.26:.70))continue;push(139+fmod(84*i+j*117+142*(min(T,163.)-148)+24*max(0.,T-163),1008.),y);rr(0,0,73,40,12,accents[(i+j)%3]);rr(3,0,40,30,5,ink);rr(1,0,24,30,5,cream);end();}}
 mid(T<163?"Houston widened the highway to ease traffic.":"Rush-hour trips took 30–55% longer from 2011 to 2014.",600,38,cream,BOOK);}return;}
 if(T<218.98){T+=2.9;voyage(true);return;}
 closeLesson({"Some of the biggest results","are the ones nobody predicted."},{"That’s the best reason to stay curious."},225.74);
