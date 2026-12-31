 if(frame<5761){
  const bool beyond=frame>=5481;
  bg(0x124945,2,mint);
  push(640,135,.90);
  numberedHeading(beyond?3:2,beyond?"Artificial superintelligence (ASI)":"Artificial general intelligence (AGI)",0,0);
  end();

  // Keep the same illustrated challenges and positions through both explanations.
  const double baseline=597,spacing=414;
  const double labelX=640-spacing/2;
  for(int k=0;k<3;k++){
   double x=640+(k-1)*spacing;
   task(k==2?3:k,x,k==2?300:295,k==2?1.02:1.06,move(168.04+.86*k,1.76));
   txt(Lines{"Write an essay","Solve an equation","Design a building"}[k],x,437,37,cream,HEAVY,351);
  }

  // Give the benchmark its own space between columns so the middle marker
  // travels along the same vertical path as the outer two.
  for(int r=0;r<38;r++){
   double x=55+31*r;
   if(abs(x+8-labelX)>140)line(x,baseline,x+16,baseline,butter,4);
  }
  txt(beyond?"Best humans":"Human level",labelX,baseline,35,butter,HEAVY,247);
  for(int k=0;k<3;k++){
   double x=640+(k-1)*spacing,reach=move(171.54+1.14*k,1.45);
   double pass=move(185.14+.98*k,1.24);
   double y=baseline+64*(1-reach)-76*pass;
   if(pass>.03)line(x,baseline,x,y,mint,6);
   push(x,y,1+.09*sin(pi*(pass>0?pass:reach)));
   dot(2,4,34,ink);dot(0,0,34,mint,ink,4);txt("AI",0,0,34,ink,HEAVY);end();
  }
  return;
 }
