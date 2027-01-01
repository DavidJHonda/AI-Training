// Original frames use the tracker clock. The three inserts have independent clocks.
namespace changes {
void textBlock(C color=ink){
 const Words text={"The first student I taught to","swim refused to get in the","water. So for twenty minutes,","we just sat together at the","edge of the pool."};
 for(int j=0;j<5;j++)txt(text[j],-242,-96+48*j,30,color,BOOK,488,0);
}
void opening(){
 desk(indigo);
 double p=e(4.28,.7),highlight=e(4.78,.48),slide=e(5.38,.94);
 double scale=1.27-.27*p;
 for(int i=0;i<2;i++){
  if(i&&!p)continue;
  push(i?1666-717*p:640-312*p,382,scale,i?1.5:-1.5);
  label(0,0,566,463,12,i?cream:white,5,8);
  txt(i?"A friend’s college essay":"Your college essay",0,-178,35,ink,HEAVY,503);
  line(-248,-141,248,-141,ink,3);
  if(!i){ if(highlight)rr(-250+250*highlight,0,500*highlight,239,6,butter);textBlock();}
  for(int j=0;j<3;j++)line(-234,150+j*23,j==2?61:231,150+j*23,j==0?0xb5b0ac:j==1?0xd2ccbe:0xe3ddd2,7);
  end();
 }
 if(T>5.38){
  push(328+621*slide,382-65*sin(pi*slide),1+.045*sin(pi*slide),-1.5+3*slide);
  rr(0,0,504,239,6,butter);textBlock();end();
 }
}
void learning(){
 desk(indigo,1);
 head("Where’s the learning?",155,57);
 card(335,403,561,285,"Use AI to Learn",{"Ask for feedback.","Try a revision."},22.18,mint,-1.5,.8);
 card(939,403,561,285,"Use AI to Skip Learning",{"Have AI write your essay.","Submit it as your own."},24.43,peach,1.5,.64);
}
void transition(){
 desk(ocean,2);
 title("So, how should you",640,298,71);
 title("use AI in school?",640,419,83,butter,SERIF);
 if(T>.65)line(260,492,260+757*e(.65,.72),484,mint,8);
}
void allowed(){
 if(T<4.85){
  desk(teal,1);slide("AI is","allowed","You’re still responsible.",2.15,teal);
  folder(927,420,.99,"Class policy",.3);stamp("ALLOWED",926,441,1.2,sea,.84);
 }else if(T<10.85){
  desk(indigo);
  head("Understand your work",155,62);
  push(340,419,1,-3);notebook(0,0,476,276);
  txt("“The first student",0,-48,36,ink,BOOK,414);
  txt("I taught to swim…”",0,9,36,ink,BOOK,416);
  double a=e(6.1,.77);line(-194,55,-194+363*a,55-6*a,coral,7);
  pencil(-194+363*a,55-6*a,1,26);end();
  enter(913,407,5.43);
  txt("Can you explain",0,-59,51,white,HEAVY,538);
  txt("why you chose",0,8,51,white,HEAVY,538);
  txt("that opening?",0,77,52,butter,SERIF,529);end();
 }else if(T<22.55){
  desk(pine);
  head("Keep a record",153,66);
  double a=e(17.8,.82);
  push(640-326*a,440,.98-.13*a,-3);
  label(0,4,498,270,14,0xffaf44);
  for(int i=0;i<3;i++){
   double t=vector<double>{11.1,13.9,15.3}[i];if(T<t)continue;
   double f=e(t,.65);
   push(0,-179+65*i-256*(1-f),1,8*(1-f));alpha(f);
   label(0,0,412,102,9,vector<C>{white,mint,lav}[i]);txt(Words{"Drafts","Sources","AI conversations"}[i],0,-16,33,ink,HEAVY,381);end();
  }
  path(-248,142);L(-276,-14);L(276,-14);L(248,142);paint(butter,ink,6);
  txt("College essay",0,60,46,ink,HEAVY,432);end();
  if(a>0){
    enter(912,407,18);txt("What did you do?",0,-45,51,white,HEAVY,587);
    if(T>19.4)txt("Where did AI help?",0,42,51,mint,HEAVY,606);end();
  }
 }else{
  desk(pine,1);title("If your name is on the work,",640,298,63,cream,HEAVY,1144);
  title("you own how it was made.",640,414,65,butter,SERIF,1144);
 }
}
void block(double x,double y,double width,double height,double t){
 if(T<=t)return;
 double f=e(t,.42);
 rr(x-width*(1-f)/2,y,width*f,height,4,0x0d0b19);
}
void report(){
 privacy::question(1,teal);
 double p=e(6.07,.95);
 push(640-305*p,410,1.01-.24*p);
 privacy::grades(0,0,1,-1,false);
 block(0,-130,607,64,2.2);
 block(0,46,609,63,3.26);
 block(0,134,609,63,4.22);
 end();
 double starts[]={8.52,10.3,11.64};
 for(int j=0;j<3;j++){
  if(T<starts[j])continue;
  enter(936,285+j*127,starts[j],j==0?-1:j==1?1.3:-1.4);
  label(0,0,534,101,14,j==0?butter:j==1?white:mint,4,7);
  txt(Words{"Current grade","Your goal","Final weight"}[j],-237,0,38,ink,HEAVY,320,0);
  txt(Words{"82%","85%","20%"}[j],234,0,50,ink,HEAVY,134,1);end();
 }
}
}
void scene(){
 if(T>=450){T-=450;changes::report();}
 else if(T>=360){T-=360;changes::allowed();}
 else if(T>=300){T-=300;changes::transition();}
 else if(T<9.05)changes::opening();
 else if(T>=22.3 && T<27.08)changes::learning();
 else baseline();
}
