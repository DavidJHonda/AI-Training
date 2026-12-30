vector<double> transitions={28.34,61.76,137.12};
bool revise(int k,double t){
 if(T<8.19){desk(teal,1);music1(2);thought({"Will my hype playlist","on Spotify help me","study for chemistry","or will it distract me?"},356,378,53,628);return true;}
 if(T<25.66){
 desk(indigo);
 if(T<10.5){slip({"Great question!"},640,377,652,mint);return true;}
 // The offer is part of the reply. Make room as each sentence arrives.
 double p=e(18.7,.4),r=e(22.54,.45);
 head("Would you trust this answer?",181-29*p-24*r,54);
 slip({"A 2022 Stanford study of 1,200 high school","students found that familiar instrumental","music improved recall by 18%."},640,408-80*p-41*r,1140,white,45);
 if(p>0){push();alpha(p);slip({"Researchers recommend keeping the volume below 60 decibels."},640,536-73*r,1138,mint,38);end();}
 if(r>0){push();alpha(r);slip({"Want me to help you build a study playlist?"},640,599,1073,butter,44);end();}
 return true;}
 if(T<28.34){desk(brick);page(640,390,1.68,cream,-5);stamp("NO SUCH STUDY",640,383,25.69,russet,1.22);return true;}
 if(k==5){desk(pine);head("Why is this answer so easy to trust?",183,55);
 double p=e(36.3);for(int j=0;j<4;j++){double u=vector<double>{28.9,33.3,36.3,40}[j];if(T<u)continue;
 enter(364+548*(j%2),415-p*74+j/2*150,u,j%2?1:-1);
 tile(0,0,Words{"Stanford","1,200 students","18% better recall","Below 60 dB"}[j],502,accents[j],118,46);end();}return true;}
 if(k==6){desk(ocean);head("Can you open the paper?",191);
 slip({"Stanford    music    recall    2022"},640,361,1031,white,48,0,MONO);
 cursor(1076-152*e(45,1.1),395,.85);band("No matching paper found",46.12,peach,520);return true;}
 if(k==7){desk(indigo,1);thought({"A hallucination is a factual"},640,274,65,1150);
 thought({"claim AI makes up that","sounds true but isn’t."},640,423,65,1150,butter,SERIF);return true;}
 if(T>=74.18&&T<78.7){
 desk(indigo);thought({"Why does AI","hallucinate?"},640,339,83,1110);
 if(T>=76.68)band("Three reasons",76.68,mint,536);return true;}
 if(k==10){desk(pine);paper(637,364,"The shape of a research finding",{"A study of …","Researchers found …","The results suggest …"},{67.35,68.66,70.05},906,43,-1);return true;}
 if(k==19){slide("Check every","sentence?","That’s a lot of work",128.45);scrolls(911,372,1.08,128.45);return true;}
 if(k==12||k==13){point(1,"Training data",indigo);scrolls(640,409-58*e(82.1),.85,78.7);chips({"Mistakes","Jokes","Lies"},{82.14,83.54,84.19},553);return true;}
 if(k==14&&T<95.54){
 point(2,"Predicting the next token",grape);
 // The predicted number completes a plausible sentence without evidence.
 double y=392-50*e(89.82,.52);
 slip({"Music improved recall by"},490,y,791,white,53);
 line(926,y+49,1155,y+49,cream,5);
 if(T>=89.39){enter(1041,y-6,89.39,-3);tile(0,0,"18%",204,butter,110,67);end();}
 if(T>=90.07){enter(640,540,90.07);title("No study backs that up.",0,0,53,mint,HEAVY);end();}
 return true;}
 if(T>=95.54&&T<103.97){
 point(3,"Trying to be helpful");slip({"Can you give me a study?"},722,320,878,white);
 if(T>98.28&&T<102.08){enter(530,487,98.28);slip({"A 2022 study found…"},0,0,769,mint);end();}
 if(T>=102.08){enter(530,487,102.08);slip({"I don’t know."},0,0,769,butter);end();}return true;}
 if(T>=103.97&&T<128.34){
 desk(indigo,1);thought({"Probable does not","equal true."},640,380,83,1104);return true;}
 if(T>=137.12&&T<139.99){desk(grape,1);thought({"How do you check","for hallucinations?"},640,376,76,1120);return true;}
 if(T>=139.99&&T<161.11){
 int n=T<145.47?1:T<152.1?2:3;point(n,Words{"Identify the claim","Ask for the source","Verify the fact"}[n-1],ocean);
 if(n==1){
 slip({"“Music improved recall by 18%.”"},640,408,1032,cream,56);
 ring(995,408,83,49,141.85,russet);}
 if(T<154.44&&n!=1){
 double p=e(150.03,.57);
 slip({"Can you give me a link to the original","Stanford study that found an 18%","improvement in recall?"},640,408-81*p,1107,white,48);
 if(p>0){push();alpha(p);label(640,557,784,104,17,mint);
 txt("Music and memory",640,550,44,ink,BOLD);
 line(434,581,846,581,ink,3);end();}
 if(T>151.26)cursor(1026-224*e(151.26,2.63),627-59*e(151.26,2.63),.88-.17*beat(154.07,.36));}
 if(n==3&&T>=154.44){
 // A real page on the same topic can still fail to support the claim.
 double p=e(155.32,.42);
 label(640,423,1076,368,17,white);
 txt("Music and memory",640,301,49,ink,HEAVY);
 line(153,351,1127,351,ink,4);
 copyLines({"This article explores why familiar songs","can bring back personal memories."},640,436,43,941,ink,BOLD);
 if(p>0){
  push();alpha(p);label(640,589,698,102,15,butter);
  txt("Find",409,589,38,ink,HEAVY);
  rr(581,589,144,64,6,white,ink,3);
  if(T>=156.03)txt("18%",581,589,39,ink,MONO);
  if(T>=156.73)txt("0 matches",815,589,39,russet,HEAVY);
  end();}
 }
 return true;}
 if(T>=161.11&&T<171.09){
 desk(pine);
 if(T<164.56){
  thought({"Does the article report","an 18% improvement?"},640,330,64,1130);
  if(T>161.7)band("It’s about personal memories.",161.7,butter,533);
 }else{
  slip({"“Music improved recall by 18%.”"},640,315,1094,white,58,-1);
  stamp("UNVERIFIED",640,442,164.69,russet,1.33);
  if(T>166.87){enter(640,590,166.87);title("Don’t use it as a fact.",0,0,52,cream,HEAVY);end();}
 }
 return true;}
 if(k==27){closeScene({"Hallucinations sound like","every other AI answer."},{"When something doesn’t add up,","trace the claim to its source."},174.61);return true;}
 return false;}
