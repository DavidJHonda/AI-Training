void strengths(){
 if(T<50){
 frame("Building this course","SAMPLE TASKS  /  OUR GRADES");
 small("COURSE CODE",48,213);small("LESSON DRAFT",675,213);
 lt("Does the button work?",48,286,38,navy,HEAVY,530);
 rr(313,399,524,117,14,navy);
 lt("onClick  →  nextLesson()",86,400,30,mint,MONO,464);
 pill(T>33.5?"Lesson 2 opened":"Next lesson  →",285,524,380,T>33.5?jade:penblue);
 if(T>31.4){push(494-65*e(31.5,1.6),602-66*e(31.5,1.6),1-.23*beat(33.4));path(0,0);L(36,21);L(20,24);L(9,41);paint(white,ink,3);end();}
 lt("Can students follow it?",675,286,38,navy,HEAVY,536);
 bool fixed=T>39.6;double f=e(39.6,1.04);
 for(int j=0;j<2;j++){
  double y=393+119*(j+(1-2*j)*f);
  rr(953,y,537,86,9,j?jade2:pale);
  lt(j?"What is a prompt?":"Improve a prompt.",710,y,32,navy,BOOK,490);
 }
 if(T>25.2&&T<39.5){arrow(1212,507,0,-112,warn,5);lt("Define it first.",690,577,28,warn,HEAVY);}
 if(T>40.63)lt("Reordered by the team",687,577,26,jade,HEAVY);
 for(int j:{0,1}){double t=j?24.58:19.9;if(T>t){push(528+619*j,213,ramp(t,.31),-7);rr(0,0,107,71,12,j?warn:jade);txt(j?"C−":"A+",0,0,42,white,HEAVY);end();}}
return;}
 if(T<75.17){
 bool memo=T>71.81;frame("1    Reshape your material",memo?"VOICE MEMO":"STUDY GUIDE");
 small(memo?"RECORDING  /  00:07":"MY NOTES",47,212);small(memo?"CHECKLIST":"STUDY GUIDE",681,212);
 if(!memo){
 for(int j=0;j<5;j++)line(32,319+62*j,583,319+62*j,0xc8d7e7,2);
 push(58,293,1,-2);lines({"printing press  ~ 1450s","          Europe","reuse the letters!","copies made faster"},0,0,501,43,penblue,HAND,1.45);end();
 show(61);lt("Make a study guide.",677,281,34,navy,HEAVY);end();
 for(int k=0;k<3;k++){show(64.3+k*1.44);lt(Lines{"When?","Where?","Why did it matter?"}[k],679,351+73*k,28,jade,HEAVY);if(k)lt(Lines{"1450s","Europe","Reusable letters sped up copying."}[k],678,387+k*73,30,navy,BOLD,564);end();}
 if(T>64.3){double p=e(64.3,1.16);line(382,304,512,304,jade,4);double x=447+278*p,y=282+106*p-53*sin(pi*p);rr(x,y,126,46,7,mark);txt("1450s",x,y,31,navy,HEAVY);}
 }else{
 for(int j=0;j<56;j++){double h=5+34*jitter(j)*(.5+.5*sin(j+T*5));line(61+9*j,307-h,61+9*j,307+h,j<22*(T-71.81)?jade:grey,4);}
 lines({"“Book a room and","text the team.”"},53,425,520,36,navy,BOOK);
 for(int j:{0,1}){show(72.12+.59*j);rr(694,340+95*j,34,34,7,sheet,jade,3);lt(j?"Text the team.":"Book a room.",743,340+95*j,37);end();}
 }return;}
 if(T<93.33){
 top("2    Explore possibilities","ESSAY CHAT");
 say(true,181,{"Give me three angles for an essay about printing in Europe."},75.35);
 if(T<=82)for(int k=0;k<3;k++){double y=358+k*91;show(77.65+.59*k);bool choice=k==1&&T>82;
 rr(631,y,1145,78,15,choice?jade2:white,choice?jade:0xcbd3da,choice?4:1);
 txt(to_string(k+1),110,y,31,grey,MONO);lt(Lines{"How did printers work?","Who could afford a book?","How did news travel?"}[k],168,y,34);
 if(choice)tick(1145,y,ramp(82));end();}
 if(T>82){show(82);rr(639,457,1140,274,19,white);small("MY CHOICE",92,376);lt("Who could afford a book?",92,439,43,navy,HEAVY);if(T>84.3){show(84.3);lt("How did book prices change?",92,523,39,penblue);end();}end();}return;}
 if(T<109.77){
 if(T>=106.7){frame("3    Find what matters","SAMPLE ARTICLES");for(int k:{0,1}){small(k?"ARTICLE B":"ARTICLE A",55+k*624,241);lines(k?Lines{"“Books still cost too much","for many families.”"}:Lines{"“Printing lowered","the price of books.”"},55+k*624,366,520,37,navy,BOOK);}txt("Can both claims be true?",640,550,36,jade,HEAVY);return;}
 frame("3    Find what matters","FICTIONAL SCHOLARSHIP");
 small("SAMPLE APPLICATION   /   PAGE 2",48,217);
 lt("Arts Scholarship",48,298,44,navy,BOOK);
 wash(42,431,538,102.03);lines({"Attach a sample of your work.","Applications close May 1.","Keep a copy for your records."},53,362,534,32,navy,BOOK,2.14);
 say(true,204,{"When is the deadline?","Show me the source."},95.6,660,575,32);
 say(false,398,{"Applications close May 1.","See page 2."},99.33,660,575,32);
 if(T>103.2){arrow(697,508,-119,-69,jade,5);tick(534,431,ramp(103.38));}
return;}
 top("4    Work through problems","TRIP BUDGET   /   EXAMPLE");
 lt("Can I stay another night?",66,231,44,navy,HEAVY,960);
 txt("$100",1194,231,45,jade,HEAVY,193,1);
 double fare=e(114.5,1.3),stay=e(120.3,1.2)*(1-e(126.2,.84));double spent=60*fare+55*stay;
 rr(637,342,1150,79,14,0xd1d9df);rect(70,308,11.31*60*fare,68,penblue);rect(70+678.6*fare,308,11.31*min(40.,55*stay),68,0xec8e56);
 if(spent>100)rect(1177,308,35,68,warn);
 for(int k=0;k<2;k++){show(112.85+5*k);lt(k?"Extra night":"Return train",75,446+k*78,34);lt(k?"$55":"$60",444,446+k*78,36,navy,HEAVY);if(k&&T>126.2)line(70,524,70+475*ramp(126.2),524,warn,6);end();}
 txt("$"+to_string(abs(100-int(round(spent))))+(spent>100?" over":" left"),937,478,54,spent>100?warn:jade,HEAVY,482);
 if(T>126.2){show(126.2);lt("I’ll take the train home tonight.",74,606,35,jade,HEAVY);end();}
}
