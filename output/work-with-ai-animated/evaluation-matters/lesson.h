vector<double> starts={0,3.5,8.6,11.2,18.3,24.5,32.8,38.4,43.6,49,52.5,58.6,65.7,73.2,78.45,83.1,89.5,95.4,100.65,106.9,111.3,114,122.43,129.18,136.85,143.6,152.8,158.55,165.1,172.45,179.85,187.3,192.35,196.9,201.85,206.8,213.6,221.6};
vector<double> wipes={11.2,32.8,43.6,58.6,78.45,100.65,122.43,152.8,172.45,187.3,196.9,221.6};
void ticket(double x,double y,double s,double a,string text,C c){
 push(x,y,s,a);label(0,0,343,153,13,c);for(int i=-3;i<=3;i++)line(88,i*21-4,88,i*21+4,ink,3);
 for(int i=0;i<13;i++)line(108+3.45*i,-48,108+3.45*i,47,ink,i%3+1);txt(text,-42,0,47,ink,HEAVY,224);end();}
void balance(double t){
 desk(indigo);head("How much is riding on it?",155,60);
 double a=e(140,2.2)+.16*e(147.2,1.5)-.14*e(149.7,1.8);path(558,587);L(640,351);L(722,587);paint(mint,ink,6);push(640,418,1,11*a-4);
 rr(0,0,939,28,13,butter,ink,6);dot(0,0,22,white,ink);
 for(int j:{-1,1}){push(370*j,-18,1,4-11*a);rr(0,0,327,16,7,cream,ink);if(j==-1)ticket(0,-72,.84,-3,"MOVIE",peach);
 else if(T>139.36){enter(0,-77,139.36);page(0,0,.94);tag(T<141.6?"Scholarship":"Injury advice",0,-9,26,lav);end();}end();}end();
 if(T>145.4)reveal("Higher stakes? Check more.",640,567,822,145.4);}
void receipt(double t,int k){
 desk(k==31?ocean:teal);ticket(310,292,1.32,-7,"$8 each",butter);ticket(316,457,1.26,6,"12 seats",mint);
 paper(910,367,"Group tickets",{"12 × $8","Total   $96",k==35?"Check again":"Within budget?"},{t,t+.91,t+2.45},502);
 if(T>t+1.74)ring(931,414,173,38,t+1.74);}
void draw(int k,double t){
 switch(k){
 case 0:desk(brick);split("AI makes","mistakes.","",t);monitor(925,353,1.01,"8 × 7 = ?","Checking...",.6);break;
 case 1:case 2:desk(indigo);head("Same confident voice");
 for(int j=0;j<2;j++){double x=348+j*584;note(x,362,"8 × 7",j?"54":"56",cream,j?3:-3,467);pulse(x,546,.88,mint);if(T>7.6+j*1.2){if(j)cross(x+143,395,1.65);else tick(x+143,395,1.57);}}break;
 case 3:desk(teal);split("Right answer.","Wrong fit?","",t);monitor(922,376,.99,"Accurate","Useful?",14.7);break;
 case 4:desk(grape);head("What could go wrong?");for(int j=0;j<3;j++){enter(265+373*j,389,vector<double>{18.3,19.92,22.3}[j]);note(0,0,vector<string>{"Joke","Explanation","Plan"}[j],vector<string>{"Falls flat","Confusing","Unworkable"}[j],accents[j],2-j*2,334);end();}break;
 case 5:desk(ocean);split("Leave AI","on the shelf?","",t);line(683,563,1193,563,ink,25);bound(800,414,1.04,lav,"Tools",-5);cog(1041,457-158*e(29.4,2.4),1.31,butter,e(29.4,3)*146);break;
 case 6:case 7:desk(teal);split("Evaluate","the result.","",t);page(930,370,2.36,white,4);glass(927+91*cos(T*1.46),347+91*sin(T*.87),1.09);break;
 case 8:case 9:desk(indigo);head("Two questions, every time");field(640,321,1031,"01",k==8?"Accuracy":"Is it right?",44.1,mint);field(640,484,1031,"02",T<50?"Fit":"Is it good enough for what I need?",46.37,butter);break;
 case 10:case 11:case 12:case 13:steps("Evaluate the answer",{"Quick review","Closer look","Your move"},{53.2,54.15,55.15},t,grape);if(k>10){
 int j=k-11;double x=260+j*380;line(x-80,452,x+80,452,coral,9);tag(vector<string>{"Understood the task?","Check facts and logic","What now?"}[j],x,548,26,mint,0);cursor(x-72+130*e(t,3),443,.83);}break;
 case 14:case 15:desk(pine);split("1   Read","all of it.","You own what you share.",86.7);
 page(936,361,2.62,white,0);for(int j=0;j<6;j++){double y=282+j*42;push();alpha(.51);rect(821,y-11,224*e(80.4+j,1),23,butter);end();}break;
 case 16:desk(ocean);split("2   Understand","what it means.","",t);bound(927,374,1.35,butter,"Meaning?",6);glass(928+80*sin(T),406,.98);break;
 case 17:chat("Stuck on paragraph two?","Explain it in simpler terms.","Here’s an example.",t,98.5);break;
 case 18:case 19:desk(teal);head("3   Validate");field(640,291,988,"Asked for","Three outings under $50",t-1);field(640,437,988,"Got","Two ideas and no prices",103.4,peach);
 if(k==19){strike(742,439,483,107.32);reveal("What’s missing?",640,563,530,108.75,mint);}break;
 case 20:case 21:steps("Quick review",{"Read","Understand","Validate"},{111.24,112,112.66},t,teal);if(k==21){for(int j=0;j<3;j++)if(T>117.2+j*1.15)tick(260+380*j,353,.98);}if(k==21)reveal("Low stakes? This may be enough.",640,575,904,115.8);break;
 case 22:desk(brick);split("Still unsure?","Dig deeper.","",t);page(910,360,2.38,white,-4);glass(963+61*sin(T*1.44),338+81*cos(T),1.32);break;
 case 23:desk(ocean);head("Match the check to the task");field(640,277,907,"Fact","Is it accurate?",130.8);field(640,412,907,"Draft","Is it clear?",133.2,mint);field(640,546,907,"Plan","Will it work?",135.36,peach);break;
 case 24:case 25:balance(t);break;
 case 26:desk(grape);split("Take a","closer look.","",t);paper(930,358,"What fits?",{"Check sources","Challenge it","Test it yourself"},{153,154.3,155.64},503);break;
 case 27:case 28:desk(pine);split("Check the","sources.",k==27?"Supports the claim?":"Reliable and current?",t+1.4);window(919,369,543,404,"Source article");page(919,407,1.44,cream);glass(888+75*sin(T),357+57*cos(T),.88);break;
 case 29:case 30:desk(k==29?brick:indigo);head("Challenge the answer");note(332,368,k==29?"A strong case":"The answer","",white,-3,435);routeLine(574,368,117,0,t+.6,.8);if(T<t+1.6)break;enter(964,369,t+1.6);note(0,0,k==29?"Strongest":"What did",k==29?"counterargument?":"you leave out?",butter,3,472);end();if(k==30)reveal("Does it change your view?",640,567,806,183.68);break;
 case 31:receipt(t,k);break;
 case 32:desk(blue);split("Test it","yourself.","Or ask an expert.",194);monitor(924,364,1,"Run code","Tests passed",t+.4);break;
 case 33:steps("What next?",{"Use it","Fix it","Walk away"},{197.1,198.75,200.2},t,teal);break;
 case 34:desk(pine);split("Use it","if it fits.","",t);page(936,359,2.17,white,6);stamp("READY",931,387,204.1,teal);break;
 case 35:desk(ocean);split("Fix it","and recheck.","",t);paper(912,367,"Revised ideas",{"Gallery     $12","Movie     $15","Picnic     $8"},{207.9,209.32,210.23},511);stamp("3 UNDER $50",913,578,211.67,teal,.73);break;
 case 36:desk(brick);split("Walk away","if it fails.","Try another approach.",216.2);monitor(929,366,.99,"Try again?",T>216?"Closed":"No progress",T>216?216:214,peach);break;
 default:ending("The tool answers.","You evaluate.","Review. Look closer if needed. Decide.",t);
 }
}
