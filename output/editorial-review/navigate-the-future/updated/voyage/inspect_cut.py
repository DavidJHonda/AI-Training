from voyage import *
import check
check.work=lambda i:w
check.src=lambda i:source
check.out=lambda i:movie
check.master=lambda i:full
check.vtt=lambda i:webvtt
edges=[(t,'scene') for t in [.25,1.6,2.42,6.7,15.95,16.33,21.15,22.25,25,27.8,35.1,36.5,37.6,42.8,48,52.9,55,56.35,58.2,66.5,73.7,78.8,82.48,84.55,87.5,91.905,92,109.44,111.62,115.2]]
if __name__=='__main__':
 check.check(35)
 m=json.loads((w/'report.json').read_text())
 sp.run([sys.executable,V/'transition_guard.py',movie,'--outdir',w/'guard','--handle','9',*[v for t,label in edges for v in ['--boundary',str(round(t*30))+':'+label]]],stdout=sp.DEVNULL)
 audit=json.loads((w/'guard/transition-guard.json').read_text())
 assert audit['decoded_frames']==m['frames'] and len(audit['boundaries'])==len(edges)
 m['guardFrames']=[a['frame'] for a in audit['boundaries']]
 m['flags']=[a for a in audit['boundaries'] if not a['pass']]
 print('flags',m['flags'])
 m.update(priorSeconds=meta['seconds'],scenePlan=edges,art={'voyage.h':sha(D/'voyage.h')})
 (D/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
 data=sp.run([ff,'-hide_banner','-i',movie,'-vn','-af','silencedetect=n=-40dB:d=0.1','-f','null','-'],capture_output=True,check=True).stderr.decode()
 print([(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)',data,re.S) if any(float(a)<=u<=float(b) for u in [.1,52.705,91.905,115.2])])
 for clip in [movie,full]:
  a=audio(clip);print(clip.name,len(a)/48000,'outro peak',abs(a[3456*1600:]).max())
  assert abs(a[3456*1600:]).max()<.0001
 # compact audit strips for each inspected edit
 montage=Image.new('RGB',(6*178,len(edges)*92),'#fff')
 for j,(t,k) in enumerate(edges):
  im=Image.open(next((w/'guard').glob(f'boundary-{round(t*30):06d}-*.jpg')))
  for col,idx in enumerate([1,6,8,9,12,16]):
   x=idx%8*320;y=idx//8*180
   montage.paste(im.crop((x,y+25,x+320,y+180)).resize((178,87)),(col*178,92*j))
 montage.save(w/'checks.jpg',quality=91)
