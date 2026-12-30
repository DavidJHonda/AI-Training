from build import *
def check(i):
 w=work(i);m=json.loads((w/'edit.json').read_text());n=m['frames'];cues=list(rows(vtt(i)))
 assert len(cues)==m['cues'] and cues[-1][1]<(n-99)/30
 assert all(len(x.splitlines())<=3 for x in vtt(i).read_text().strip().split('\n\n')[1:])
 assert sha(src(i))==m['source']
 m.update(sha256=sha(out(i)),master=sha(master(i)),captions=sha(vtt(i)))
 for p,width in [(out(i),1280),(master(i),1920)]:
  with av.open(str(p)) as f:
   v=f.streams.video[0];v.thread_count=3
   assert v.frames==n and v.width==width and v.average_rate==30 and len(f.streams.audio)==1
   for j,frame in enumerate(f.decode(v)):
    assert abs(frame.time-j/30)<.001
    if width==1280:
     # Sample the decoded luma plane on every frame to find one-frame islands.
     y=np.frombuffer(frame.planes[0],dtype=np.uint8).reshape(-1,frame.planes[0].line_size)[:720:8,:1280:8].astype('float32')
     if j==0:diff=[];bar=y[-7:]
     else:diff.append(float(np.mean(abs(y-prev))))
     if j<n-99:assert np.abs(y[-7:]-bar).mean()<6,(i,j)
     if j>=n-88:assert diff[-1]<2
     prev=y
   assert j+1==n
  with av.open(str(p)) as f:
   got=[]
   for pkt in f.demux(subtitles=0):
    x=bytes(pkt);l=int.from_bytes(x[:2],'big')
    if l:got.append((float(pkt.pts*pkt.time_base),float((pkt.pts+pkt.duration)*pkt.time_base),' '.join(x[2:2+l].decode().split())))
   assert len(got)==len(cues),(i,len(got),len(cues))
   for (s,b,t),(a,c,u) in zip(got,cues):
    assert abs(s-a)<.002 and abs(b-c)<.002 and u==t,(i,s,b,t,a,c,u)
 m['sceneCuts']=[j+1 for j,d in enumerate(diff) if d>15]
 m['closePairs']=[[a,b] for a,b in zip(m['sceneCuts'],m['sceneCuts'][1:]) if b-a<=6]
 m['guardFrames']=sorted({j for j,h in m['joins'] if j>11}|{j+h for j,h in m['joins'] if h>0}|{n-99})
 a=np.frombuffer(sp.check_output([ff,'-v','error','-i',str(out(i)),'-ar','48000','-ac','2','-vn','-f','f32le','-']),np.float32)
 raw=np.fromfile(w/'audio.raw',np.float32)
 co=np.corrcoef(a[:len(raw):10],raw[::10])[0,1];assert co>.99 and np.max(abs(a[len(raw)+48000:]))<.0001
 m['audioCorrelation']=round(float(co),6)
 (w/'report.json').write_text(json.dumps(m,indent=2));print('PASS',i,n,len(got),m['closePairs'],flush=True)
def guard(i):
 w=work(i);m=json.loads((w/'report.json').read_text());folder=w/'guard'
 sp.run([sys.executable,V/'transition_guard.py',out(i),'--outdir',folder,'--handle','10',*[v for x in m['guardFrames'] for v in ['--boundary',str(x)+':edit']]],stdout=sp.DEVNULL)
 flags=json.loads((folder/'transition-guard.json').read_text())['boundaries']
 assert len(flags)==len(m['guardFrames'])
 print(i,'guard',len(flags),[a['frame'] for a in flags if not a['pass']],flush=True)
def allchecks(i):check(i);guard(i)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(globals()[sys.argv[1]],list(map(int,sys.argv[2:])) or names))
