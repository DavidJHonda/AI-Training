from gaps import *
import subprocess, imageio_ffmpeg, json, pathlib
segments=[
(9,0,5.22,0,"Have you ever wondered what actually happens behind the scenes when you type a message into a chatbot?"),
('live',5.22,20.05,0,"Underneath, AI splits your text into small pieces called tokens. Each token has an embedding, a row of numbers that represents its starting meaning. AI works mathematically, but to make the connections easier to see, we will use whole words."),
(3,26.14,32.95,0,"The surrounding text, the context, shapes and determines what a specific word actually means in practice."),
(8,44.22,55.37,0,"The same word can mean something different in each sentence. Please turn on the light. Here, “light” means brightness. But in “The empty suitcase felt light,” it means not heavy."),
(4,65.69,70.09,0,"A single pronoun can point to entirely different things depending on the sentence."),
(8,58.05,74.08,0,"The cat was thirsty, so it drank the milk. Here, “it” means the cat. But in “The milk was fresh, so the cat drank it,” “it” suddenly refers to the milk. How does the AI know which one you mean? The surrounding words help AI figure out the meaning."),
(8,83.32,90.78,0,"Many earlier AI models read one word at a time. With each new word, they updated a short summary of what came before."),
(7,75.20,81.23,0,"Trace this sentence. The tired cat sat on the mat during the May rainstorm. It soon fell asleep."),
(8,101.48,113.84,.28,"What fell asleep? The cat. Easy for you. But as the model updated its summary, details could fade. By the time it reached “it,” the model could miss that “it” meant the cat."),
(8,119.45,134.48,0,"In 2017, a team of eight researchers at Google published a paper called Attention Is All You Need. It introduced the Transformer architecture, which is the T in ChatGPT. That design became the foundation for modern language models."),
(9,105.40,113.47,.12,"Here’s how a Transformer reads that sentence. Instead of going word by word, it looks at all the words together at the exact same time."),
(8,144.77,149.96,.19,"The Transformer can connect “it” directly to “cat,” even with eight words in between."),
(8,157.71,160.53,.25,"Let’s look at two steps in the design from that paper."),
('live',133.43,139.66,0,"First, attention weighs information from relevant words and blends it into the token’s numbers."),
(8,166.42,172.53,.29,"It identifies “cat” as the primary context, mixing that data directly into the numbers for “it.”"),
(7,162.21,167.76,.19,"Second, transformation. The model refines those newly mixed numbers using learned patterns."),
(7,172.83,176.76,.24,"The surrounding words help AI update each token’s numbers."),
(5,176.73,178.37,.62,"Let’s return to our examples."),
(8,204.74,208.07,0,"“Turn on” tells the system “light” means brightness."),
('live',171.16,174.19,0,"“Empty” establishes “light” as not heavy."),
(8,210.06,216.65,0,"For pronouns, the model asks, who was thirsty? The cat. What did it drink? The fresh milk."),
(8,191.58,199.22,0,"When interpreting sarcasm or idioms, the AI maps how those specific words interact to arrive at the intended meaning."),
(9,197.64,205.87,.05,"But there’s a catch. If the model reads everything at the exact same time, how does it know what order the words were in?"),
('live',212.50,226.32,.38,"The words alone aren’t enough. Their order matters too. Dog bites man and man bites dog. Without positional information, these identical tokens and starting embeddings are completely ambiguous."),
(8,236.80,244.60,0,"Positional encoding applies numerical position stamps to preserve the order. One for dog, two for bites, three for man."),
('live',243.42,255.50,0,"Positional encoding tells the Transformer where every token belongs. Attention is all you need. AI uses relationships between words to help interpret your message.")
]
r=48000
def stamp(sec):
 t=round(sec);return f'{t//60}:{t%60:02d}'
parts=[]; ed=[]; lines=['# Transformer · narration audition','Times mark the start of each passage.']
for n,s,e,p,words in segments:
 a,sr=sf.read(f'raw{n}.wav',start=round(s*r),stop=round(e*r))
 assert sr==r and len(a)==round((e-s)*r)
 rms=np.sqrt(np.mean(a[:len(a)//1440*1440].reshape(-1,1440)**2,axis=1))
 gain=.114/np.mean(rms[rms>.018]**2)**.5
 a*=gain
 fade=np.sin(np.linspace(0,np.pi/2,480))**2
 a[:480]*=fade;a[-480:]*=fade[::-1]
 t=sum(map(len,parts))/r
 parts.extend([a,np.zeros(round(r*p))])
 ed.append(dict(source=n,start=s,end=e,extraPause=p,at=round(t,3),gain=gain,text=words))
 lines.append(f'**{stamp(t)}**  {words}')
 print(stamp(t),n,round(gain,2),round(max(abs(a)),2),words[:22])
full=np.concatenate(parts)
scale=min(1,.88/max(abs(full)))
sf.write('Transformer.wav',full*scale,r,subtype='PCM_24')
print('duration',len(full)/r,'scale',scale,'quiet',gaps(full,81,92))
pathlib.Path('edit.json').write_text(json.dumps(dict(segments=ed,scale=scale,duration=len(full)/r),indent=2,ensure_ascii=False))
pathlib.Path('Transcript.md').write_text('\n\n'.join(lines)+'\n')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-i','Transformer.wav','-b:a','160k','-metadata','title=Transformer — Narration audition','Transformer.mp3'],check=True)
# Small listening copies for the revised transitions.
for label,lo,hi in [('Context',14.98,42.48),('Return-to-the-examples',134.57,147.43)]:
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-ss',str(lo),'-i','Transformer.wav','-t',str(hi-lo),'-b:a','160k',label+'.mp3'],check=True)
