from faster_whisper import WhisperModel
import json
model=WhisperModel("small.en",device="cpu",compute_type='int8',cpu_threads=5,local_files_only=True)
s,_=model.transcribe('work/voice.wav',language='en',word_timestamps=True,beam_size=4,initial_prompt="What Is AI? Spotify, Netflix, Google Maps, Waze, ChatGPT, Claude, and Gemini.")
words=[(w.start,w.end,w.word) for seg in s for w in seg.words]
json.dump(words,open('work/words.json','w'))
for i,(a,b,w) in enumerate(words):print(f'{a:.2f}{w}',end='\n' if i%8==7 else ' ')
