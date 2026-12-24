from film import *
def revise():
 s=(W/'detail'/side.name).read_text()
 s=s.replace("Move 3","Move three").replace('Move 4','Move four').replace('lacrosse\nChampionship','lacrosse\nchampionship').replace('State Championship','state championship')
 s=s.replace('00:00:47.720 --> 00:00:51.160\nWhat should my essay opening do? Compare\nthat to a better approach.', '''00:00:47.720 --> 00:00:49.500
What should my essay opening do?

00:00:49.500 --> 00:00:51.160
Compare that to a better approach.''')
 s=s[:s.index('00:01:18.220 -->')]+'''00:01:18.220 --> 00:01:20.480
A better prompt provides
the exact material.

00:01:20.480 --> 00:01:22.900
Here is my opening paragraph.

00:01:23.360 --> 00:01:26.080
Here is the essay question I'm answering.

00:01:26.080 --> 00:01:28.180
What is unclear or generic?

'''+s[s.index('00:01:28.780 -->'):]
 s=s[:s.index('00:02:23.640 -->')]+'''00:02:23.640 --> 00:02:26.720
Help me shape a strong thesis
for a 5-page paper

00:02:26.720 --> 00:02:29.600
on how the Space Race reflected
Cold War tensions.

00:02:29.600 --> 00:02:31.360
Let's work on the thesis first.

'''+s[s.index('00:02:32.380 -->'):]
 import textwrap
 side.write_text('\n\n'.join([b if '-->' not in b else b.split('\n',1)[0]+'\n'+textwrap.fill(' '.join(b.splitlines()[1:]),42) for b in s.strip().split('\n\n')])+'\n')
