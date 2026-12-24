vector<double> starts={0,3.5,8.6,11.2,18.3,24.5,32.8,38.4,43.6,49,52.5,58.6,65.7,73.2,78.45,83.1,89.5,95.4,100.65,106.9,111.3,114,122.43,129.18,136.85,143.6,152.8,158.55,165.1,172.45,179.85,187.3,192.35,196.9,201.85,206.8,213.6,221.6};
vector<double> wipes={11.2,32.8,43.6,58.6,78.45,100.65,122.43,152.8,172.45,187.3,196.9,221.6};
void ticket(double x,double y,double s,double a,string text,C c){
 push(x,y,s,a);label(0,0,343,153,13,c);for(int i=-3;i<=3;i++)line(88,i*21-4,88,i*21+4,ink,3);
 for(int i=0;i<13;i++)line(108+3.45*i,-48,108+3.45*i,47,ink,i%3+1);txt(text,-42,0,47,ink,HEAVY,224);end();}
void balance(double t){
 desk(indigo);head("How much is riding on it?",155,60);
 double a=e(140,2.2);path(558,587);L(640,351);L(722,587);paint(mint,ink,6);push(640,418,1,11*a-4);
 rr(0,0,939,28,13,butter,ink,6);dot(0,0,22,white,ink);
 for(int j:{-1,1}){push(370*j,-18,1,4-11*a);rr(0,0,327,16,7,cream,ink);if(j==-1)ticket(0,-72,.84,-3,"MOVIE",peach);
 else if(T>139.36){enter(0,-97,139.36);page(0,0,1.18);tag(T<141.6?"Scholarship":"Injury advice",0,-9,33,lav);end();}end();}end();
 }
void receipt(double t,int k){
 desk(k==31?ocean:teal);ticket(310,292,1.32,-7,"$8 each",butter);ticket(316,457,1.26,6,"12 seats",mint);
 paper(910,367,"Group tickets",{"12 × $8","Total   $96",k==35?"Check again":"Within budget?"},{t,t+.91,t+2.45},502);
 if(T>t+1.74)ring(931,409,173,38,t+1.74);}
void stageBadge(int n,double x,double y,double u){
 if(u<=0)return;
 push(x,y,u);dot(0,0,44,accents[n-1],ink,6);txt(to_string(n),0,0,48,ink,HEAVY);end();
}
void stageHeading(int n,string name,double start,double exit){
 double u=pop(start,.36)*(1-e(exit,.38));
 double x=640+55*u;
 stageBadge(n,x-tw(name,63,HEAVY)/2-67,155,u);
 title(name,x,155,63,cream,HEAVY);
}
void draw(int k,double t){
 switch(k){
 case 0:desk(brick);split("AI makes","mistakes.","",t);monitor(925,353,1.01,"8 × 7 = ?","Checking...",.6);break;
 case 1:case 2:desk(indigo);head("Same confident voice");
 for(int j=0;j<2;j++){double x=348+j*584;note(x,362,"8 × 7",j?"54":"56",cream,j?3:-3,467);pulse(x,546,.88,mint);if(T>7.6+j*1.2){if(j)cross(x+143,395,1.65);else tick(x+143,395,1.57);}}break;
 case 3:desk(teal);split("Right answer.","Wrong fit?","",t);monitor(922,376,.99,"Accurate","Useful?",14.7);break;
 case 22:desk(brick);
 stageBadge(2,327,214,pop(t+.08,.36));
 push(327,386,1+.035*e(t,5),-3);
 title("Dig deeper",0,-38,77,cream,HEAVY,550);
 title("if needed.",0,52,70,butter,SERIF,520);end();
 page(910,360,2.38,white,-4);glass(963+61*sin(T*1.44),338+81*cos(T),1.32);break;
 case 23:desk(ocean);head("Match the check to the task");field(640,277,907,"Fact","Is it accurate?",131.5);field(640,412,907,"Draft","Is it clear?",133.61,mint);field(640,546,907,"Plan","Will it work?",135.54,peach);break;
 case 24:case 25:balance(t);break;
 case 26:desk(grape);split("Take a","closer look.","",t);paper(930,358,"What fits?",{"Check sources","Challenge it","Test it yourself"},{153,154.3,155.64},503);break;
 case 27:case 28:desk(pine);split("Check the","sources.",k==27?"Does it support the claim?":"Reliable and current?",k==27?161.72:165.19);window(919,369,543,404,"Source article");page(919,407,1.44,cream);glass(888+75*sin(T),357+57*cos(T),.88);break;
 case 31:receipt(t,k);break;
 case 32:desk(blue);split("Test it","yourself.","Or ask an expert.",194);monitor(924,364,1,"Run code","Tests passed",t+.4);break;
 default:ending("The tool answers.","You evaluate.","Review. Look closer if needed. Decide.",t);
 }
}
