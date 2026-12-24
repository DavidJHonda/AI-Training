void scene(){
 T=sourceTime(T);
 int k=0;
 for(int i=1;i<starts.size();i++)if(T+1e-7>=starts[i])k=i;
 double t=starts[k];push(0,25);draw(k,t);end();
 for(double z:wipes)if(abs(T-z)<.26){
  push(-1160+3590*q((T-z+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
