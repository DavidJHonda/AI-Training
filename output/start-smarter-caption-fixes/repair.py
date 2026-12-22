"""Rebuild corrected web and master copies using only the approved audio and video streams."""
from pathlib import Path
import hashlib, re, subprocess as sp
import imageio_ffmpeg as ff
here=Path(__file__).resolve().parent
root=here.parents[1]
jobs=[
 ('what-is-ai','what-is-ai-animated-v2/What-Is-AI-v2',56,4305,[
 ('00:01:03.570\nYou see this every day when you get\n\n00:01:03.570 --> 00:01:05.320\na suggested Netflix show,',
  '00:01:03.250\nYou see this every day\n\n00:01:03.250 --> 00:01:05.320\nwhen you get a suggested Netflix show,')]),
 ('whats-an-llm','whats-an-llm-notebook-voice/Whats-an-LLM-NotebookLM',59,4374,[
 ('00:00:05.530','00:00:05.620'),('00:00:05.560','00:00:05.650'),
 ('00:00:45.680','00:00:45.780'),('00:00:45.710','00:00:45.810'),
 ('which leads it to predict the word “lunch.”','which leads it to predict\nthe word “lunch.”')])]
def run(*args):
 return sp.check_output([ff.get_ffmpeg_exe(),'-nostdin','-y','-v','error','-xerror',*args])
def stream_hash(path,stream):
 return run('-i',path,'-map','0:'+stream+':0','-c','copy','-f','hash','-').decode().strip()
def check(vtt,count,frames):
 rows=vtt.strip().split('\n\n')[1:]
 assert len(rows)==count
 def millis(t):
  h,m,s,ms=map(int,re.split('[:.]',t))
  return ((h*60+m)*60+s)*1000+ms
 words=[]; rates=[]; previous=0
 for row in rows:
  t,*lines=row.splitlines()
  a,b=map(millis,t.split(' --> '))
  assert a>=previous and b-a>=990 and b<frames*1000/30-3300,row
  assert 1<=len(lines)<=2 and all(0<len(line)<=42 for line in lines),row
  speed=len(' '.join(lines))*1000/(b-a)
  assert speed <= 24,row
  rates.append(speed)
  previous=b
  words.extend(lines)
 return ' '.join(words),max(rates)
def clean(s):return re.sub(r'00:(?=\d\d:\d\d\.)','',s.strip())
if __name__=='__main__':
 for slug,src,count,frames,changes in jobs:
  base=here.parent/src
  old=base.with_suffix('.en.vtt').read_text()
  new=old
  for a,b in changes:
   assert new.count(a)==1
   new=new.replace(a,b)
  new=new.strip()+'\n'
  words,rate=check(new,count,frames)
  assert words==' '.join(' '.join(block.splitlines()[1:]) for block in old.strip().split('\n\n')[1:])
  print(slug,count,'cues, max cps',round(rate,3),flush=True)
  for suffix in ('-720p',''):
   movie=base.with_name(base.name+suffix+'.mp4')
   out=here/movie.name
   captions=out.with_suffix('.en.vtt')
   captions.write_text(new)
   assert clean(run('-i',movie,'-map','0:s:0','-f','webvtt','-').decode())==clean(old)
   run('-i',movie,'-i',captions,'-map','0:v:0','-map','0:a:0','-map','1:s:0',
       '-c:v','copy','-c:a','copy','-c:s','mov_text','-metadata:s:s:0','language=eng',
       '-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-movflags','+faststart',out)
   assert clean(run('-i',out,'-map','0:s:0','-f','webvtt','-').decode())==clean(new)
   for stream in ('v','a'):
    assert stream_hash(movie,stream)==stream_hash(out,stream)
   report=run('-i',out,'-map','0:v:0','-map','0:a:0','-progress','pipe:1','-f','null','-').decode()
   assert int(re.findall(r'^frame=(\d+)',report,re.M)[-1])==frames
   print(out.name,hashlib.sha256(out.read_bytes()).hexdigest(),out.stat().st_size,frames,'frames, sound and picture unchanged',flush=True)
