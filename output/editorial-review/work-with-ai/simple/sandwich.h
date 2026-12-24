// Two triangular halves of a sliced sandwich, with cut faces turned toward the camera.
void wedge(double x,double y,double s,double angle){
 push(x,y,s,angle);
 auto layer=[](double y,C top,C side,double h){
   path(-119,y);L(18,y-52);L(115,y);L(115,y+h);L(-119,y+h);paint(side,ink,4);
   path(-119,y);L(18,y-52);L(115,y);L(6,y+33);paint(top,ink,4);
   path(-119,y);L(6,y+33);L(115,y);L(115,y+h);L(6,y+h+33);L(-119,y+h);paint(side,ink,4);
   line(6,y+33,6,y+h+33,ink,3);
 };
 layer(36,cream,0xca7a37,21);
 layer(21,coral,0xcb3c2c,12);
 layer(7,0xffaaa3,0xf68676,14);
 path(-126,-2);L(-84,18);L(-61,13);L(-10,40);L(27,33);L(52,18);L(87,23);L(122,-2);L(85,-30);L(-60,-26);paint(0x6da943,ink,4);
 layer(-25,0xe19c49,0xbd6930,22);
 path(-104,-25);L(17,-70);L(102,-25);L(6,1);paint(0xffe7b7);
 for(int i=0;i<3;i++)line(-57+41*i,-34-9*i,-20+41*i,-15-9*i,0xd4954f,5);
 line(5,-30,5,-100,ink,6);dot(5,-86,14,0x769541,ink,4);dot(9,-90,5,0xc5da70);end();
}
void lunch(){
 oval(0,67,220,62,cream,ink,5);oval(0,60,192,44,sky,ink,3);
 wedge(66,-12,.90,8);wedge(-62,16,.98,-6);
}
