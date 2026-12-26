// Keep the active turn in the center. A speaker change hands the space to the reply.
void exchange(){
 desk(pine);
 heading(1,"Thought partner");
 if(T<64.48){
  conversation(true,404,58.55,{"I’d like to earn money this summer by starting","a small business. Can we talk through what","might fit me?"},45,1140,640);
 }else if(T<70.25){
  Lines l={"What are you already good at?"};
  if(T>=66.93)l={"What are you already good at? And what problems","do people around you regularly need help solving?"};
  conversation(false,404,64.48,l,45,1150,640);
 }else if(T<74.36){
  conversation(true,404,70.27,{"I’m good with dogs and teaching","younger kids math."},50,1040,640);
 }else{
  conversation(false,404,74.36,{"That gives us three realistic directions."},47,1110,640);
 }
}
