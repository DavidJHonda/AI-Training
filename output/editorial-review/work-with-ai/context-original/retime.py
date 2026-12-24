from film import *
def revise():
 s=(W/'detail'/side.name).read_text()
 def replace(a,b,text):
  nonlocal s
  i=s.index(a+' -->');j=s.index(b+' -->')
  s=s[:i]+text.strip()+'\n\n'+s[j:]
 replace('00:00:16.640','00:00:24.960',"""00:00:16.640 --> 00:00:19.640
What car should I buy after I graduate
from college?

00:00:19.680 --> 00:00:21.980
When Luke asks, ChatGPT responds,

00:00:22.000 --> 00:00:24.640
you haven't mentioned a strong
vehicle preference,""")
 replace('00:00:45.740','00:00:53.100',"""00:00:45.740 --> 00:00:48.240
and fuel costs fit your
post-college budget.

00:00:48.300 --> 00:00:50.920
Same question, different context,
different answer.

00:00:50.940 --> 00:00:53.100
Different doesn't always mean wrong.""")
 replace('00:01:15.460','00:01:24.967',"""00:01:15.460 --> 00:01:17.140
It has a strict capacity limit

00:01:17.140 --> 00:01:20.390
and it is not a physical storage space
on a hard drive.

00:01:20.700 --> 00:01:24.487
Five specific sources feed information
into this working memory tray.""")
 replace('00:02:41.894','00:02:49.914',"""00:02:41.894 --> 00:02:46.180
Share the relevant material in the chat,
or use the app's tools to make it available.

00:02:46.220 --> 00:02:49.514
And don't assume AI has everything
you said in another chat.""")
 s=s.replace('or use the app\'s tools to make it available.',"or use the app's tools to make it available.").replace("""00:02:41.894 --> 00:02:46.180
Share the relevant material in the chat,
or use the app's tools to make it available.""","""00:02:41.894 --> 00:02:44.020
Share the relevant material in the chat,

00:02:44.020 --> 00:02:46.180
or use the app's tools
to make it available.""")
 orig=(W/'detail'/side.name).read_text()
 def words(x):return " ".join(a for a in x.splitlines() if a and '-->' not in a).split()
 assert words(s)==words(orig.replace('Two of these','Five specific sources feed information into this working memory tray. Two of these'))
 assert max(map(len,s.splitlines()))<=42
 side.write_text(s)
