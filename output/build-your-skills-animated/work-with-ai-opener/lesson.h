
void lunch(){
 oval(0,76,208,52,cream,ink);oval(0,71,175,37,sky,ink,3);
 rr(0,48,295,58,25,gold,ink);rr(0,18,294,44,21,0xad5337,ink);
 path(-148,-11);L(-71,31);L(-14,9);L(98,29);L(148,-11);paint(butter,ink);
 rr(0,-15,303,27,14,coral,ink);
 for(int j=-4;j<=4;j++)oval(j*33,-32+6*sin(j*2),31,20,0x78b74a,ink,3);
 path(-146,-44);Q(-128,-130,7,-123);Q(137,-122,146,-44);paint(0xed9840,ink,6);
 for(int j=-3;j<=3;j++)line(j*33-4,-84+2*j*j,j*33+3,-88+2*j*j,cream,6);
}
void camera(double x,double y,double s,int mode,double snap){
 bool rushed=mode==1;double a=mode==2?e(54.35,1.4):0,shot=e(snap,.22);
 push(x,y,s,rushed?10+sin(T*12)*4*(1-shot):mode==2?-6+6*a:0);
 label(0,0,644,329,45,ink);rr(-35,0,528,294,24,mode==2&&T<53.6?smoke:mode==0?lav:0xffdc99);
 push();clip(-291,-144,510,288);
 if(mode==0){dot(-35,0,101,blue,ink,7);dot(-35,0,71,dark,ink);dot(-35,0,49,indigo,sky,5);dot(-60,-25,19,white);}
 else{push(-35+(rushed?89:56*(1-a)),10+(rushed?45:0),1,rushed?11:0);lunch();
 if(rushed&&shot>0){for(int j=1;j<=9;j++){push(6*j,-3*j);alpha(.13*shot);lunch();end();}}end();
 if(!rushed&&a>.01&&!shot){push();alpha(a*.72);for(int i:{-1,1}){line(-35+86*i,-146,-35+86*i,146,white,3);line(-295,48*i,214,48*i,white,3);}end();}
 if(T>=snap&&T<snap+.21){push();alpha(.82*(1-shot));rect(-300,-150,540,301,white);end();}}
 end();dot(267,0,39,white);dot(267,0,32-7*beat(snap,.35),cream,ink);end();}

vector<double> starts={0,6.4,14.5,19,28.28,35.65,41,50.2,59.4,64.8,71.87,80,93.74},wipes={28.28,50.2,64.8,80};
void draw(int k,double t){switch(k){
case 0:{slide("You’ve met","the tool.","Now what?",3.7);monitor(924,353,1.03,"AI","Ask anything…",1.1);cursor(1101-155*e(2,3),489-87*e(2,3));}break;
case 1:{chat("Working with AI","Help me plan a study session.","What are you studying?",t,9,"Who shapes the result?",12.2);}break;
case 2:{desk(pine);head("Can the tool guarantee the result?",166,53);motor(640,359,.64,t);band("Your decisions matter",17.5);}break;
case 3:{pairT("Same tool. Different results.","Student A",{"Help me study."},"Student B",{"Quiz me on cell division.","One question at a time."},19,21.9,"Same AI, different directions",25.4);}break;
case 4:{desk(indigo);head("What if the tool is a camera?");camera(305,408,.72,0,0);if(T>30.33){enter(975,408,30.36);camera(0,0,.72,0,0);end();}if(T>32.57)reveal("Same phone",640,577,395,32.57,mint);}break;
case 5:{desk(teal,1);head("One subject");push(640,395,.85+.33*e(36,4));lunch();end();band("A sandwich",39.42);}break;
case 6:{desk(brick,1);head("One quick tap");camera(632,411,.96,1,42.92);cursor(987-92*e(41.5,1.34),526-107*e(41.5,1.34));reveal("BLURRY",382,556,300,47,peach);}break;
case 7:{desk(ocean);head("Take a few seconds");camera(640,350,.91,2,57.8);chips({"Light","Frame","Steady"},{53.5,54.5,56.1},562);}break;
case 8:{desk(indigo);head("Which photo would you use?");camera(333,361,.84,1,42.92);camera(944,361,.84,2,57.8);chips({"Rushed","Deliberate"},{59.4,60.3},557);tag("=",640,355,43);}break;
case 9:{chat("Give AI a clear goal","Help me study.","What do you need to practice?",t,66.8,"Quiz me on mitosis, one question at a time.",68.65,teal);}break;
case 10:{slide("Read the","response.","Check the facts",75.55);paper(925,365,"Study notes",{"Key terms","Stages of mitosis","Textbook check"},{72,73.6,76.45},511);for(int j=0;j<3;j++){double a=74.3+1.53*j;if(T>a){enter(724-3*j,335+72*j,a);tick(0,0,.82,ink);end();}}}break;
case 11:{listT("Work With AI",{"Where could AI help most in my work?","How do I get great answers?","How can I make those answers even better?"},{83.35,87.1,89.95},pine);if(T<83.34)tiles(640,408,.91,t);}break;
case 12:{ending("Don’t just use AI.","Work with it.","It multiplies your thinking.",95.85);}break;
}}
