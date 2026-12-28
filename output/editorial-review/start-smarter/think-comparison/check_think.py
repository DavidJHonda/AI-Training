from think import *
import verify,shutil
def check():
 verify.U=N
 verify.original=lambda i:live
 shutil.copyfile(p.bar(5),N/p.bar(5).name)
 info=verify.check(5)
 assert info['cues']==51 and info['frames']==5495
 info.update(captionRoom=True,captionLines=[[0,info['seconds'],1]])
 movie=N/live.name
 for t in [0,17,43,77,84,151,167,178,182]:
  delta=np.abs(np.asarray(grab(movie,t),float)-np.asarray(grab(live,t),float)).mean()
  assert delta<4,(t,delta)
 out=work/'guard'
 times=[85.0333,89.45,92.35,94.63,96.3,98.59,99.09,103.17,105.4,108.24,111.4333,115.71,118.52,125.33,130.43,135.93,140.05,145.73,149.42]
 proc=sp.run([sys.executable,'scripts/video/transition_guard.py',str(movie),'--outdir',str(out),'--handle','10',*[v for t in times for v in ('--boundary',f'{round(t*30)}:scene')]],stdout=sp.DEVNULL)
 result=json.loads((out/'transition-guard.json').read_text())['boundaries']
 assert len(result)==len(times)
 print('Flagged transitions', [b['frame'] for b in result if not b['pass']])
 paths=sorted(out.glob('boundary*.jpg'))
 m=Image.new('RGB',(1440,154*((len(paths)+1)//2)),color='white')
 for j,file in enumerate(paths):m.paste(Image.open(file).resize((720,154)),(j%2*720,j//2*154))
 m.save(work/'guards.jpg',quality=95)
 (N/'manifest.json').write_text(json.dumps(info,indent=2)+'\n')
if __name__=='__main__':check()
