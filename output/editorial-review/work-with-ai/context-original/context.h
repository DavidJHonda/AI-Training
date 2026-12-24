void garage(){
 desk(indigo);
 if(T<16.37)head("Two chats, one question",168,65);
 else if(T<48.35)head("What car should I buy after I graduate from college?",160,50);
 else head("Same question. Different context.",158,56);
 for(int j=0;j<2;j++){
  double x=341+598*j,t=j?40.71:26.38;
  enter(x,409,12.95+.26*j);label(0,0,546,354,23,cream,6,10);
  tag(j?"Nate":"Luke",0,-164,34,j?peach:mint,0);
  if(T<t){
   bool waiting=T<(j?38.93:21.32);
   if(waiting){
    if(T<(j?33.7:19.7))title("?",0,-5,113,butter,SERIF);
    else for(int n=-1;n<=1;n++)dot(42*n,4+8*sin(5*T+n*1.9),10,ink);
   }else{
    txt(j?"I love":"No preference",0,-32,48,ink,HEAVY,480);
    txt(j?"pickup trucks.":"mentioned.",0,37,54,teal,SERIF,491);
   }
  }else{
   double p=e(t,1.18);
   push();clip(-264,-134,528,295);car(-481*(1-p),-14,.83,j,p);end();
   txt(j?"Ford Raptor":"Jeep Cherokee",0,108,41,ink,HEAVY,480);
  }end();
 }
}
void definition(){
 desk(teal);
 if(T<75.34){
  split("Context","window","Working memory",72.3);
  window(925,368,520,387,"In view");
  for(int j=0;j<3;j++){double w=421*e(71.6+j*.85,.76);if(w>1)rr(715+w/2,301+j*85,w,57,9,accents[j],ink,4);}
 }else{
  push(640,352,1+.025*e(75.4,4),-2);
  title("The context window limits",0,-81,66,cream,HEAVY,1100);
  title("how much information the model",0,7,61,cream,HEAVY,1133);
  title("can use at once.",0,106,77,butter,SERIF,1080);end();
 }
}
void sourceTray(){
 desk(ocean);head("The context window",140,55);
 const string a[]={"Current prompt","Earlier messages","Personalization","Saved memory","Projects"};
 const double ts[]={87.97,89.83,95.62,97.56,98.63};
 label(937,406,538,414,25,white,6,9);
 txt("For this answer",937,232,37,ink,HEAVY,490);
 for(int j=0;j<5;j++){
  double y=288+61*j+(j>=2?39:0);
  rr(937,y,487,54,10,ice);
  double u=ts[j];
  enter(313,251+77*j,80.69+.55*j);
  bool lit=T>=u;
  label(0,0,462,62,12,lit?accents[j]:cream,4,5);txt(a[j],0,0,35,ink,HEAVY,432);end();
  if(!lit)continue;
  double p=e(u,.42);
  double y0=251+77*j,dy=y-y0;
  if(j<2){if(p>.15)arrow(558,y0,94*p,dy*p,butter,6);}
  else for(int k=0;k<6;k++)if(p>k/6.)dot(560+k*17,y0+dy*k/5,4.8,butter);
  enter(937-32*(1-p),y,u+.09);
  rr(0,0,483,54,9,accents[j],ink,3);
  txt(vector<string>{"What car should I buy?","I love pickup trucks.","Answer preferences","Saved details","Project files"}[j],0,0,32,ink,BOLD,459);end();
 }
 if(T<87.87){txt(T<84.89?"Five sources":"From this chat",937,411,45,ink,HEAVY,455);}
 if(T>=84.89&&T<87.97){for(int j=0;j<2;j++)tick(595,251+j*77,e(84.89+j*.38,.36)*1.23,butter);}
 if(T>=92.75)txt("When available",937,398,31,pine,SERIF,440);
}
void prefs(){
 desk(indigo);head("Personalization",157,62);
 bound(213,400,1.08,mint,"Code",-8);pencil(340+28*sin(2*T),502,1.04,20);
 enter(819,405,107.71,1);notebook(0,0,784,344);
 txt("I’m learning to code.",0,-70,50,ink,HEAVY,714);
 if(T>=111.65){writeIn("Explain things in plain language",0,11,41,718,111.65,.51);
 writeIn("and explain new coding terms.",0,73,42,716,113.08,.55,teal);}
 end();
}
void laptop(){
 desk(indigo);
 if(T<158) {split("What’s","missing?","",150.46);folder(932,432,1.08,"Assignment",151.8,peach);return;}
 head(T<161.76?"Open on your laptop":"Share the relevant part",151,56);
 // A page moves from the laptop into the conversation.
 label(330,382,487,306,21,ink);rr(330,379,451,258,6,ice);
 rr(330,541,558,36,14,cream,ink,6);rr(330,542,118,10,4,sky);
 balloon(947,383,480,"Can you help?",mint,40);
 double p=e(162.35,1.43);
 if(T<162.35)cross(648,387,1.6,peach);
 else{push();alpha(p);rr(949,385,491,312,24,white,ink,6);end();}
 page(325+612*p,377-84*sin(p*pi),1.31,white,9*sin(p*pi));
 if(p>=.999)tick(1109,372,1.38);
}
void newThread(){
 desk(ocean);head("A different chat",156,60);
 double x=322;tag("Nate’s earlier chat",x,260,31,peach,-3);
 balloon(x,368,503,"I prefer pickups.",butter,41);car(x,516,.55,true,1);
 tag("New chat",943,260,31,mint,2);
 balloon(943,368,530,"What car should I buy?",white,38);
 if(T<172.37){
  txt("?",943,503,98,cream,HEAVY);
  for(int k=0;k<4;k++)if(T>169.9+k*.25)dot(591+22*k,467,5,butter);
 }else{
  enter(943,504,172.37);label(0,0,514,102,20,butter);
  writeIn("I prefer pickups.",0,0,41,443,172.53,1.09,ink,HEAVY);end();
 }
}
void chatWindow(){
 desk(pine);head("One long conversation",146,56);
 double slide=e(182.4,1.15)+e(186.35,1.38)+e(189.4,1.27)+e(195.86,1.1);
 double x=886;
 label(x,410,649,386,22,white,6,8);
 txt("In view for this answer",x,256,36,ink,HEAVY,591);
 push();clip(x-321,289,642,286);
 string items[]={"I prefer pickups.","I need four seats.","I drive to school.","What about fuel costs?","Can I compare prices?","I need room for tools.","What car should I buy?","I prefer pickups."};
 for(int j=0;j<8;j++){
  double y=326+70*(j-slide);
  if(y<257||y>618)continue;
  rr(x,y,571,60,11,j==0||j==7?butter:(j%2==0?ice:mint),ink,3);
  if(j==7)writeIn(items[j],x,y,35,510,196.27,.88,ink,HEAVY);
  else txt(items[j],x,y,35,ink,BOLD,537);
 }
 end();
 if(T<185.23){
  push();alpha(1-.60*e(182.43,1.10));car(275,406,.95,true,1);end();
  if(T>183.31)tag("Out of view",271,529,32,peach,-4);
 }else if(T<192.76){
  push(24,55,.82);split("Only so","much fits.","",185.34);end();
 }else{
  push(21,50,.82);split("Restate","the detail.","",192.76);end();
  routeLine(350,455,204,77,195.76,.87,butter);
 }
}
