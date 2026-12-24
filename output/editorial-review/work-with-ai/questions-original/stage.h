void scene(){
 const double now=T;
 int f=lround(T*30);
 push();
 if(f<1888){
  int k=0;
  for(int i=1;i<12;i++)if(now+1e-7>=starts[i])k=i;
  draw(k,starts[k]);
 }else if(f<1978){T=81.9+now-1888./30;draw(14,81.9);}
 else if(f<2196){T=111.38+now-1978./30;draw(19,111.38);}
 else if(now<156.24)qualities();
 else ending("Answers got cheap.","Questions didn’t.","Ask the next better question.",156.26);
 end();T=now;
 for(double at:{19.,31.5,44.5,57.2,1978./30,73.2,92.12,117.6,139.2,156.26}){
  if(abs(now-at)<.26){
   push(-1160+3590*q((now-at+.26)/.52),360,1,12);
   rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
  }
 }
}
