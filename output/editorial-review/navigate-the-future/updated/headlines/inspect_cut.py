from headlines import *
import check
check.work=lambda i:w
check.src=lambda i:source
check.out=lambda i:movie
check.master=lambda i:full
check.vtt=lambda i:webvtt
markers=json.loads((w/'edit.json').read_text())['markers']
edges=sorted([(v,k) for k,v in markers.items() if v>0]+[(x,'scene') for x in [.75,3.7,7.2,10.58,15.43,32.3,37.55,52.38,57.3,59.02,61.45,74,82.57,100.67,109.1,112.5,117.8,122,125.37,128.37,132.78,137.38,138.61,142.52,146.39,153.41]])
if __name__=='__main__':
 check.check(36)
 m=json.loads((w/'report.json').read_text())
 sp.run([sys.executable,V/'transition_guard.py',movie,'--outdir',w/'guard','--handle','9',*[v for t,label in edges for v in ['--boundary',str(round(t*30))+':'+label]]],stdout=sp.DEVNULL)
 audit=json.loads((w/'guard/transition-guard.json').read_text())
 assert audit['decoded_frames']==m['frames'] and len(audit['boundaries'])==len(edges)
 m['guardFrames']=[a['frame'] for a in audit['boundaries']]
 m['flags']=[a for a in audit['boundaries'] if not a['pass']]
 print('flags',m['flags'])
 m.update(priorSeconds=meta['seconds'],scenePlan=edges,art={p.name:sha(p) for p in [D/'headlines.h']+list(D.glob('*.jpg'))})
 (D/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
 data=sp.run([ff,'-hide_banner','-i',movie,'-vn','-af','silencedetect=n=-40dB:d=0.1','-f','null','-'],capture_output=True,check=True).stderr.decode()
 print([(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)',data,re.S) if any(float(a)<=u<=float(b) for u in markers.values())])
 for clip in [movie,full]:
  a=audio(clip);print(clip.name,len(a)/48000,'outro peak',abs(a[(m['frames']-99)*1600:]).max())
  assert abs(a[(m['frames']-99)*1600:]).max()<.0001
 # compact audit strips for each inspected edit
 montage=Image.new('RGB',(6*178,len(edges)*92),'#fff')
 for j,(t,k) in enumerate(edges):
  im=Image.open(next((w/'guard').glob(f'boundary-{round(t*30):06d}-*.jpg')))
  for col,idx in enumerate([1,6,8,9,12,16]):
   x=idx%8*320;y=idx//8*180
   montage.paste(im.crop((x,y+25,x+320,y+180)).resize((178,87)),(col*178,92*j))
 montage.save(w/'checks.jpg',quality=91)
