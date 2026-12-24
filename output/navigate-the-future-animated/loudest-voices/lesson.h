void choices(double t,double u,string a,string b){desk(indigo);head("Where to put your energy");tile(346,288,"Stay informed",514,peach);tile(923,288,"Take action",514,mint);enter(346,426,t);tile(0,0,a,514);end();if(T>u){enter(923,426,u);tile(0,0,b,514,butter);end();cursor(1070-125*e(u,.7),557-86*e(u,.7),.92);}}
vector<double> starts={0,4.82,10.5,15.4,22.9,27,34.8,40.6,46.64,51,56.8,61.66,73.34,78.5,86.74,93.54,97.5,103.1,110.56,115.18,123.42,131.44,138.74,148.7,156.68,166.94},wipes={27,61.66,103.1};
void draw(int k,double t){switch(k){
case 0:{slide("Everyone’s","weighing in.","Predictions about AI",t);beam(927,356,1,t);}break;
case 1:{desk(teal);head("Opinions everywhere");handset(279,401,.81,"Your feed",{"AI is amazing!","Danger ahead"},t,mint);monitor(637,408,.59,"Evening news","AI update",6.3);handset(1003,401,.81,"Family chat",{"Did you see?","Thoughts?"},8,butter,6);}break;
case 2:{statement("Whose predictions","carry weight?","Start with the builders.",13);}break;
case 3:{slide("Inside the","AI labs","Same data",t,teal);motor(925,372,1,t);}break;
case 4:{pairT("Two very different takes","Dario Amodei",{"The optimist"},"Geoffrey Hinton",{"The worrier"},t,t+.35);}break;
case 5:{desk(indigo);card(354,361,535,342,"Dario Amodei",{"Helped build GPT-2","and GPT-3","Runs Anthropic"},t,mint,-2,1.6);motor(927,367,.84,t);band("The optimist",33);}break;
case 6:{slide("Biology &","medicine","Amodei’s prediction",t,teal);lab(909,384,1.2,t);}break;
case 7:{desk(teal);head("How fast could progress happen?");tile(339,341,"50 to 100 years",493);linkTo(588,683,344,0,42);if(T>43.4){enter(931,345,43.4);tile(0,0,"5 to 10 years",451,butter);end();}band("Amodei’s prediction",41.3);}break;
case 8:{slide("Even an","optimist…","…sees danger.",t,grape);caution(928,377,1.23,t);}break;
case 9:{statement("Enormous power.","Are we ready to use it?","Amodei’s concern",53,dark);}break;
case 10:{desk(grape);head("Can our systems handle it?");row({"Social","Political","Technological"},360,t,.85);band("A question of maturity",59);}break;
case 11:{desk(indigo);beam(322,361,.93,t);card(921,373,548,338,"Geoffrey Hinton",{"The worrier","Nobel Prize winner","Left Google to speak up"},t,peach,1,3.2);}break;
case 12:{slide("A system","with goals","Hinton’s concern",t,grape);motor(925,379,.89,t);}break;
case 13:{desk(grape);head("What else might it pursue?");tile(297,381,"Goal we set",402);for(int j=-1;j<2;j++)if(T>=80+j*.6){double y=369+108*j;line(505,381,733,y,butter,7);enter(934,y,80+j*.6);tile(0,0,"Other goal?",400,lav);end();}band("We may not know.",83.8);}break;
case 14:{slide("A possible","benefit","Earlier cancer detection",87.9,teal);verifyT(914,367,.99,t);}break;
case 15:{statement("Earlier detection","could save lives.","Hinton sees promise, too.",t,teal);}break;
case 16:{pairT("Look where they overlap","The optimist",{"Sees serious risks"},"The worrier",{"Sees real benefits"},t,99,"Both views can coexist.",101,grape);}break;
case 17:{statement("What will AI do?","What can I do?","Focus on what’s in your hands.",105.65);}break;
case 18:{desk(indigo);head("Where to put your energy");tile(346,288,"Stay informed",514,peach);tile(923,288,"Take action",514,mint);band("What can you control?",112);}break;
case 19:{choices(t,118.4,"Future jobs","Go deep in a subject");}break;
case 20:{choices(t,126.55,"Speed of change","Stay curious");}break;
case 21:{choices(t,134.25,"AI output","Practice original ideas");}break;
case 22:{choices(t,142.5,"Other people’s choices","How you collaborate");}break;
case 23:{choices(t,152.5,"The next headline","Make something real");}break;
case 24:{pairT("Your choices still matter","Stay informed",{"Jobs, tools, headlines"},"Take action",{"Learn, practice, build"},t,t+.45,"Put your energy here →",162.9,indigo);}break;
case 25:{ending("Build skill and judgment.","You get to decide","what you do next.",168.7);}break;
}}
