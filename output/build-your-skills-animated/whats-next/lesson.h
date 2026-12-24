
void courtball(double x,double y,double s,double a){push(x,y,s,a);dot(0,0,112,0xed703a,ink,8);line(0,-109,0,109,ink,6);line(-109,0,109,0,ink,6);for(int i:{-1,1}){path(i*80,-79);Q(i*12,0,i*80,79);stroke(ink,7);}end();}
void practice(double t){
 desk(indigo);title("You started a team",388,164,59,cream,HEAVY,680);rect(0,557,1280,95,0xd9894d);line(0,557,1280,557,cream,6);
 rr(1094,349,21,415,9,sky,ink);rr(1062,215,47,204,6,cream,ink);
 for(int i=0;i<6;i++){line(858+i*28,255,905+i*18,382,cream,3);line(866+i*28,255,888+i*18,382,cream,3);}
 rr(947,256,195,18,6,coral,ink);double u=e(5.39,2.19),v=e(7.58,1.69);double x=207+178*e(0,5.4)+562*u;double y=492-147*abs(sin(3.5*T))*(1-e(4.4,1))+u*(-321)-4*92*u*(1-u)+v*322;courtball(x,y,.54,T*100);if(T>7.82)reveal("Practice pays off",461,375,525,7.87,mint);}
void job(int i,double t){
 desk(vector<C>{ocean,indigo,teal}[i]);head(Words{"Teacher","Electrician","Graphic designer"}[i],153,57);
 double u=vector<double>{51.62,68.71,84.39}[i];
 if(!i){bookT(288,366,.85,"Lesson",butter,-5);}
 if(i==1){bookT(288,366,.86,"Manual",sky,-6);if(T>65)glass(231+85*e(65,2.9),397,.63);}
 if(i==2){for(int j=0;j<4;j++){push(241,438,1,-37+j*22*e(t+.2,2.77));label(0,-84,115,271,13,accents[j]);dot(0,11,12,ink);end();}}
 card(838,296,676,171,"AI can help",vector<Words>{{"Draft lessons and practice activities"},{"Review manuals and suggest causes"},{"Draft layouts and color options"}}[i],t+.37,cream,0);
 if(T>=u){enter(836,504,u);label(0,0,675,201,17,mint);txt("Human responsibility",0,-57,36,ink,HEAVY);writeIn(vector<string>{"Know and motivate students","Work safely and diagnose on site","Define the purpose and audience"}[i],0,1,34,622,u+.63);writeIn(vector<string>{"Adapt lessons and build community","Adapt tools to the situation","Choose and direct the final design"}[i],0,57,34,627,vector<double>{57.7,74.16,88.81}[i]);end();}
 if(!i&&T>54.94)reveal("Your students",275,561,384,55.11,butter,0,35);
 if(i==1&&T>69.02)reveal("Safety first",284,567,356,69.11,peach,0,38);
 if(i==2&&T>85.45)reveal("Your taste",286,558,332,85.54,cream);
}

vector<double> starts={0,9.3,16.05,24.86,28.35,35.15,44.92,62.2,77.29,92.62,100.62,105.25,114.09,126.8,140.54,152.44,164.72,173.17},wipes={16.05,44.92,92.62,114.09,140.54,164.72};
void draw(int k,double t){switch(k){
case 0:{practice(t);}break;
case 1:{desk(pine);head("What’s next?");courtball(642,340,1.04,15*T);chips({"Join a league?","Practice forever?"},{12.61,14.11},545);}break;
case 2:{slide("You know the","fundamentals.","You’ve practiced.",20.65);motor(933,364,1.06,t);}break;
case 3:{desk(grape);head("Where will you use those skills?");tiles(642,400,.97,t);}break;
case 4:{slide("What about","my career?","Look closer",33.81,brick);folder(934,367,1.03,"One job",29.51);}break;
case 5:{desk(teal);head("A job is a collection of tasks",157,55);for(int j=0;j<3;j++){double p=e(37+j*.57,1.52);push(640+(j-1)*370*p,369-41*sin(pi*p),1,(j-1)*6*p);label(0,0,288,219,15,accents[j]);txt(p<.3?"One job":"Task "+to_string(j+1),0,0,50,ink,HEAVY);end();}band("AI affects each one differently",41.63);}break;
case 6:{job(0,t);}break;
case 7:{job(1,t);}break;
case 8:{job(2,t);}break;
case 9:{slide("What travels","with you?","Human judgment",95.02,teal);folder(936,367,.97,"Skills",94);}break;
case 10:{desk(indigo);head("Four moves you can make now");tiles(640,398,.97,t);}break;
case 11:{pairT("There’s no need to decide today","Have a career in mind?",{"Learn how it works."},"Still exploring?",{"Try something small."},105.37,110.86,"Start where you are",112.06,teal);}break;
case 12:{desk(ocean);head("1. Talk to someone in the field",164,55);beam(316,395,.77,t);paper(876,421,"Ask about…",{"A typical week","What’s changing","Common misconceptions"},{118.96,121.27,123.4},616);}break;
case 13:{slide("2. Build","real depth.","Learn to spot errors",135.51,pine);paper(918,379,"Pick a subject",{"Take a class","Practice","Get feedback"},{130.27,131.47,133.24},548);if(T>136.1)reveal("What did AI miss?",906,600,462,136.21,mint,0,35);}break;
case 14:{desk(grape);head("3. Make something real");folder(307,400,.8,"Portfolio",t);paper(881,426,"Project ideas",{"Organize an event","Start a business","Solve a problem"},{144.36,145.71,147.07},584);reveal("Keep the work",298,566,424,149.24,mint);}break;
case 15:{desk(pine);head("4. Take responsibility");row({"Join a club","Volunteer","Lead a team"},340,154.33,1.45);band("Who’s counting on you?",160.04);if(T>158.18){for(int j=0;j<3;j++)arrow(268+371*j,415,(1-j)*231*e(158.27,1.55),77*e(158.26,1.48),cream,6);}}break;
case 16:{desk(indigo);head("What can you do now?");row({"Understand AI","Use your judgment"},344,t,2.81);band("Be Smarter Than the Tool",170.03,mint);}break;
case 17:{ending("Keep learning.","Keep building.","Make your move.",t);}break;
}}
