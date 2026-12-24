from pathlib import Path
import re,json,base64
here=Path(__file__).resolve().parent
r=here.parents[1]
s=(r/'index.html').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
sub('<base id="course-base" href="/">','<base id="course-base" href="../../">')
sub('new URL("./", location.href).href;', 'new URL("../../", location.href).href;')
sub('<title>Be Smarter Than the Tool</title>','<title>Optional extension · Course preview</title>')
sub('</head>','<style>'+ (here/'extension.css').read_text()+'</style></head>')
sub('"evaluating", "aitips", "choosemodel"]','"evaluating", "aitips"]')
sub('  choosemodel: ChoosingModelSection,','')
sub('  choosemodel: { kicker: "WHAT CAN CHANGE THE ANSWER", label: "When You Need More", icon: "\\uD83E\\uDE9C" },','')
a=s.index('function ChoosingModelSection(props)')
b=s.index('function YourChoicesTryIt()',a)
s=s[:a]+(here/'extension.js').read_text()+'\n'+s[b:]
sub('    E(LessonRule, null),\n    E(NextLessonGate, { onClick: function() { props.completeAndNavigate && props.completeAndNavigate("choosemodel"); }, label: "Next: When You Need More" })','    E(MoreHelp,null),\n    E(LessonRule, null),\n    E(NextLessonGate, { onClick: function() { props.completeAndNavigate && props.completeAndNavigate("openerfoundations"); }, label: "Next: Understand AI" })')
sub('E("strong", null, "Watch the lesson"),','E("strong", null, v===LESSON_VIDEOS.choosemodel ? "Watch the video" : "Watch the lesson"),')
# Reuse the latest local review cuts and read-along captions.
captions={}
for slug,duration in [('when-you-need-more','2:47'),('beyond-the-first-answer','3:52')]:
 src='output/editorial-review/work-with-ai/'+slug+'.mp4'
 s,n=re.subn(r'src: "course-assets/'+slug+'/'+slug+r'\.mp4[^"]*", duration: "[^"]+"','src: "'+src+'", duration: "'+duration+'"',s)
 assert n==1
 captions[src]='data:text/vtt;base64,'+base64.b64encode((r/src).with_suffix('.en.vtt').read_bytes()).decode()
sub('function captionSource(video) {','const previewTracks='+json.dumps(captions)+';\nfunction captionSource(video) {\n  if(previewTracks[video.src])return previewTracks[video.src];')
# Standalone demonstration. All progress and form state live for this tab session only.
s=s.replace('window.localStorage','localStorage').replace('localStorage','previewMemory')
sub('<meta charset="UTF-8">','''<meta charset="UTF-8"><script>
const previewMemory=(()=>{
 const m=new Map([['llm-user-name','Preview']]);
 return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),get length(){return m.size},key:i=>Array.from(m.keys())[i]};
})();
</script>''')
s=re.sub(r'<script defer src="(?:start-course|contact)\.js[^"]+"></script>','',s)
sub('return startSignupDelivery();','return;')
sub('if (!sampleMode) retryPendingCompletionReport();','return;')
sub('  const [storedProgress, setProgress] = useLocalStorage("llm-explorer-progress", {\n    activeSection: "welcome",\n    visited: ["welcome"],\n    completed: [],','''  const [storedProgress, setProgress] = useLocalStorage("llm-explorer-progress", {
    activeSection: "aitips",
    visited: ["aitips"],
    completed: SECTION_GROUPS.find(g=>g.sections.includes("aitips")).sections.filter(x=>x!=="aitips"),''')
sub('function mountCourse() {','''function mountCourse() {
  let attempts=0;
  const spot=()=>{const panel=document.getElementById('more-help');
    if(!panel){if(++attempts<100) requestAnimationFrame(spot);return}
    document.fonts.ready.then(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{
      if(!document.contains(panel))return;
      panel.scrollIntoView({block:"center",behavior:"instant"});
    })));
  };
  requestAnimationFrame(spot);''')
(here/'index.html').write_text(s)

