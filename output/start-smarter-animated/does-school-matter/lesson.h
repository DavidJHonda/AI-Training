// A product launch, worked through twice.
vector<double> starts={0,4.33,9.49,14.47,18.19,23.74,31.54,36.51,39.81,49.29,56.39,71.84,78.63,83.93,91.22,98.27,102.37,107.32,112.22,119.04,123.71,127.09,132.07,136.88,153.13,158.81,164.98,169.78,175.27,182.44,185.81,188.9,197.26,200.42};
vector<double> wipes={14.47,31.54,78.63,98.27,119.04,158.81,185.81,200.42};
void bottle(double x,double y,double s,double a,C c=mint){
 push(x,y,s,a);rr(47,-138,68,73,30,cream,ink,8);rr(47,-138,40,47,18,ink);
 rr(0,-91,101,85,13,c,ink,6);rr(0,31,166,261,39,c,ink,8);
 rr(0,-134,119,51,13,lav,ink,7);for(int j=-4;j<=4;j++)line(j*11,-144,j*11,-127,ink,3);
 line(-59,-57,-59,116,white,8);rr(0,48,158,128,5,blue,ink);
 path(-51,28);Q(-28,2,0,28);Q(28,54,51,28);stroke(mint,10);txt("REFILL",0,77,36,white,COND,134);
 end();
}
void cap(double x,double y,double s,double a){
 push(x,y,s,a);rr(0,30,217,118,24,blue,ink,6);path(-178,-24);L(0,-103);L(178,-24);L(0,55);paint(lav,ink,8);dot(0,-31,11,butter,ink,4);line(0,-31,137,6,ink,6);line(137,6,137,85,butter,8);rr(137,92,28,47,11,butter,ink);end();
}
void computer(double x,double y,double s,int j,double t){
 push(x,y,s);rr(0,0,355,245,18,lav,ink,7);rr(0,0,314,208,5,white,ink,5);rr(0,125,422,32,10,cream,ink,6);rr(0,118,78,12,3,ink);
 if(T<36){cog(0,-3,.89,butter,36*T+30*j);txt("AI",0,0,25,ink,HEAVY);}
 else{txt("Launch plan",0,-58,37,grape,HEAVY);for(int i=0;i<4;i++){double p=e(t+.42*i,.55);line(-116,-6+26*i,-116+(i==3?149:224)*p,-6+26*i,ink,7);}}end();
}
void team(int k,double t){
 bg(grape,2);rect(0,500,1280,220,0xce7b4a);line(0,500,1280,500,ink,8);
 for(int j=0;j<2;j++){
  if(j==0&&T<23.74)continue;double x=j?925:323;
  push(x,354,pop(j?14.68:23.74));
  face(-88,-53,1.22,j?lav:mint,j?ink:0x653530,j?peach:0xcd8554);
  if(T>17.85)computer(75,98,pop(17.85)*.83,j,40.26+j*.21);
  tag(j?"YOU":"COWORKER",-134,235,27,j?butter:lav);end();
 }
 if(k==3){lead("Fast forward","a few years.",344,348,575,68);}
 if(k==4){for(int i=0;i<3;i++)lineUp(334,234+131*i,459,18.37+i*1.54,vector<string>{"Code","Drafts","Plans"}[i],i+1,accents[i]);}
 if(k==5)head(T<27.19?"Two coworkers":"Same job. Same AI.",146,50);
 if(k==7)head("Similar prompts",145,51);
 if(k==8){head("Similar plans",145,51);if(T>42.8)reveal("Same starting point",624,601,448,42.87,mint,0,35);}
}
void two(double t,int n){
 bg(n==0?blue:n==1?sea:grape,1);head(vector<string>{"Sales projections","Customer email","Market research"}[n],152,58);
 for(int j=0;j<2;j++){
  double x=345+590*j;label(x,399,533,333,19,j?cream:white);
  tag(j?"YOU":"COWORKER",x,232,24,j?butter:lav,j?2:-2);
 }
}
void price(bool revise){
 two(49,0);double p=e(58.9,1.54);
 for(int j=0;j<2;j++){push(345+j*590,397);
 if(!j||!revise){bottle(-122,0,.58,-7);txt("Price",70,-71,34,ink,BOLD);txt("$10",70,-2,76,blue,HEAVY);
 if(!j&&T>53.28)reveal("Accepted",59,91,230,53.28,mint,-3,29);}
 else{txt("Cost per bottle    $6",0,-78,36,ink,HEAVY);line(-204,-38,204,-38,ink,3);
 txt("$10 − $6 = $4",0,1,43,ink,MONO);
 if(T>58.57){rr(0,82,428*p+1,71,11,mint);txt("$11 − $6 = $5",0,82,43,ink,MONO);}}
 end();}
 if(T>56.34)txt("Example profit per bottle at the same cost",640,609,31,white,BOLD);
}
void mail(bool edit){
 two(72,1);
 for(int j=0;j<2;j++){push(345+590*j,395);txt("Subject",0,-87,27,grape,MONO);
 if(!j||!edit){txt("Announcing our",0,-15,42,ink,BOOK);txt("new bottle",0,42,42,ink,BOOK);if(T>74.75)tag("AS WRITTEN",0,124,23,lav);}
 else{txt(type("Refill between",78.74,.93),0,-21,43,ink,HEAVY);txt(type("classes.",79.67,.73),0,42,46,blue,HEAVY);
 line(-119,82,-119+238*e(80.55,.53),82,coral,7);pencil(129+91*e(80.1,.85),58,.65,22);}
 end();}if(edit)reveal("Lead with the benefit.",639,614,530,81.26,mint,-1,34);
}
void research(bool revise){
 two(84,2);for(int j=0;j<2;j++){push(345+590*j,387);
 if(!j||!revise){page(-118,-4,.94,cream,-5);txt("Target",75,-44,36,ink,HEAVY);txt("Everyone",67,11,42,grape,HEAVY);
 if(!j&&T>87.26)tag("UNCHECKED",49,97,24,peach);}
 else{for(int i=0;i<2;i++){double p=pop(91.36+1.32*i);if(p){push(-111+i*222,-10,p);page(0,-25,.84,white,i*8-4);txt(i?"Orders":"Survey",0,76,30,ink,HEAVY);end();}}
 glass(-117+239*e(93.1,1.86),-33,.62);}
 end();}
 if(revise)reveal("A group to test first? School teams.",650,614,865,95.37,butter,0,36);
}
void practice(int j,double t){
 bg(j==0?sea:j==1?blue:grape,2);
 string subjects[]={"English","Math","Research"};string verbs[]={"Make a point.","Check the math.","Weigh evidence."};
 title(subjects[j],342,259,79,white,HEAVY,525);
 if(T>t+.6){enter(330,371,t+.6,-3);txt(verbs[j],0,0,53,butter,SERIF,543);end();}
 if(!j){notebook(909,386,466,403);for(int k=0;k<3;k++){double p=pop(t+.55+k*.82);if(p>0){push(910,316+88*k,p);rr(0,0,367,68,8,accents[k]);txt(vector<string>{"Claim","Evidence","Reasoning"}[k],0,0,33,ink,HEAVY);end();}}}
 if(j==1){window(903,377,543,331,"Profit per bottle");txt("$11 − $6",908,363,60,ink,MONO);if(T>133.89)reveal("$5",910,462,201,133.95,mint,-2,44);}
 if(j==2){page(815,328,1.32,cream,-8);page(1019,363,1.32,white,6);glass(791+203*e(137.7,2.7),361,1.06);}
 if(T>t+2.47)reveal(vector<string>{"A clearer email","A better price","A specific audience"}[j],337,507,517,t+2.47,mint,-1,36);
}
void draw(int k,double t){
 if(k==0||k==1){bg(sea,2);cap(931,344,1.29,-9+9*e(1.3,2.5));lead("Does school","still matter?",322,336,550,74);
 if(k==1){window(931,438,561,235,"AI chat");txt(type("Here is your answer.",5.21,1.45),933,469,39,ink,HEAVY,493);reveal("IN SECONDS",912,578,314,7.07,butter,-3,31);}}
 else if(k==2){bg(dark,2);head("Years of classes?",218,75);for(int j=0;j<4;j++){double p=pop(9.54+j*.56);if(p>0)bound(283+235*j,401,.78*p,accents[j],vector<string>{"Math","English","Science","History"}[j],-6+j*4);}reveal("Let’s test it.",641,579,426,13.03,butter);}
 else if(k<=5||k==7||k==8)team(k,t);
 else if(k==6){bg(blue,1);tag("THE ASSIGNMENT",343,209,31,mint);lead("Plan a","product launch.",358,378,602,75);bottle(941,381,1.28,-13+21*e(t,3.45));}
 else if(k<=10)price(k==10);
 else if(k<=12)mail(k==12);
 else if(k<=14)research(k==14);
 else if(k==15)wipeText("The tool may be the same.","What you bring to it is yours.",t);
 else if(k==16||k==17){bg(sea,2);head(k==16?"Similar answers. Different work.":"Was it a better prompt?",161,57);
 for(int j=0;j<2;j++){push(354+j*571,395,1,j?3:-3);label(0,0,452,329,14,white);txt(j?"You":"Coworker",0,-108,35,ink,HEAVY);
 for(int m=0;m<3;m++){bool changed=j&&T>104.34+m*.53;string a[]={"$10","New bottle","Everyone"},b[]={"$11","Refill between classes","School teams"};rr(0,-34+68*m,402,56,7,changed?mint:cream);txt(changed?b[m]:a[m],0,-34+68*m,29,ink,BOLD,381);}end();}
 if(k==17)reveal("Look closer.",640,600,359,110.21,butter,-2,37);
 }else if(k==18){bg(grape,1);lead("Knowing what","to question",330,338,571,66);lineUp(914,231,551,112.4,"Which details?",1);lineUp(914,369,551,114.94,"What’s missing?",2,mint);lineUp(914,507,551,116.17,"What needs checking?",3,lav);}
 else if(k==19||k==20){bg(blue,2);lead(k==19?"Where did":"Years of",k==19?"that come from?":"practice.",327,355,540,73);for(int j=0;j<4;j++){double p=pop(119.62+j*1.17);if(p>0){push(921,502-88*j,p,-4+j*2);label(0,0,437,83,9,accents[j]);txt(vector<string>{"Math","English","Science","History"}[j],0,0,39,ink,HEAVY);end();}}}
 else if(k<=23)practice(k-21,t);
 else if(k==24){bg(sea,2);head("What school helps you build",161,62);
 for(int j=0;j<2;j++){if(T<153.48+1.42*j)continue;enter(353+574*j,403,153.48+1.42*j,j?3:-3);label(0,0,493,333,19,cream);if(!j)bound(0,-29,.72,mint,"Ideas",-7);else{cog(-31,-36,.82,butter,30*T);pencil(60,45,1.02);}txt(j?"Skills":"Knowledge",0,111,43,ink,HEAVY);end();}}
 else if(k==25||k==26){bg(grape,1);lead("Knowledge","Go deep.",316,344,526,74);for(int j=0;j<3;j++){double p=pop(159.26+1.33*j);if(p)bound(783+133*j,375,p,accents[j],vector<string>{"Read","Try","Teach"}[j],j*12-12);}
 if(k==26){face(951,425,1.16,lav,ink,peach);reveal("Who would you ask?",850,592,556,165.41,butter);}}
 else if(k==27||k==28){bg(blue,2);lead(k==27?"Skills":"Think",k==27?"Work together.":"critically.",314,351,558,67);string a[]={"Write","Build","Collaborate","Question claims","Weigh evidence","Decide"};double r[]={171.22,172.97,173.8,175.45,178.85,180.89};
 for(int j=0;j<3;j++){int i=j+3*(k==28);lineUp(916,241+127*j,544,r[i],a[i],j+1,accents[j],37);}}
 else if(k==29){wipeText("School helps you build","what you bring to the work.",t);}
 else if(k==30||k==31||k==32){bg(sea,2);lead(k==30?"Find your":k==31?"Tools":"Stay smarter",k==30?"subject.":k==31?"change.":"than the tool.",324,321,555,74);
 if(k==31){for(int j=0;j<3;j++){double p=pop(188.99+j*1.16);if(p)cog(802+j*112,346+66*(j%2),p*.91,accents[j],(j%2?-32:32)*T);}reveal("Your skills stay with you.",645,569,780,193.23,butter);}
 else{bottle(918,370,1.08,-6);cap(917,216,.71,-2);}}
 else{bg(blue,1);title("The opportunity to learn",640,206,64,cream);title("is already in front of you.",640,309,64,white,SERIF);reveal("Choose something you want to get better at.",640,458,1126,203.61,butter,-1,44);if(T>206)title("Start there.",641,586,64,mint,HEAVY);}
}
