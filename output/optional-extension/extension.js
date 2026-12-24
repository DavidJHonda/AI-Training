function MoreHelp(){
 const E=React.createElement;
 const [open,setOpen]=useState(false);
 const ref=useRef(null);
 const v=LESSON_VIDEOS.choosemodel;
 const toggle=()=>{
  const container=ref.current;
  if(open)container.querySelectorAll('video').forEach(p=>p.pause());
  setOpen(!open);
  if(!open)requestAnimationFrame(()=>container.scrollIntoView({block:'start',behavior:'instant'}));
 };
 return E("section",{id:"more-help",className:"no-print",ref:ref,"aria-labelledby":"more-title"},
  E("h2",{style:{margin:0}},
   E("button",{className:"more-toggle",type:"button",onClick:toggle,"aria-expanded":open,"aria-controls":"more-content"},
    E("span",{className:"more-labels"},
     E("span",{className:"more-kicker"},"Optional",E("span",{"aria-hidden":true}," · "),E("span",null,v.duration+" video")),
     E("span",{id:"more-title"},"When You Need More"),
     E("span",{className:"more-sub"},"You’ve improved your prompt. What if the answer still falls short?")),
    E("svg",{className:"more-arrow",viewBox:"0 0 24 24",width:22,height:22,fill:"none",stroke:"currentColor",strokeWidth:2,"aria-hidden":true},
       E("path",{d:"m6 9 6 6 6-6",strokeLinecap:"round",strokeLinejoin:"round"})))),
  E("div",{id:"more-content",hidden:!open},
   open?E(React.Fragment,null,
    E(WatchOverview,{video:v,readAlong:true}),
    E("div",{className:"more-guide"},
     E("h3",null,"Back to your lawn care business"),
     E("p",null,"Start with your usual settings. If you’ve given AI the details and still need help, see which options your app offers."),
     E("p",null,E("strong",null,"Model. "),"Does the plan keep ignoring your schedule or budget? Try the same prompt with a more capable model and compare the plans."),
     E("p",null,E("strong",null,"Thinking. "),"Can you fit six lawns into four afternoons and leave Friday open for rain? Give AI more time to work through the schedule, then check it yourself."),
     E("p",null,E("strong",null,"Research. "),"What do local services charge for a similar lawn? Ask for prices from several sources and check what each price includes.")),
    E("details",{className:"more-practice"},
     E("summary",null,"Try it yourself · 6 scenarios"),E(YourChoicesTryIt,null)),
    E("button",{type:"button",className:"more-close",onClick:()=>{toggle();ref.current.querySelector('.more-toggle').focus({preventScroll:true});requestAnimationFrame(()=>ref.current.scrollIntoView({block:'center',behavior:'instant'}))}},"Close optional activity")
   ):null)
 );
}
