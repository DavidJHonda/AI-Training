from plan import *
def adjust(i,c):
 def index(start):
  return next(j for j,r in enumerate(c) if r[2].startswith(start))
 if i==29:
  k=index('Say you ask an AI')
  c[k:k+2]=[[90.76,94.02,'Say you ask an AI to generate a list of\nsuccessful entrepreneurs.'],[94.09,96.21,'It prints out 10 names.'],[99.37,102.96,'But as you read through them, you notice\nthey are all tech founders.']]
 if i==34:
  k=index('Think about how you would')
  c[k][2]='Think about how you would verify it.'
  c.insert(k+1,[mapped(i,135.17),mapped(i,136.32),'You go back to the source trail.'])
 if i in (43,50,53):
  for r in c:
   if r[2].startswith(('a 750-word','curiosity acts','curiosity kills','a citizen hands')):r[2]=r[2][0].upper()+r[2][1:]
 if i==48:
  c.append([134.45,138.09,'[On screen] Maya caught the mismatch.\nThanks for speaking up!'])
 if i==49:
  k=index('enough.')
  c[k-1:k+1]=[[55.28,58.08,'It is a habit of thinking that kicks in'],[58.08,c[k][1],"whenever a standard answer\nsimply isn’t enough."]]
  k=index('attention moves')
  c[k][2]='These four habits widen your options.'
  c.append([mapped(i,174.46),mapped(i,175.91),'attention moves elsewhere.'])
 if i==51:
  c.append([176.91,182.88,'[On screen] This week I’ll make ___ for\n___ and ask ___ for feedback.'])
 c.sort()
 return c

