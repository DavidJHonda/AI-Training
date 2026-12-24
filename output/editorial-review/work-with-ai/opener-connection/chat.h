// Return to the opening study task. Keep the two students in the same
// positions as the two phones. Show the requests before the results.
void comparison(){
 double t=T-110;
 bg(fog);
 heading("Same AI, different results");
 for(int k:{0,1}){
   double x=42+613*k;
   small(k?"STUDENT B":"STUDENT A",x+10,202);
   say(true,236,k?Lines{"Quiz me on mitosis.","Ask one question at a time."}:Lines{"Help me study.",""},110.08+k*.38,x,578,33);
   if(t>1.35 && t<2.83+.3*k){
    for(int n=0;n<3;n++)dot(x+240+32*n,483,7+2*sin(6*t-n),jade);
   }
   say(false,428,k?Lines{"In which stage do chromosomes","line up in the middle of the cell?"}:Lines{"Try flashcards. Review","your notes."},112.83+.3*k,x,578,30);
   // Return attention to the instruction that led to an actual quiz.
   if(k && t>4.03)line(x+27,374,x+27+439*e(114.03,.56),374,penblue,4);
 }
}
