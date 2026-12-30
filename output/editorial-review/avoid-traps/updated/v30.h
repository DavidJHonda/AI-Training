vector<double> transitions={31.41,76.77,150.08};
void ruleLeaf(double x,double y,bool tour,bool marked,double start){
 push(x,y,1,tour?1.7:-1.7);
 for(int j=3;j>=0;j--)rr(0,5*j,546,304,10,j?cream:white,ink,3);
 C tab=tour?mint:peach;rr(164,-142,172,50,6,tab,ink,3);txt(tour?"p. 184":"p. 42",164,-142,29,ink,MONO);
 txt(tour?"Tournaments":"Regular season",0,-75,44,ink,BOOK,500);line(-229,-34,229,-34,ink,3);
 if(marked){double v=e(start,.48);rect(-148,52,v*296,55,tab);}
 copyLines({"A player fouls out",tour?"after six fouls.":"after five fouls."},0,51,42,470,ink,BOOK,1.31);end();}
bool revise(int k,double t){
 if(k==3){desk(indigo);double p=e(18.85,.48);slip({"How many fouls until I’m out of the game?"},640,372-p*93,1125,white,47);
 if(T>18.85){enter(640,475,18.85);slip({"Five fouls and you foul out."},0,0,841,mint,49,-2);end();}return true;}
 if(T>=31.41&&T<50.3){
 desk(pine);head(T<43.32?"Which rule applies to your game?":"Right rule, wrong game",159,55);
 double p=e(35.68,.84);ruleLeaf(640-290*p,402,false,T<43.32,32.54);
 if(p>0){push(0,60*(1-p));alpha(p);ruleLeaf(929,402,true,true,41.03);end();}
 if(T>=44.4){push();alpha(e(44.4,.52));line(178,482,514,482,russet,7);tick(1136,478,1.4,teal);end();}
 return true;}
 if(k==8){desk(indigo,1);head("Document Trap",210);thought({"Assuming an uploaded document","is a fully understood document."},640,425,58,1125,butter,SERIF);return true;}
 if(k==12){desk(ocean);head("Which passage might AI use?",165,52);double p=e(72.65,1.6);
 tile(322,334,"Regular season",460,peach);tile(322,477,"Tournaments",460,mint);
 label(939,402,477,292,20,white);txt("Context window",939,318,41,ink,HEAVY);
 if(p>0){push();alpha(p);tile(322+616*p,334+116*p-113*sin(pi*p),"Regular season",411,peach);end();}return true;}
 if(k==13||k==14){desk(teal);head("What was missing?",179);slip({"How many fouls until I’m out of the game?"},640,383-55*e(81.9),1120,white,47);
 if(T>81.9){enter(640,515,81.9);tag("Tournament",0,0,55,butter);end();}return true;}
 if(T>=92.9&&T<108.92){
 desk(teal);double p=e(100.31,.69);double y=367-172*p;
 slip({"In tournament games, how many fouls are allowed?",T>=97.75?"Quote the rule and any exceptions.":""},640,y,1181,white,43);
 double x=640-tw("In tournament games, how many fouls are allowed?",43)/2;
 if(T>=95.2)line(x+48,y+1,x+48+253*e(95.2,.54),y+1,teal,5);
 if(p>0){push(0,44*(1-p));alpha(p);ruleLeaf(350,467,false,false,0);ruleLeaf(929,467,true,true,104.46);end();}
 return true;}
 if(T>=108.92&&T<117.4){
  desk(indigo,1);
  // A single title introduces the tips without repeating their four headings.
  push(640,372,1+.032*e(108.92,8.4),-1.5);
  title("Four tips for working",0,-68,78,cream,HEAVY,1136);
  title("with long documents",0,59,89,butter,SERIF,1136);end();return true;}
 if(k==19){point(1,"Name the section",pine);bookT(330,421,.94,"Rules",butter,-5);
 slip({"Tournament games"},860,412,640,mint,50,-1);return true;}
 if(k==20){say(2,"Ask one thing",{"How many fouls are allowed","in tournament games?"},indigo);return true;}
 if(k==21){point(3,"Share what matters",ocean);ruleLeaf(354,407,true,true,129.7);arrow(663,416,139,0,butter,9);
 folder(1021,430,.85,"Upload",130,mint);return true;}
 if(k==22||k==23){point(4,"Ask for the quote",teal);
 ruleLeaf(353,406,true,true,141.7);
 if(T>138.17){enter(930,407,138.17);duo("AI’s quote",{"“A player fouls out","after six fouls.”"},0,0,cream,548,42);end();}
 if(T>141.63){line(786,512,786+290*e(141.63),512,teal,6);if(T>142.34)tick(1148,511,1.24,teal);}return true;}
 // Keep the same three documents on screen through the final example.
 if(T>=150.08&&T<165.83){
  desk(pine);head("Beyond basketball",155,55);
  if(T<153.38)ball(640,413,1.06,37*T);
  double lift=e(159.8,.7);
  for(int j=0;j<3;j++){
   const double start=vector<double>{153.38,157.35,159.0}[j];
   if(T<start)continue;
   enter(261+j*379,409-51*lift,start);
   bookT(0,0,.91,Words{"Lease","Contract","Aid letter"}[j],accents[j],5*j-5);end();
  }
  if(T>=160.36)band("One condition can change the answer",160.36,butter,606);
  return true;}
 if(k==26){closeScene({"Uploaded doesn’t mean","fully read."},{"Check the original before","you rely on the answer."},168.85);return true;}
 return false;}
