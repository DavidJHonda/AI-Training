// A working test bench. Reuse the same objects as each job changes.
vector<double> starts={0,9,15,25,31,37,45.6,50.4,57.6,67,72,75.3,82,87.7,93.45,99,106.7,109.9,117.55,121.8,124.55,130.25,140,148.8,157.25,164.8};
vector<double> wipes={15,50.4,57.6,75.3,93.45,109.9,130.25,164.8};
void draw(int k,double t){
 switch(k){
 case 0:desk();split("What would","you ask?","",t);monitor(930,339,1.06,"AI",T<3?"Ask anything":T<5.7?"Essay ideas":T<6.9?"Plan my week":T<7.8?"Write code":"Draw an image",T<3?0:T<5.7?3:T<6.9?5.7:T<7.8?6.9:7.8);cursor(1030+37*sin(T),405+12*cos(T*2));break;
 case 1:wipeText("What it can try","What it’s built for",t,indigo);break;
 case 2:desk(ocean);head("Building this course");monitor(330,382,.89,"Course code","<button>",16.8);paper(930,423,"Lesson draft",{"First idea","Another idea","How it ends"},{20.9,21.5,22.1},473,33);
 stamp("A+",440,485,19.8,teal);stamp("C−",1108,348,23.87);break;
 case 3:case 5:desk(brick);split(k==3?"Right ideas?":"Does the",k==3?"Right order?":"lesson flow?","",t);
 paper(922,374,"First draft",{"3   Conclusion","1   Example","2   Explanation"},{t-1,t-1,t-1},524,35,3);
 strike(946,347,327,t+1.1);ring(949,417,190,38,t+2.7);pencil(1084-120*sin(T),529,.77,29);if(k==5)stamp("REWORK",900,576,42.4);break;
 case 4:desk(teal);split("Does this","button work?","",t);window(924,355,520,344,"Course page");balloon(925,380,274,T<34?"Next lesson":"Loaded",T<34?butter:mint);
 cursor(1131-166*e(32,1.9),551-160*e(32,1.9));if(T>34)tick(745,380,1.13);break;
 case 6:ending("Same AI.","Different jobs.","Different results.",t);break;
 case 7:desk(grape);split("Four shapes","of work","",t);tiles(929,375,1.18,t);break;
 case 8:desk(teal);tag("01",152,163,32);head("Reshape your material",172,57);for(int j=0;j<3;j++)page(264+30*j,360,1.28,white,-13+j*13);
 routeLine(464,364,285,0,60.6,1.4);bound(964,364,1,mint,"Guide",4);reveal("Same meaning. New format.",640,569,746,63.9);break;
 case 9:case 10:desk(ocean);if(k==9){note(264,282,"mitosis!","cell splits",butter,-7);note(344,490,"2 cells","",lav,4,290);}else{pulse(289,361,1.75,mint);tag("VOICE MEMO",282,541,28);}
 routeLine(522,361,112,0,t+.45,.6);paper(940,365,k==9?"Study guide":"To do",k==9?vector<string>{"Mitosis","Cell division","Two new cells"}:vector<string>{"Book the gym","Print flyers","Invite teams"},{t+1,t+1.5,t+2},496);break;
 case 11:case 12:case 13:if(k==13&&T<90.6)k=11;desk(indigo,1);tag("02",149,165,32,mint);head("Explore possibilities",167,58);
 for(int j=0;j<3;j++){double u=k==11?77.7+j*.74:t-.6+j*.28,x=260+j*380;if(T<u)continue;enter(x,395,u,3-j*3);note(0,0,k==13?vector<string>{"Bake sale","Open mic","Fun run"}[j]:vector<string>{"A story","A question","A surprise"}[j],k==13?"fundraiser":"essay opener",accents[j],0,323);end();}
 if(k==12){ring(640,395,184,119,83);reveal("Try another version",640,579,580,84.4);}
 if(k==13)reveal("Fundraiser ideas",640,566,560,90.6,mint);break;
 case 14:case 15:case 16:desk(pine);tag("03",150,159,32,lav);head("Find what matters",163);if(k==16){page(312,401,1.93);page(956,401,1.93);tag("Argument A",300,417,31);tag("Argument B",953,417,31,mint);routeLine(489,403,284,0,t,.8);}
 else{for(int j=-2;j<3;j++)page(310+j*42,397,1.68,white,j*7);glass(320+64*sin(T*1.7),404+54*cos(T),1.05);
 paper(924,429,k==14?"Key points":"Scholarship",k==14?vector<string>{"Main idea","Evidence","Conclusion"}:vector<string>{"Deadline","Word limit","Who can apply"},{t+.5,t+1.3,t+2.2},514,34);if(k==15)ring(947,476,158,34,103.4);}break;
 case 17:desk(grape);head("Work through problems",167,58);tag("04",145,164,32,peach);chips({"Goal","What you know","Obstacle"},{110.45,113.85,115.75},429);break;
 case 18:steps("Break it down",{"Steps","Options","Compare"},{117.5,119.3,120},t,teal);break;
 case 19:desk(ocean);split("Unexpected","result?","",t);lab(924,429,1.38,t);break;
 case 20:desk(teal);split("Trip on","a budget","You choose.",126.6);paper(937,365,"Compare routes",{"Train   $42","Bus   $25","Time vs. price"},{124.65,125.45,126.85},496);ring(964,405,171,37,128.3);break;
 case 21:case 22:desk(blue);head("Vast exposure");for(int j=0;j<7;j++){double a=t+j*.48;enter(190+150*j,392,a-.4,9*sin(j+T*.5));page(0,0,1.22,white);end();}
 chips(k==21?vector<string>{"Training","Examples","Patterns"}:vector<string>{"Code","Essays","Emails","Conversations"},{t+.4,t+1.7,t+3.5,t+4.6});break;
 case 23:desk(brick);split("A strong","start","Does it fit?",153.4);page(931,365,2.35,white,5,e(t,3));glass(886+89*sin(T),348+66*cos(T),1.16);break;
 case 24:steps("Your judgment",{"Check facts","Check context","Decide"},{157.2,160.5,162.4},t);break;
 default:ending("AI does some things","better than others.","“Can try” is not “built for.”",t);
 }
}
