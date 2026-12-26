void ending(string a,string b,string c,double t){
 bg(dark,2);
 double rise=e(t+1.22,.53);
 push(640,353-66*rise,1+.034*e(t,6),-2);
 title(a,0,-50,76,cream,HEAVY,1130);
 title(b,0,50,78,butter,SERIF,1134);end();
 reveal(c,640,461,min(1130.,tw(c,44,HEAVY)+83),t+1.75,mint,0,44);
}
