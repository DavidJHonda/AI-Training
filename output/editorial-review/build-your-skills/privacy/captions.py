"""Improve caption line breaks without re-encoding the mastered picture or sound."""
from narrated import *
def balanced(line):
 if line.startswith('Even the companies'):return line.replace('AI recommend','AI\nrecommend')
 if line.startswith('Be especially'):return line.replace('with other','with\nother')
 if len(line)<=42:return line
 words=line.split()
 variants=[(' '.join(words[:i]),' '.join(words[i:])) for i in range(1,len(words))]
 def cost(pair):
  a,b=pair
  return abs(len(a)-len(b))+(16 if a.split()[-1].lower() in 'of your an a for on in and the to is'.split() else 0)-(8 if a.endswith(('.','?',',')) else 0)
 return '\n'.join(min((v for v in variants if max(map(len,v))<=42),key=cost))
def rewrap():
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(a)+' --> '+stamp(b)+'\n'+balanced(s) for a,b,s in list(rows(vtt)))+'\n')
 for f in [movie,master]:
  target=w/f.name
  sp.run([ff,'-v','error','-y','-i',f,'-i',vtt,'-map','0:v','-map','0:a','-map','1:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-movflags','+faststart',target],check=True)
  target.replace(f)
if __name__=='__main__':rewrap();validate()
