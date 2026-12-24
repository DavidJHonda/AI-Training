#include "original-stage.h"
void scene(){
 int f=lround(T*30);
 // Original scene clock keeps the wipes aligned with the untouched footage.
 if(f<933){originalScene();return;}
 if(f<1029){
  desk(indigo);
  push(640,315,1,-2);title("Four moves",0,0,103,cream,HEAVY,1060);end();
  for(int j=0;j<4;j++){
   double t=31.71+.32*j;
   if(T<t)continue;
   enter(370+180*j,478,t);dot(0,0,62,accents[j],ink,7);
   txt(to_string(j+1),0,0,72,ink,HEAVY);end();
  }
 }else if(f<3342){T=(f-96)/30.;originalScene();return;}
 else if(f<4497){T=(f+18)/30.;originalScene();return;}
 else if(f<4574){
  double u=q((f-4540)/32.);
  desk(grape);push(640,367-213*u,1.39-.39*u,-2*(1-u));push(-640,-154);heading(4,"Iterate with AI");end();end();
 }else if(f<4726){T=(f-6)/30.;originalScene();return;}
 else if(f<5859-255){T=(f+255)/30.;originalScene();return;}
 else if(f<5645){T=(f+255+733)/30.;desk(ocean);heading(4,"Iterate with AI");later();}
 else{
  double start=5645./30;
  bg(dark,2);
  push(640,348,1+.037*e(start,8),-2);
  title("The first answer",0,-90,85,cream,HEAVY,1112);
  if(T>start+1.0){
   enter(0,14,start+1.0);title("is just the beginning.",0,0,88,butter,SERIF,1120);end();
  }
  end();
  reveal("What’s your next question?",640,532,837,start+6.74,mint,0,51);
 }
 for(int edge:{933,1029,3342,4497,4726,5645}){
  double dt=(f-edge)/30.;if(abs(dt)>=.26)continue;
  push(-1160+3590*q((dt+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
