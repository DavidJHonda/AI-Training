if(T<22.84)return classic(T);
 if(T<104.65){
 bg(paper);line(640,122,640,523,0xcbbd9d,3);
 for(int j=0;j<2;j++){double x=332+616*j;
 txt(j?"Geoffrey Hinton":"Dario Amodei",x,153,51,navy,BOOK,563);
 txt(j?"Newsthink  ·  2026":"Machines of Loving Grace  ·  2024",x,215,25,grey,MONO,555);
 double t=j?71.85:33.63;
 if(T<t){if(T>=(j?61.5:26.3)){txt(j?"What worries him?":"What does he predict?",x,366,40,jade,BOOK,551);}continue;}
 show(t);thoughtLines(j?Lines{"“We give them goals,","and from those goals","they derive other goals.”"}:Lines{"He predicts 50–100 years","of progress in biology","and medicine could take","just 5–10 years."},x,356,40,557,navy,BOOK);end();
 if(T>(j?85.6:46.55)){txt(j?"Hope":"Concern",x,510,34,j?jade:warn,HEAVY);txt(j?"Earlier cancer detection":"Can society handle the risks?",x,561,35,j?jade:warn,BOLD,548);}}
 if(T>92.88)mid(T<98?"Where do their views overlap?":"Both see potential benefits and serious risks.",647,39,navy,HEAVY);return;}
 if(T<113.32)return classic(T-1.37);
 if(T<154.92){
 int j=T<122.2?0:T<130.1?1:T<137.13?2:T<147.15?3:4;
 double t=vector<double>{113.32,122.2,130.1,137.13,147.15}[j];double next=vector<double>{117.45,125.14,132.5,140.9,151.2}[j];
 bg(j%2?0x36296f:0x075049,2);mid(Lines{"How will jobs change?","How fast will AI change?","How much can AI produce?","How will other people use AI?","What will tomorrow’s headline say?"}[j],156,49,cream,BOOK);
 if(j==0){for(int k=0;k<4;k++)if(T>t+k*.5){push(224+k*53,445-k*37,.83,k*5-10);label(0,0,339,177,12,accents[k]);txt(Lines{"Basics","Practice","Projects","Expertise"}[k],0,0,49,ink,HEAVY);end();}}
 if(j==1)base::clockFace(329,382,1.02,3+T-t);
 if(j==2){for(int k=0;k<3;k++){push(207+k*121,381+24*cos(T+k),1,(k-1)*14);label(0,0,175,226,8,accents[k]);for(int m=0;m<4;m++)line(-57,-75+30*m,48,-75+30*m,ink,6);end();}}
 if(j==3){for(int k=0;k<3;k++){push(305+141*sin(2*pi*k/3+T/5),382+118*cos(2*pi*k/3+T/5));dot(0,0,65,accents[k],ink,5);txt(Lines{"You","Peer","AI"}[k],0,0,34,ink,HEAVY);end();}}
 if(j==4){push(322,380,1,-5);label(0,0,420,278,8,paper);txt("Tomorrow",0,-83,49,ink,BOOK);line(-186,-43,186,-43,ink,4);for(int k=0;k<4;k++)line(-182,-13+k*31,90+67*sin(k+T),-13+k*31,grey,6);end();}
 if(T>=next){show(next);Lines a[]={{"Go deep in a subject","you care about."},{"Stay curious.","Keep what works."},{"Practice coming up","with your own ideas."},{"Choose how you use AI","and work with others."},{"Make something real","with AI today."}};thoughtLines(a[j],885,384,49,655,butter,HEAVY);end();}else thoughtLines({"What’s in","your hands?"},888,384,50,604,cream,BOOK);return;}
 if(T<165.97){bg(0x075049,2);thoughtLines(T<161.57?Lines{"You don’t control every outcome.","Your choices still matter."}:Lines{"Stay informed.","Act on what you can control."},640,365,59,1138,cream,BOOK);return;}
 closeLesson({"You can’t control where AI goes next."},{"You can build the skill and judgment","to decide what you do next."},169.2);
