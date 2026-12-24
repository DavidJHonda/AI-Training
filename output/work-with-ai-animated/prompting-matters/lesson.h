vector<double> starts={0,5.3,8.2,13.4,18,23.8,30.2,36.5,39.55,47.5,53.9,60.9,64,70.7,76.8,81.2,91.9,101.4,108.8,115.6,120.6,128.6,133,140.4,146.2,151,160.9,167.1,172.5,176.5,184.9,192.4,198.3};
vector<double> wipes={13.4,23.8,39.55,53.9,64,81.2,101.4,120.6,140.4,160.9,172.5,198.3};
void wrench(double x,double y,double s,double a){
 push(x,y,s,a);rr(0,20,54,266,21,sky,ink,6);dot(0,126,48,sky,ink,6);dot(0,126,23,indigo,ink);
 path(-30,-191);B(-132,-126,-30,-21,33,-87);Q(99,-145,34,-191);L(34,-136);L(0,-115);L(-30,-137);paint(sky,ink,6);
 line(0,-36,0,52,white,9);end();}
void trophy(double x,double y,double s,double a){
 push(x,y,s,a);for(int j:{-1,1}){oval(j*99,-67,64,73,gold,ink,7);oval(j*99,-67,40,47,indigo,ink,5);}
 rr(0,74,46,142,8,butter,ink);path(-114,-147);L(114,-147);Q(112,31,0,49);Q(-113,31,-114,-147);paint(butter,ink,7);rr(0,-148,254,24,10,gold,ink);txt("1",0,-56,100,ink,HEAVY);rr(0,142,237,64,8,ink);txt("STATE",0,141,38,cream,HEAVY);end();}
void rocket(double t){
 push(930,433-124*e(t,4),1,17);for(int j:{-1,1}){path(33*j,6);L(91*j,89);L(92*j,150);L(27*j,115);paint(coral,ink);}
 path(-38,108);L(0,188+16*sin(T*14));L(38,108);paint(butter,ink);
 path(47,111);Q(104,-73,0,-189);Q(-104,-73,-47,111);paint(white,ink,7);path(-54,-97);L(54,-97);Q(33,-157,0,-189);Q(-33,-157,-54,-97);paint(coral,ink);
 dot(0,-14,38,sky,ink,8);rr(0,109,117,26,6,sky,ink);end();}
void draw(int k,double t){
 switch(k){
 case 0:desk(pine);split("Socrates","asked people.","",t);bound(902,375,1.33,peach,"Questions",-7);pencil(1046+78*sin(T),454,.98,30);break;
 case 1:case 2:desk(grape);head("What do they already know?");for(int j=0;j<2;j++){enter(347+579*j,373,5.32+.6*j,j*6-3);note(0,0,j?"A friend":"Your teacher",T<(j?10.84:8.29)?"?":j?"Last weekend":"Your class",j?mint:butter,0,492);end();}
 if(T>8.3)ring(T>10.87?925:345,405,173,44,T>10.87?10.87:8.3);break;
 case 3:chat("A new chat","How should I start?","Start what?",t,15.2,"Don’t assume AI knows.",16.7);break;
 case 4:desk(blue);split("Give it what","it needs.","",t);folder(932,423,1.11,"Instructions",19.3);break;
 case 5:desk(teal);split("That’s","prompting.","Four moves",26.5);tiles(916,372,1.17,26.65);break;
 case 6:wipeText("You can learn this.","Be smarter than the tool.",32.7,indigo);break;
 case 7:case 17:desk(pine);head("Four moves for better prompts");chips(k==7?vector<string>{"1   Situation","2   Material"}:vector<string>{"3   Answer","4   One job"},{t,t+.8},370,982);if(k==17)reveal("Shape the output",640,520,586,104.9,lav);break;
 case 8:desk(ocean);split("1   Share your","situation.","",t);paper(928,377,"Don’t make AI guess",{"What’s the project?","Who are you?","Who’s it for?"},{42.6,45.3,46},535);break;
 case 9:chat("Essay help","What should my essay opening do?","Which essay? Who will read it?",t,51.96);break;
 case 10:desk(indigo);cog(336,375,1.88,butter,-T*28);wrench(337,376,1.06,21+19*sin(T*2));paper(892,373,"Common App essay",{"High school senior","Fixing cars with Dad","Learning patience"},{54.1,57.24,59.15},553);break;
 case 11:wipeText("What should the reader","understand about me?",t,teal);break;
 case 12:desk(brick);split("2   Give it","the material.","",t);folder(926,456,1.03,"My draft",66.9,mint);break;
 case 13:desk(grape);head("Share the actual work");for(int j=0;j<3;j++){enter(278+j*361,389,t-.25+j*.75,4*j-4);page(0,0,1.71);tag(vector<string>{"Rubric","Numbers","Sources"}[j],0,35,33,accents[j]);end();}break;
 case 14:desk(pine);monitor(633,358,1.33,"Improve my intro.","No file attached",78.9,peach);break;
 case 15:desk(ocean);head("What’s unclear or generic?",162);for(int j=0;j<2;j++){enter(362+558*j,399,81.32+4.8*j,-4+j*8);page(0,0,1.94);tag(j?"Essay question":"My opening",0,21,33,accents[j]);end();}if(T>83.8&&T<86)cursor(441,515-72*e(84,1));if(T>88.4)glass(594+105*sin(T*2),390,.9);break;
 case 16:desk(teal);split("No more","guesswork.","",t);paper(915,386,"A better brief",{"Your situation","Source material","A clear request"},{93,95.8,98},506);break;
 case 18:case 19:desk(grape);split("3   Describe","the answer.","",t);paper(927,369,"What fits?",{"Table or list","Length and tone","An example"},{111,115.6,118.09},527);break;
 case 20:case 21:desk(indigo);trophy(292,364,1.09,-9+3*sin(T));
 window(862,374,654,339,"Photo caption");
 txt(k==20?"Write a caption.":"Lacrosse state final",861,363,47,ink,HEAVY,573);
 writeIn(k==20?"What should it sound like?":"Our team just won.",860,457,37,554,t+2.3,.9,grape,SERIF);break;
 case 22:desk(indigo);trophy(281,372,1.08,-7);paper(871,370,"Sound like a senior",{"One sentence","No hashtags or emoji","Skip corporate talk"},{133,134,136},587);break;
 case 23:case 24:steps("4   One job at a time",{"One step","Review","Next step"},{140.6,144.2,148.2},t,teal);if(k==24)reveal("Wait for my feedback.",640,571,636,146.8);break;
 case 25:desk(brick);head("A whole Cold War paper?");for(int j=0;j<5;j++){enter(243+j*197,389,152.1+j*1.19,5*j-10);page(0,0,1.57);tag(vector<string>{"Outline","Thesis","Research","Citations","Conclusion"}[j],0,0,24,accents[j]);end();}stamp("TOO MUCH",641,553,158.9);break;
 case 26:case 27:desk(ocean);split(k==26?"Five pages":"Space Race",k==26?"One step":"Cold War tensions",k==26?"":"Thesis first.",169.76);rocket(163.45);break;
 case 28:desk(teal);split("Quick fact?","Just ask.","",t);phone(931,366,1.12,"?","Ask",173);break;
 case 29:case 30:desk(pine);split(k==29?"An essay?":"Big project?",k==29?"Give details.":"Break it up.","",t);paper(903,373,"Your prompt",{"Situation","Material","Answer format","One job at a time"},{178,181.1,182.68,186},517);if(k==30)ring(931,541,198,41,188.2);break;
 case 31:desk(blue);split("How much","should I give?","",t);tiles(929,368,1.07,t);break;
 default:ending("A prompt is a briefing,","not magic words.","The more the result matters, the more you bring.",t);
 }
}
