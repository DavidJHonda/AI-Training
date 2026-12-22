from faster_whisper import WhisperModel
import json,subprocess as sp, imageio_ffmpeg as ff
model=WhisperModel("small.en",device="cpu",compute_type='int8',cpu_threads=5,local_files_only=True)
for i in (1,2):
 file=f'work/raw{i}.wav'
 sp.run([ff.get_ffmpeg_exe(),'-v','error','-y','-i',f'../../Prompts/narration-{i}.mp4','-vn','-ar','48000','-ac','1','-c:a','pcm_s24le',file],check=True)
 s,_=model.transcribe(file,language='en',word_timestamps=True,beam_size=3,initial_prompt='What’s an LLM? Large Language Model. ChatGPT.')
 words=[]
 for seg in s:
  print(i,round(seg.start,2),seg.text,flush=True)
  words.extend((w.start,w.end,w.word) for w in seg.words)
 json.dump(words, open(f'work/words{i}.json','w'))
