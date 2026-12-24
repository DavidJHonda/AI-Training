from project import *
from faster_whisper import WhisperModel
model=WhisperModel("small.en",device="cpu",compute_type='int8',cpu_threads=4,local_files_only=True)
for i in range(10):
 slug,d,src,stem=project(i)
 seg,_=model.transcribe(str(d/'source.wav'),language='en',word_timestamps=True,beam_size=2,initial_prompt=names[i]+' NotebookLM, ChatGPT, Gemini Notebook. AI.')
 words=[(w.start,w.end,w.word) for part in seg for w in part.words]
 (d/'words.json').write_text(json.dumps(words))
 print(slug,len(words),flush=True)
