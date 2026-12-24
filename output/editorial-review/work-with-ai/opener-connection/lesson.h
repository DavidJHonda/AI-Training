// Two triangular halves of a sliced sandwich, with cut faces turned toward the camera.
void wedge(double x,double y,double s,double angle){
 push(x,y,s,angle);
 auto layer=[](double y,C top,C side,double h){
   path(-119,y);L(18,y-52);L(115,y);L(115,y+h);L(-119,y+h);paint(side,ink,4);
   path(-119,y);L(18,y-52);L(115,y);L(6,y+33);paint(top,ink,4);
   path(-119,y);L(6,y+33);L(115,y);L(115,y+h);L(6,y+h+33);L(-119,y+h);paint(side,ink,4);
   line(6,y+33,6,y+h+33,ink,3);
 };
 layer(36,cream,0xca7a37,21);
 layer(21,coral,0xcb3c2c,12);
 layer(7,0xffaaa3,0xf68676,14);
 path(-126,-2);L(-84,18);L(-61,13);L(-10,40);L(27,33);L(52,18);L(87,23);L(122,-2);L(85,-30);L(-60,-26);paint(0x6da943,ink,4);
 layer(-25,0xe19c49,0xbd6930,22);
 path(-104,-25);L(17,-70);L(102,-25);L(6,1);paint(0xffe7b7);
 for(int i=0;i<3;i++)line(-57+41*i,-34-9*i,-20+41*i,-15-9*i,0xd4954f,5);
 line(5,-30,5,-100,ink,6);dot(5,-86,14,0x769541,ink,4);dot(9,-90,5,0xc5da70);end();
}
void lunch(){
 oval(0,67,220,62,cream,ink,5);oval(0,60,192,44,sky,ink,3);
 wedge(66,-12,.90,8);wedge(-62,16,.98,-6);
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

vector<double> starts={0,6.4,14.5,19,28.28,35.65,41,50.2,59.4,64.8,71.87,80,93.74},wipes={28.28,50.2,80};
void draw(int k,double t){switch(k){
case 0:{slide("You’ve met","the tool.","Now what?",3.7);monitor(924,353,1.03,"AI","Ask anything…",1.1);cursor(1101-155*e(2,3),489-87*e(2,3));}break;
case 1:{chat("Working with AI","Help me plan a study session.","What are you studying?",t,9,"Who shapes the result?",12.2);}break;
case 2:{desk(pine);head("Can the tool guarantee the result?",166,53);motor(640,359,.64,t);band("Your decisions matter",17.5);}break;
case 3:{pairT("Same tool. Different results.","Student A",{"Help me study."},"Student B",{"Quiz me on cell division.","One question at a time."},19,21.9,"Same AI, different directions",25.4);}break;
case 4:{desk(indigo);head("What if the tool is a camera?");camera(305,408,.72,0,0);if(T>30.33){enter(975,408,30.36);camera(0,0,.72,0,0);end();}if(T>32.57)reveal("Same phone",640,577,395,32.57,mint);}break;
case 5:{desk(teal,1);head("Same subject");push(640,395,.85+.33*e(36,4));lunch();end();}break;
case 6:{desk(brick,1);head("One quick tap");camera(632,411,.96,1,42.92);cursor(987-92*e(41.5,1.34),526-107*e(41.5,1.34));reveal("BLURRY",382,556,300,47,peach);}break;
case 7:{desk(ocean);head("Take a few seconds");camera(640,350,.91,2,57.8);chips({"Light","Frame","Steady"},{53.5,54.5,56.1},562);}break;
case 8:{desk(indigo);head("Which photo would you use?");camera(333,361,.84,1,42.92);camera(944,361,.84,2,57.8);chips({"Rushed","Deliberate"},{59.4,60.3},557);}break;
case 9:{
   desk(indigo);
   double progress=e(64.8,.22);
   push(0,10*(1-progress));alpha(progress);
   head("What changed was how they used it.",161,53);end();
   camera(333,361,.84,1,42.92);camera(944,361,.84,2,57.8);
   chips({"Rushed","Deliberate"},{59.4,60.3},557);
 }break;
case 10:{
  double u=e(73.66,.38),v=e(74.07,.37);
  desk(indigo);
  if(T<75.64){
  push(640,325+24*(1-u),1,-2);alpha(u);
  title("It works the same",0,0,87,cream,HEAVY,1140);end();
  push(640,446+18*(1-v),1,-2);alpha(v);
  title("with AI.",0,0,113,butter,SERIF,951);
  line(-188,79,-188+393*e(74.67,.38),71,mint,7);end();
  }else{
   double first=e(75.64,.27),second=e(77.57,.27);
   double lift=e(77.28,.34);
   for(int j=0;j<2;j++){
    double progress=j?second:first;
    if(progress<=0)continue;
    double y=j?469:389-83*lift;
    push(640,y+22*(1-progress));alpha(progress);
    dot(-424,4,52,ink);dot(-428,0,51,j?mint:butter,ink,4);
    txt(j?"2":"1",-428,0,55,ink,HEAVY);
    title(j?"Check the answer":"Give it a clear goal",77,0,74,cream,HEAVY,812);
    end();
   }
  }
 }break;
case 11:{listT("Work With AI",{"Where could AI help the most in my work?","How do I get great answers from AI?","What can I do to make those answers even better?"},{83.35,87.1,89.95},pine);if(T<83.34)tiles(640,408,.91,t);}break;
case 12:{ending("Don’t just use AI.","Work with it.","It doesn’t replace your thinking. It multiplies it.",95.85);}break;
}}
