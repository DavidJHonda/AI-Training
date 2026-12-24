
void sentence(double t,int mode,double con=1e5){
 desk(indigo);head(mode==0?"One word at a time":mode==1?"A message in parallel":"What does “it” refer to?");
 Words w={"The","tired","cat","sat","on","the","mat","during","the","May","rainstorm.","It","soon","fell","asleep."};
 double tm[]={0,.33,.66,1.03,1.33,1.64,1.92,2.33,2.62,2.92,3.35,4.21,4.55,4.96,5.3};
 for(int j=0;j<15;j++){
 double u=t+(mode==1?0:tm[j]);if(T<u)continue;
 int r=j<5?0:j<10?1:2;double x=200+220*(j%5),y=282+r*116;
 enter(x,y,u);tile(0,0,w[j],203,j==2?mint:j==11?butter:white,83,40);end();}
 if(T>con){double p=e(con,1.17);double y=463-132*p; double x=p<.13?mix(420,530,p/.13):p<.87?530:mix(530,640,(p-.87)/.13);
 path(420,463);if(p>.13)L(530,446);if(p>.87)L(530,348);L(x,y);stroke(coral,6);dot(x,y,8,coral,ink,2);}
}
void nums(double x,double y,double t,int n=0,double s=1){
 push(x,y,s);for(int j=0;j<9;j++){double a=j*49-196;
 double v=mix(jitter(j+1),jitter(j+20+n*11),e(t+j*.05,1));
 double h=31+v*108;rr(a,0,37,h,7,j%2?mint:butter,ink,4);}end();}
void bridge(string h,Words a,Words b,double t,double v,double u,double y=312){
 desk(teal);head(h);row(a,y,t,.23,0);row(b,y+181,v,.22,0);if(T>u)linkTo(226,1047,y+69,42,u);}

