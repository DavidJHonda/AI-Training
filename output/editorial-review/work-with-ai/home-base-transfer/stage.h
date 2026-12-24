// Frames from the preceding review. Keep its animated beats in sync through all four cuts.
void scene(){
 const int f=lround(T*30);
 int r=f+(f>=1826?214:0)+(f>=2498?21:0)+(f>=4268?198:0)+(f>=4711?90:0);
 // Continue the magnifier's sweep through the single-word edit.
 double raw=r/30.;
 T=raw+(r>=4980?223:(r>=2040?101:0))/30.;
 if(f>=2378 && f<2514)T=90.5+(95.-90.5)*(f-2378)/136.;
 int k=0;
 for(int i=1;i<starts.size();i++)if(T+1e-7>=starts[i])k=i;
 if(r>=4980 && k==29)k=30;
 push();draw(k,starts[k]);end();
 for(int z:{628,1404,1826,2378,2904,3417,4149,4711})if(abs(f-z)<=8){
  push(-1160+3590*q(((f-z)/30.+.26)/.52),360,1,12);
  rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
