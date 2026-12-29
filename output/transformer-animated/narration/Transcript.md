# Transformer · narration audition

Times mark the start of each passage.

**0:00**  Have you ever wondered what actually happens behind the scenes when you type a message into a chatbot?

**0:05**  Underneath, AI splits your text into small pieces called tokens. Each token has an embedding, a row of numbers that represents its starting meaning. AI works mathematically, but to make the connections easier to see, we will use whole words.

**0:20**  The surrounding text, the context, shapes and determines what a specific word actually means in practice.

**0:27**  The same word can mean something different in each sentence. Please turn on the light. Here, “light” means brightness. But in “The empty suitcase felt light,” it means not heavy.

**0:38**  A single pronoun can point to entirely different things depending on the sentence.

**0:42**  The cat was thirsty, so it drank the milk. Here, “it” means the cat. But in “The milk was fresh, so the cat drank it,” “it” suddenly refers to the milk. How does the AI know which one you mean? The surrounding words help AI figure out the meaning.

**0:58**  Many earlier AI models read one word at a time. With each new word, they updated a short summary of what came before.

**1:06**  Trace this sentence. The tired cat sat on the mat during the May rainstorm. It soon fell asleep.

**1:12**  What fell asleep? The cat. Easy for you. But as the model updated its summary, details could fade. By the time it reached “it,” the model could miss that “it” meant the cat.

**1:25**  In 2017, a team of eight researchers at Google published a paper called Attention Is All You Need. It introduced the Transformer architecture, which is the T in ChatGPT. That design became the foundation for modern language models.

**1:40**  Here’s how a Transformer reads that sentence. Instead of going word by word, it looks at all the words together at the exact same time.

**1:48**  The Transformer can connect “it” directly to “cat,” even with eight words in between.

**1:53**  Let’s look at two steps in the design from that paper.

**1:56**  First, attention weighs information from relevant words and blends it into the token’s numbers.

**2:02**  It identifies “cat” as the primary context, mixing that data directly into the numbers for “it.”

**2:09**  Second, transformation. The model refines those newly mixed numbers using learned patterns.

**2:15**  The surrounding words help AI update each token’s numbers.

**2:19**  Let’s return to our examples.

**2:21**  “Turn on” tells the system “light” means brightness.

**2:24**  “Empty” establishes “light” as not heavy.

**2:27**  For pronouns, the model asks, who was thirsty? The cat. What did it drink? The fresh milk.

**2:34**  When interpreting sarcasm or idioms, the AI maps how those specific words interact to arrive at the intended meaning.

**2:42**  But there’s a catch. If the model reads everything at the exact same time, how does it know what order the words were in?

**2:50**  The words alone aren’t enough. Their order matters too. Dog bites man and man bites dog. Without positional information, these identical tokens and starting embeddings are completely ambiguous.

**3:04**  Positional encoding applies numerical position stamps to preserve the order. One for dog, two for bites, three for man.

**3:12**  Positional encoding tells the Transformer where every token belongs. Attention is all you need. AI uses relationships between words to help interpret your message.
