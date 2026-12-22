import json,subprocess as sp, imageio_ffmpeg as ff, math, time
end=json.load(open("work/timing.json"))["end"]
fps=30
def render():
 start=time.monotonic()
 sp.run(['sh','compile'],check=True)
 draw=sp.Popen(['work/draw','1920','0',str(math.ceil(fps*end)),str(fps)],stdout=sp.PIPE)
 sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-s','1920x1080','-pix_fmt','bgra','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','19','-preset','fast','-threads','6','-an','work/final-picture.mp4'],stdin=draw.stdout,check=True)
 assert not draw.wait()
 print('Render time:',time.monotonic()-start)
if __name__=='__main__':render()
