// The same words stay in place across attention, layers and the meaning map.
void rainy(double when,double second,double link,double strength=1){
 if(T<when)return;
 double p=e(link,1.2);
 double l=73;
 Words w={"The tired","cat","sat on the mat during the May rainstorm."};
 double spans=tw(w[0],45,BOOK)+tw(w[1],45,BOOK)+tw(w[2],45,BOOK)+39;
 double s=min(1.,1155/spans);double x=640-spans*s/2;
 double catX=x+s*(tw(w[0],45,BOOK)+19+tw(w[1],45,BOOK)/2);
 for(int j=0;j<3;j++){
  double width=tw(w[j],45*s,BOOK);
  if(j==1&&p>0){push();alpha(p);rr(catX,154,width+18,54,7,mint);end();}
  plain(w[j],x,154,45*s,j==1&&p>.55?ink:cream,BOOK);
  x+=width+19*s;
 }
 if(T<second)return;
 word("It",444,245,46,butter,BOOK);plain("soon fell asleep.",482,245,46,white,BOOK);
 if(p>0){
  double a=catX,b=444;
  path(a,186);for(int j=1;j<=36;j++){double u=j*p/36;L(mix(a,b,u),186+36*u+28*u*(1-u));}
  stroke(butter,3+strength*3);dot(mix(a,b,p),186+36*p+28*p*(1-p),6+2*strength,butter);
 }
}
