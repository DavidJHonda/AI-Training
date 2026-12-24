from pathlib import Path
import re,hashlib,json,subprocess as sp,sys,shutil,av
import imageio_ffmpeg
R=Path.cwd()
D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
def run(*a):sp.run(list(map(str,a)),check=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def stamp(t):
 n=round(t*1000)
 return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def sec(s):return sum(60**i*float(x) for i,x in enumerate(s.split(':')[::-1]))
# Original frame numbers, first retained frame on left of each interval.
cases={
 11:('questions-matter',[(0,2557),(3336,6697)]),
 14:('evaluation-matters',[(0,753),(1312,7017)]),
 2:('why-learn-ai',[(0,3465),(4054,4853)]),
 32:('flattery-trap',[(0,7143)]),
 40:('where-will-ai-land',[(0,2833),(2963,4731),(5436,7946)])}
def captions(p,target,parts):
 cues=re.findall(r'([\d.:]+) --> ([\d.:]+)\n(.+?)(?=\n\n|$)',p.read_text().strip(),re.S)
 result='WEBVTT\n\n'; offset=0;prev=0
 for a,b in parts:
  for l,r,s in cues:
   x,y=sec(l),sec(r)
   if x>=b/30 or y<=a/30 or min(y,b/30)-max(x,a/30)<.25:continue
   if 'But pretending' in s:s='A multi-step plan might simply\nbe unworkable.'
   if s.startswith('compare what creators'):s='C'+s[1:]
   begin=max(a/30,x)+(offset-a)/30;end=min(b/30,y)+(offset-a)/30
   assert begin>=prev-.00001 and end-begin>=.45,(x,y,s,begin,end)
   result+=stamp(begin)+' --> '+stamp(end)+'\n'+s+'\n\n';prev=end
  offset+=b-a
 target.write_text(result.rstrip()+"\n")
def custom(d):
 w=D/'houston';w.mkdir(exist_ok=True)
 src=(d/'lesson.h').read_text().replace('Four surprises','Three surprises').replace('"GPS","Cane toads","Freeways"','"GPS","Freeways"').replace('98.94);','97.15);').replace('"Change the environment.","What happens next?","Two more surprises."','"A surprise can also","make a problem worse.","What if we add more lanes?"').replace('4    Houston','3    Houston').replace('178.16,182.1','181.2,183.7').replace('e(t,3));}break;','e(t,2.2));}break;')
 (w/'lesson.h').write_text(src);shutil.copy2(d/'bar.png',w)
 sp.run(['sh','compile',str(w)],cwd=d.parent,check=True)
 def render(key,first,last):
  f=w/(key+'.mkv')
  with sp.Popen(['./draw','1920',str(first/30),str(last-first),'30'],cwd=w,stdout=sp.PIPE) as draw:
   sp.run([F,'-v','error','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','bgra','-r','30','-i','pipe:0','-pix_fmt','yuv420p','-c:v','libx264','-threads','4','-crf','0','-preset','ultrafast',str(f)],stdin=draw.stdout,check=True)
   assert draw.wait()==0
  return f
 return [render('three',2833,2995),render('bridge',4599,4731),render('traffic',5436,5594)]
def build(i):
 slug,parts=cases[i];src=next(Path('output').glob('*-animated/'+slug+'/*-v1.mp4')).resolve();d=src.parent
 orig=src.with_name(src.stem+'-720p.mp4')
 dest=src.with_name(src.stem[:-1]+'2.mp4');web=dest.with_name(dest.stem+'-720p.mp4')
 vtt=dest.with_suffix('.en.vtt')
 captions(src.with_suffix('.en.vtt'),vtt,parts);shutil.copy2(vtt,web.with_suffix('.en.vtt'))
 title=av.open(str(src)).metadata.get('title',slug)
 n=sum(b-a for a,b in parts)
 print(slug,n,'frames before any new outro',flush=True)
 report={'slug':slug,'source':str(src.relative_to(R)),'original_web':sha(orig),'master':sha(src),'spans':parts,'output':str(web.relative_to(R)),'frames':n+(99 if i==32 else 0)}
 common=[F,'-hide_banner','-loglevel','error','-y','-threads','4','-i',src]
 if i==32:
  more=['-i',src,*course_outro.ffmpeg_args(n,1920,1080,captions=str(vtt))]
 else:
  more=['-i',vtt];graph=[]
  if i==40:
   for clip in custom(d):more+=['-i',clip]
   # Replace intro, physical-environment bridge, and Houston number with identically styled animation.
   video=[(0,0,2833),(2,0,162),(0,3125,4599),(3,0,132),(4,0,158),(0,5594,7946)]
  else:video=[(0,a,b) for a,b in parts]
  for j,(inp,a,b) in enumerate(video):
   if i==11 and j==1:a+=12
   extra=(12 if i==11 else 21 if i==14 else 0) if j==0 else 0
   if i==14 and j==0:b-=21;extra+=3
   if i==14 and j==1:a+=3
   graph.append(f'[{inp}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop={extra},settb=1/30,setpts=N,setsar=1[v{j}]')
  graph.append(''.join(f'[v{j}]' for j in range(len(video)))+f'concat=n={len(video)}:v=1:a=0,settb=1/30,setpts=N[v]')
  for j,(a,b) in enumerate(parts):
   fade=(f',afade=t=in:d=0.004' if j else '')+(f',afade=t=out:st={(b-a)/30-.008}:d=.008' if j<len(parts)-1 else '')
   graph.append(f'[0:a]atrim=start_sample={1600*a}:end_sample={1600*b},asetpts=PTS-STARTPTS'+fade.replace('d=.008','d=0.008')+f'[a{j}]')
  graph.append(''.join(f'[a{j}]' for j in range(len(parts)))+f'concat=n={len(parts)}:a=1:v=0,apad,atrim=end_sample={1600*n}[a]')
  more+=['-filter_complex',';'.join(graph),'-map','[v]','-map','[a]','-map','1:s:0','-c:s','mov_text','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']
 run(*common,*more,'-c:v','libx264','-crf','17','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-r','30','-c:a','aac','-ar','48000','-ac','2','-b:a','224k','-disposition:s:0','0','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-metadata','title='+title,'-movflags','+faststart',dest)
 assert av.open(str(dest)).streams.video[0].frames==report['frames']
 print(slug,'web',flush=True)
 run(F,'-v','error','-y','-threads','4','-i',dest,'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','5','-preset','veryfast','-movflags','+faststart',web)
 assert av.open(str(web)).streams.video[0].frames==report['frames']
 report.update(sha=sha(web),vtt=sha(vtt))
 (D/(slug+'.json')).write_text(json.dumps(report,indent=2))
 print(slug,'done',flush=True)
if __name__=='__main__':
 for i in sys.argv[1:]:build(int(i))
