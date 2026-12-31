// A rectangular detail of two simulated scans. The registration and the
// magnifier both use the same coordinates as the five marks in the parent.
void tissue(bool later){
 push();
 auto box=CGPathCreateWithRoundedRect(CGRectMake(-235,-146,470,292),8,8,nullptr);
 CGContextAddPath(g,box);CGContextClip(g);CGPathRelease(box);
 rect(-237,-148,474,296,0x304563);
 for(int i=0;i<48;i++){
   double y=416*jitter(i+34)-208;
   alpha(.075+.067*jitter(i*32));
   path(-261,y);B(-89,y+155*(jitter(i*51)-.5),28,y+182*(jitter(i*221)-.5),264,y-72+146*jitter(i*76));
   stroke(i%3?0xb5c7dd:0x0a142c,4+27*jitter(i*97));
 }
 for(int i=0;i<151;i++){
   double x=-258+jitter(i+44)*518,y=jitter(i*19)*348-174;
   push(x,y,.7+.4*jitter(i+17),-23+68*jitter(i+74));
   alpha(.09+.12*jitter(i*51));
   oval(0,0,8+jitter(i*77)*35,6+jitter(i*83)*14,i%4?0xa1bada:0x112441);
   end();
 }
 for(int i=0;i<43;i++){
   double y=422*jitter(i*153)-211;
   alpha(.16+.26*jitter(i+81));
   path(-250,y);B(-119,y+173*(jitter(i*93)-.5),44,y+168*(jitter(i*442)-.5),252,y-116+192*jitter(i+103));
   stroke(0xc5d7e8,1.4+2.6*jitter(i*78));
 }
 for(int i=0;i<127;i++){
   double x=jitter(101+i)*450-225,y=jitter(77+i*63)*272-136;
   if(hypot(x-58,y+25)<29)continue;
   alpha(.25+.55*jitter(702+i));dot(x,y,1.7+2.9*jitter(508+i),0xe9eff6);
 }
 if(later){
   alpha(.96);
   for(auto p:vector<pair<int,int>>{{-11,5},{-5,-8},{5,1},{12,-9},{4,12}})
      dot(58+p.first,-25+p.second,4.2,0xf7fbff);
 }
 end();
}
