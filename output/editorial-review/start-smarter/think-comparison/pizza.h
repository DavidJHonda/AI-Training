 // The editorial source clock runs 87 frames ahead of the review.
 const double now=T-87./30;
 bg(0xf4ead9);
 if(now<94.63){
  pizza(277,377,1.28,-16+e(88.04,3.52)*43);
  if(now<89.45){
   txt("How do I keep cheese",875,333,55,ink,HEAVY,688);
   txt("from sliding off my pizza?",875,423,55,ink,HEAVY,712);
  }else{
   double r=e(92.35,.34);
   txt("AI suggested glue.",870,315,65,ink,HEAVY,692);
   rr(870,459,483,102,15,rust);
   txt("Do not try this.",870,459,47,white,HEAVY);
   if(r>0){dot(410,505,78*r,rust,white,7*r);cross(410,505,2.85*r,white);}
  }
  return;
 }
 // Follow the same comment from its source to what AI missed.
 double slide=e(98.59,.5);
 double cx=mix(638,324,slide);
 push(cx,381,1-.22*slide,-3+slide);
 label(0,0,639,339,28,white,5,9);
 dot(-242,-92,32,peach,ink,4);
 txt("Reddit comment",-181,-92,38,ink,HEAVY,433,0);
 line(-267,-23,254,-23,ink,5);line(-267,33,205,33,ink,5);line(-267,89,81,89,ink,5);
 if(now>96.3){
  push(150,88,pop(99.2,.34),-7);rr(0,0,272,103,12,rust);
  txt("A JOKE",0,0,50,white,HEAVY);end();
 }
 end();
 if(now>=99.09&&now<103.17){
  enter(915,327,101.99);txt("It sounded like",0,0,58,ink,HEAVY,580);end();
  if(now>=99.09){
   enter(915,433,102);txt("real cooking advice.",0,0,53,ocean,SERIF,596);end();
  }
 }else if(now>=103.17&&now<108.24){
  txt("AI found the words.",914,325,53,ink,HEAVY,596);
  if(now>=105.4){enter(914,434,108.3);txt("It missed the joke.",0,0,55,rust,SERIF,588);end();}
 }else if(now>=108.24){
  txt("The comment was real.",914,325,53,ink,HEAVY,597);
  txt("The advice wasn’t.",914,434,56,rust,SERIF,590);
 }
