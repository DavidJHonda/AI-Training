#pragma once
// One example stays fixed while the operation below it changes.
void boxedPassage(double p, double expand=1, bool showIt=true, bool trace=false){
 const string left="The tired",noun="cat",right="sat on the mat during the May rainstorm.";
 const string pron="It",tail="soon fell asleep.";
 const double z=45,space=16;
 double scale=min(1.,1142/(tw(left,z,BOOK)+tw(noun,z,BOOK)+tw(right,z,BOOK)+2*space));
 double sz=z*scale,gap=space*scale;
 double x=640-(tw(left,sz,BOOK)+tw(noun,sz,BOOK)+tw(right,sz,BOOK)+2*gap)/2;
 double cat=x+tw(left,sz,BOOK)+gap+tw(noun,sz,BOOK)/2;
 double it=640-(tw(tail,46,BOOK)+18)/2;
 rr(640,219+40*expand,1212,76+80*expand,18,0xffffff);
 if(p>0){
  push();alpha(p);rr(cat,219,tw(noun,sz,BOOK)+17,49,7,mint);end();
 }
 if(showIt)rr(it,298,tw(pron,46,BOOK)+19,51,7,butter);
 plain(left,x,219,sz,ink,BOOK);
 word(noun,cat,219,sz,ink,BOOK);
 plain(right,cat+tw(noun,sz,BOOK)/2+gap,219,sz,ink,BOOK);
 if(!showIt)return;
 word(pron,it,298,46,ink,BOOK);
 plain(tail,it+tw(pron,46,BOOK)/2+18,298,46,ink,BOOK);
 if(p>0){
  auto height=[](double u){return 243+30*u+20*u*(1-u);};
  path(cat,243);
  for(int j=1;j<=36;j++){double u=p*j/36;L(mix(cat,it,u),height(u));}
  stroke(teal,6);
  dot(mix(cat,it,p),height(p),7,teal);
  if(trace&&T>148&&T<151.67){
   double u=1-e(148.38,1.2);
   dot(mix(cat,it,u),height(u),10,coral,ink,2);
  }
 }
}
