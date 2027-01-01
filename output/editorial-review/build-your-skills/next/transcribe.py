from faster_whisper import WhisperModel
from pathlib import Path
import json,hashlib,av
p=Path("Prompts/what's next-narration.wav");o=Path(__file__).parent
print(hashlib.sha256(p.read_bytes()).hexdigest(),av.open(str(p)).duration/1e6,flush=True)
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=5,local_files_only=True)
seg,_=m.transcribe(str(p),word_timestamps=True,language='en',beam_size=4,condition_on_previous_text=False)
words=[]
for s in seg:
 print(s.start,s.text,flush=True)
 words.extend([[w.start,w.end,w.word.strip()] for w in s.words])
(o/'words.json').write_text(json.dumps(words))
(o/'asr.txt').write_text(' '.join(w[2] for w in words))
