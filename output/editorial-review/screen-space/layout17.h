bool edited(int k,double t){
 if(k<2){
  desk(k?pine:indigo,1);
  balloon(640,251,k?635:1090,k?"What is 8 + 7?":"Find the slope of y = 3x² at x = 2.",blue,k?68:57);
  double u=k?6.63:1.82;
  if(T<u){for(int j=0;j<3;j++)dot(603+j*37,418,9+2*sin(T*7-j),white);return true;}
  if(!k){enter(640-73*e(3,.36),420,u);balloon(0,0,795,"6x at x = 2 gives 12.",mint,60);end();
   if(T>3.3){enter(1051,420,3.3,-9);dot(0,0,43,butter,ink,5);tick(0,0,1.42,ink);end();}
  }else{
   enter(640-285*e(7.84,.44),419,u);balloon(0,0,325,"14",mint,76);end();
   strike(640-285*e(7.84,.44),419,143,7.92,russet);
   if(T>8.26){enter(858,419,8.26,-2);tile(0,0,"8 + 7 = 15",545,butter,127,74);end();}
  }return true;
 }
 if(k==5){
  desk(ocean);motor(367,391,.95,t);dial(908,347,145,.42+.48*e(28,3));
  // The hood lifts around its hinge to expose the moving gears.
  double p=e(26.22,1.26);
  push(365,145-135*p,1,0,1-.88*p);
  rr(0,226,562,452,58,brick,ink,7);rr(0,225,488,399,41,coral,ink,4);
  for(int j=0;j<4;j++)line(-105,105+j*28,105,105+j*28,ink,10);
  line(-73,368,73,368,cream,15);end();
  stamp("CHECK ENGINE",900,536,30.9,russet,.84);return true;
 }
 if(k>=6&&k<=9){
  desk(indigo,2);
  double p=e(38.5,1.2);
  namePrompt(265-p*91+80*e(50.1,.43));
  if(T<38.6){dogFace(640,494,1.29,-8+9*e(35,1.5));}
  if(T>=38.6&&T<50.12){
   Words terms={"Tokens","Numbers","Context","Prediction"};
   int count=4;
   for(int j=0;j<count;j++){
    double a=39.04+j*1.74,x=198+j*294;
    if(T<a)continue;
    enter(x,337,a);
    cog(0,0,1.3,accents[j],(T-a)*(j%2?22:-22));
    word(terms[j],0,129,42,white,HEAVY,274);end();
   }
  }
  if(T>=49.26&&T<50.12){
   double z=e(49.26,.68);
   for(int j=0;j<4;j++){double x=198+j*294;line(x,515,x+(640-x)*z,515+z*34,cream,4);}
   }
  if(T>=50.12){enter(533,417,50.12);balloon(0,0,903,"You could name him Spot.",mint,60);end();
   dogFace(1105,417,1.0,-8+8*e(52,.9));}return true;
 }
 if(k==10){
  desk(teal);head("Three questions",357-225*e(57.91,.59),74-16*e(57.91,.59));
  Words a={"Where does AI get all that knowledge?","How does AI seem to understand what I ask?","How does AI come up with its answers?"};
  for(int j=0;j<3;j++){
   double u=vector<double>{58.5,60.77,63.88}[j];
   if(T<u)continue;
   double y=287+j*99;dot(102,y,32,accents[j],ink,4);word(to_string(j+1),102,y,36,ink);
   plain(a[j],163,y,47,cream,BOLD,1059);
  }return true;}
 return false;
}
