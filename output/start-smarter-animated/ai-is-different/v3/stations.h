// A programmed kitchen arm follows one path. The chef's pan changes ingredients.
void linkArm(double x,double y,double tx,double ty,C c){
 line(x,y,tx,ty,ink,53);line(x,y,tx,ty,c,42);
 dot(x,y,30,white,ink,6);dot(x,y,11,ink);
}
void kitchenArm(bool measuring){
 push(216,345);
 rr(4,116,325,59,12,lav,ink,7);
 rr(-101,79,99,48,11,white,ink,5);
 double pulse=measuring?sin((T-111.72)*3.16):0;
 double a=-1.87+.12*pulse,b=.17-.075*pulse;
 double x=-101+159*cos(a),y=57+159*sin(a);
 double u=x+192*cos(b),v=y+192*sin(b);
 linkArm(-101,57,x,y,lav);linkArm(x,y,u,v,white);
 rr(u,v+26,45,62,8,lav,ink,5);dot(u,v,24,ink);dot(u,v,12,butter);
 path(u-18,v+51);L(u-38,v+70);L(u-38,v+92);L(u+38,v+92);L(u+38,v+70);L(u+18,v+51);paint(mint,ink,5);
 for(int j=-1;j<2;j++)line(u+j*24,v+92,u+j*24,v+110,ink,6);
 if(measuring)for(int j=-1;j<2;j++)line(u+j*24,v+108,u+j*24,73,gold,5);
 rr(49,81,178,19,7,white,ink,5);
 for(int j=0;j<6;j++)rr(-121+21*j,116,10,20,3,ink);
 rr(92,116,88,27,5,ink);rr(92,116,66,10,3,mint);
 end();
}
void cookingPan(bool active){
 push(1047,354);
 rr(-13,107,331,63,12,ink);rr(-13,99,326,50,9,lav,ink,6);
 for(int j=-1;j<=1;j++){dot(-13+j*93,103,15,cream,ink,4);line(-13+j*93,102,-13+j*93,95,ink,3);}
 for(int j=-2;j<=2;j++){
  push(-14+j*45,72);
  path(-11,-1);Q(-20,-14,3,-36+6*sin(9*T+j));Q(2,-24,11,-14);Q(13,-2,5,-1);paint(butter,ink,3);end();
 }
 double toss=active?pow(max(0.,sin((T-123)*2.46)),2):0;
 push(-12,-3-toss*22,1,6*toss);
 line(86,-15,177,-76,ink,27);line(121,-40,177,-76,peach,16);
 path(-151,-25);L(134,-25);Q(111,42,76,42);L(-82,42);Q(-130,42,-151,-25);paint(0x465679,ink,6);
 oval(-9,-26,142,29,ink,ink,4);
 for(int j=0;j<9;j++){
  double a=active?pow(max(0.,sin((T-123)*2.46-.14*j)),2):0;
  push(-116+27*j+16*a,-33-10*(j%3)-a*(96+28*sin(7*j)),1,j*52+154*a);
  if(j%3==0){dot(0,0,18,coral,ink,4);line(-4,-9,5,-8,cream,4);}
  if(j%3==1){path(-23,0);Q(4,-31,22,0);Q(1,26,-23,0);paint(mint,ink,4);line(-21,0,7,0,teal,3);}
  if(j%3==2){rr(0,0,44,19,6,butter,ink,4);}
  end();
 }
 path(-149,-26);Q(-29,24,132,-26);stroke(white,4);
 end();end();
}
