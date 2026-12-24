from build import *
s='where-will-ai-land'
p=D/(s+'.json')
record=json.loads(p.read_text())
master=Path(record['source']);web=Path(record['output'])
dest=master.with_name(master.stem[:-1]+'2.mp4')
for inp in [dest,web]:
 vtt=inp.with_suffix('.en.vtt')
 vtt.write_text(vtt.read_text().replace('00:01:34.447 -->','00:01:34.700 -->'))
 target=D/inp.name
 graph='[1:a]atrim=end_sample=4532800,afade=t=out:st=94.42:d=0.01,asetpts=PTS-STARTPTS,apad=pad_len=12800[a];[1:a]atrim=start_sample=4753600:end_sample=7569600,asetpts=PTS-STARTPTS,afade=t=in:d=0.003,afade=t=out:st=58.655:d=0.009[b];[1:a]atrim=start_sample=8697600:end_sample=12713600,asetpts=PTS-STARTPTS,afade=t=in:d=0.004[c];[a][b][c]concat=n=3:v=0:a=1,apad,atrim=end_sample=11377600[out]'
 run(F,'-v','error','-y','-i',inp,'-i',master,'-i',vtt,'-filter_complex',graph,'-map','0:v','-map','[out]','-map','2:s','-c:v','copy','-c:a','aac','-b:a','224k','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-movflags','+faststart',target)
 target.replace(inp)
record.update(sha=sha(web),vtt=sha(vtt),audio_adjustment="First join resumes on Compare at source 99.033, extending the preceding silence by 8 frames.")
p.write_text(json.dumps(record,indent=2))
