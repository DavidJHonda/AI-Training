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
 push(213+43*e(t,8),465-105*e(t,8),.81,17);for(int j:{-1,1}){path(33*j,6);L(91*j,89);L(92*j,150);L(27*j,115);paint(coral,ink);}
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
 }
}
