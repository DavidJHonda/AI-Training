 // Same order, number style and wording throughout all three comparisons.
 string labels[]={"","Experience and meaning","Word choice","Uncertainty"};
 auto badge=[](int num,double x,double y,double radius){
  dot(x,y,radius,butter);txt(to_string(num),x,y,1.35*radius,ink,HEAVY);
 };
 if(k==24){
  bg(ink,2);
  txt("You",650,165,57,cream,HEAVY);
  txt("AI",1050,165,57,lav,HEAVY);
  string human[]={"Lived experience","Express an idea","Can feel unsure"};
  string ai[]={"Learned patterns","Predict a word","Can sound certain"};
  for(int j=0;j<3;j++){
   double y=294+134*j;
   line(52,y-68,1228,y-68,0x6b637e,2);
   badge(j+1,89,y,33);
   if(j==0){
    txt("Experience",149,y-25,39,white,HEAVY,286,0);
    txt("and meaning",149,y+24,39,white,HEAVY,286,0);
   }else txt(labels[j+1],149,y,39,white,HEAVY,286,0);
   txt(human[j],650,y,41,cream,BOLD,354);
   txt(ai[j],1050,y,41,lav,BOLD,355);
  }
  return;
 }
 bg(k==25?grape:k==26?sea:blue,2);
 double w=tw(labels[k-24],55,HEAVY);
 badge(k-24,640-w/2-16,163,39);
 title(labels[k-24],695,163,55,cream,HEAVY);
