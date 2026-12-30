"""Local Kokoro pickups. Keep the tracker narrator on the evidence and actions."""
from pathlib import Path
import numpy as np, soundfile as sf,onnxruntime as ort,json
D=Path(__file__).resolve().parent
K=Path('output/whats-an-llm-animated/work')
lines={
'right':("First, what could go right?",'fˈɜɹst, wˌʌt kʊd ɡˌO ɹˈIt?'),
'wrong':("Now, what could go wrong? Here’s Geoffrey Hinton.",'nˈW, wˌʌt kʊd ɡˌO ɹˈɔŋ? hˈɪɹz ʤˈɛfɹi hˈɪntən.'),
'second':("Remember that prediction about medicine? Now listen to the very same person.",'ɹɪmˈɛmbɚ ðæt pɹɪdˈɪkʃən əbˌWt mˈɛdəsən? nˌW lˈɪsən tə ðə vˈɛɹi sˈAm pˈɜɹsən.'),
'hope':("And Hinton thinks AI could help doctors spot cancer earlier and save lives.",'ænd hˈɪntən θˈɪŋks ˌA ˈI kʊd hˌɛlp dˈɑktɚz spˌɑt kˈænsɚ ˈɜɹliɚ ænd sˈAv lˈIvz.'),
'ask':("What do these two have in common?",'wˌʌt də ðiz tˈu hæv ɪn kˈɑmən?'),
'both':("Both see enormous benefits. Both see serious risks.",'bˈOθ si ɪnˈɔɹməs bˈɛnəfɪts. bˈOθ si sˈɪɹiəs ɹˈɪsks.'),
'decade':("And neither knows exactly where AI will be in ten years.",'ænd nˈiðɚ nˈOz ɪɡzˈæktli wˌɛɹ ˌA ˈI wɪl bˌi ɪn tˈɛn jˈɪɹz.'),
'poster':("Imagine you’re making a poster for your school’s open mic night.",'ɪmˈæʤɪn jʊɹ mˈAkɪŋ ə pˈOstɚ fɚ jɚ skˈulz ˈOpən mˈIk nˈIt.'),
}
if __name__=='__main__':
 v=json.loads((K/'k-vocab.json').read_text())['vocab']
 opts=ort.SessionOptions();opts.intra_op_num_threads=4
 m=ort.InferenceSession(str(K/'kokoro.onnx'),opts,providers=['CPUExecutionProvider'])
 for name,(txt,ipa) in lines.items():
  if (D/(name+'.wav')).exists() and name!='second':continue
  ids=[v[x] for x in ipa]
  st=np.mean([np.fromfile(K/(n+'.bin'),np.float32).reshape(-1,256)[len(ids)] for n in ['af_heart','af_sarah']],axis=0)
  y=m.run(None,dict(input_ids=np.array([[0]+ids+[0]],'int64'),style=st[None],speed=np.array([.97],np.float32)))[0].ravel()
  sf.write(D/(name+'.wav'),y,24000); print(name,len(y)/24000)
