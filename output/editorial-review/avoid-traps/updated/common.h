// The original artwork uses y=56..720 for the visible 664px area.
void copyLines(Words s,double x,double y,double z,double width,C c=ink,int face=BOLD,double leading=1.26){
 for(int j=0;j<s.size();j++)txt(s[j],x,y+(j-(s.size()-1)*.5)*z*leading,z,c,face,width);
}
void slip(Words s,double x,double y,double w,C color=white,double z=46,double angle=0,int face=BOLD){
 push(x,y,1,angle);label(0,0,w,z*1.27*s.size()+61,20,color,5,8);
 copyLines(s,0,0,z,w-61,ink,face);end();
}
void thought(Words s,double x,double y,double z,double w,C c=cream,int face=HEAVY){
 for(int j=0;j<s.size();j++)title(s[j],x,y+(j-(s.size()-1)*.5)*z*1.24,z,c,face,w);}
void closeScene(Words a,Words b,double when,C color=indigo){
 bg(color,2);double p=e(when-.14,.52);
 double dy=76*a.size()*.5+74*b.size()*.5+58;
 thought(a,640,376-p*(dy*.5+18*(int(b.size())-int(a.size()))),62,1156);
 if(p>0){push(0,16*(1-p));alpha(p);thought(b,640,376+dy*.5+18*(int(a.size())-int(b.size())),59,1156,butter,SERIF);end();}
}
void point(int n,string s,C bgc=teal){desk(bgc);numberedHeading(n,s,178);}
void say(int n,string s,Words copy,C bgc){
 point(n,s,bgc);slip(copy,640,419,1110,white,49,-1);}
void duo(string name,Words lines,double x,double y,C c,double w=537,double z=40){
 label(x,y,w,300,22,c,5,8);txt(name,x,y-93,43,ink,HEAVY,w-50);
 line(x-w*.45,y-46,x+w*.45,y-46,ink,4);copyLines(lines,x,y+48,z,w-45,ink,BOLD);
}
