from film import *
def revise():
 raw=(W/'detail'/side.name).read_text()
 raw=raw[:raw.index('00:01:25.560 -->')]+"""00:01:25.560 --> 00:01:26.880
Can you help me prove it?

00:01:26.940 --> 00:01:28.220
To a much better one.

00:01:28.580 --> 00:01:31.940
What does the research actually say
about homework and learning?

00:01:32.120 --> 00:01:33.340
Second, specific.

"""+raw[raw.index('00:01:33.960 -->'):]
 raw=raw[:raw.index('00:02:29.620 -->')]+"""00:02:29.620 --> 00:02:31.500
A better open-ended prompt asks,

00:02:31.520 --> 00:02:33.720
what would joining debate add to my week

00:02:33.720 --> 00:02:36.020
and what would I have to give up for it?

00:02:36.260 --> 00:02:37.320
Answers got cheap.

"""+raw[raw.index('00:02:37.580 -->'):]
 def words(s):return ' '.join(li for li in s.splitlines() if li and '-->' not in li).split()
 assert words(raw)==words((W/'detail'/side.name).read_text())
 side.write_text(raw)
def digests(f):
 with av.open(str(f)) as a:
  h=[hashlib.sha256(),hashlib.sha256()]
  for packet in a.demux(a.streams.audio[0],a.streams.video[0]):h[packet.stream.index].update(bytes(packet))
  return [x.hexdigest() for x in h]
if __name__=='__main__':
 revise()
 for f in (movie,root/'questions-matter-1080p.mp4'):
  out=root/'timed.mp4'
  sp.run([F,'-v','error','-y','-i',str(f),'-i',str(side),'-map','0:v','-map','0:a','-map','1:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart',str(out)],check=True)
  assert digests(f)==digests(out)
  out.replace(f)
