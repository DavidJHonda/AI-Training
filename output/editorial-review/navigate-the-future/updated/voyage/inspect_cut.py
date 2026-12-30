from voyage import *
import check
check.work=lambda i:w
check.src=lambda i:source
check.out=lambda i:movie
check.master=lambda i:full
check.vtt=lambda i:webvtt
edges=[(.25,'opening'),(6.1,'street'),(7.25,'street-settled'),(16,'shutters'),(17.33,'rain'),(21.23,'both'),(23,'paper'),(24.2,'paper-settled'),(27.1,'desk'),(27.9,'unroll'),(31.1,'chart'),(36.43,'ink'),(41.53,'serpent'),(48.03,'storm'),(48.9,'storm-settled'),(52.705,'cut'),(52.8,'calm'),(54.35,'calm-settled'),(60.66,'sea'),(61.56,'sea-settled'),(68.3,'fog'),(71.67,'coast'),(73.23,'survey'),(74.27,'chart-settled'),(80.7,'island'),(82.2,'takeaway'),(86.572,'cut'),(86.7,'questions'),(104.13,'close'),(106.3,'line2'),(3296/30,'outro')]
if __name__=='__main__':
 check.check(35)
 m=json.loads((w/'report.json').read_text())
 sp.run([sys.executable,V/'transition_guard.py',movie,'--outdir',w/'guard','--handle','9',*[v for t,label in edges for v in ['--boundary',str(round(t*30))+':'+label]]],stdout=sp.DEVNULL)
 audit=json.loads((w/'guard/transition-guard.json').read_text())
 assert audit['decoded_frames']==m['frames'] and len(audit['boundaries'])==len(edges)
 m['guardFrames']=[a['frame'] for a in audit['boundaries']]
 m['flags']=[a for a in audit['boundaries'] if not a['pass']]
 print('flags',m['flags'])
 m.update(priorSeconds=meta['seconds'],scenePlan=edges,art={p.name:sha(p) for p in D.glob('*.png')})
 (D/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
 data=sp.run([ff,'-hide_banner','-i',movie,'-vn','-af','silencedetect=n=-40dB:d=0.1','-f','null','-'],capture_output=True,check=True).stderr.decode()
 print([(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)',data,re.S) if any(float(a)<=u<=float(b) for u in [.1,52.705,86.572,110])])
 for clip in [movie,full]:
  a=audio(clip);print(clip.name,len(a)/48000,'outro peak',abs(a[3296*1600:]).max())
  assert abs(a[3296*1600:]).max()<.0001
 # compact audit strips for each inspected edit
 montage=Image.new('RGB',(6*178,len(edges)*92),'#fff')
 for j,(t,k) in enumerate(edges):
  im=Image.open(next((w/'guard').glob(f'boundary-{round(t*30):06d}-*.jpg')))
  for col,idx in enumerate([1,6,8,9,12,16]):
   x=idx%8*320;y=idx//8*180
   montage.paste(im.crop((x,y+25,x+320,y+180)).resize((178,87)),(col*178,92*j))
 montage.save(w/'checks.jpg',quality=91)
