## UNDERSTAND AI

# Transformer

When you type a message to ChatGPT, you use words, and it responds with words. Underneath, AI splits your text into small pieces called tokens. Each token has an embedding, a row of numbers that represents its starting meaning.

These two examples show how the surrounding words, or context, shape meaning. AI works with tokens, but we’ll use whole words to make the connections easier to see.

### Board 1: Two Problems Context Must Solve

**Image file:** `transformer-context-problems.jpg`

![Two Problems Context Must Solve](transformer-context-problems.jpg)

**Teaching content:**

The first problem is different meanings. The same word can mean something different in each sentence.

“Please turn on the light.” Here, “light” means brightness.

“The empty suitcase felt light.” This time, “light” means “not heavy.”

How does AI know which meaning you mean? The surrounding words give it clues.

The second problem is pronouns. The same pronoun can point to different things.

“The cat was thirsty, so it drank the milk.” Here, “it” means the cat.

“The milk was fresh, so the cat drank it.” Now “it” means the milk.

How does AI know what “it” refers to?

The surrounding words help AI figure out the meaning.

## Why this was hard for AI

Many earlier AI models read one word at a time.

With each new word, they updated a short summary of what came before.

Try this.

### Board 2: How Earlier AI Read Text

**Image file:** `transformer-before-transformers.jpg`

![How Earlier AI Read Text](transformer-before-transformers.jpg)

**Teaching content:**

The tired cat sat on the mat during the May rainstorm. It soon fell asleep.

What fell asleep? The cat.

## Keeping track of the cat

Easy for you. But as the model updated its summary, details could fade.

By the time it reached “it,” the model could miss that “it” meant the cat.

## The breakthrough

Then, in 2017, eight researchers at Google published a paper called Attention Is All You Need.

It introduced the Transformer. That’s the T in ChatGPT.

That design became the foundation for modern language models.

Let’s go back to our cat to see what changed.

The Transformer can look at all the words in your message together.

### Board 3: How a Transformer Reads

**Image file:** `transformer-how-transformer-reads.jpg`

![How a Transformer Reads](transformer-how-transformer-reads.jpg)

**Teaching content:**

The Transformer can connect “it” directly to “cat,” even with eight words in between.

## How the design works

Let’s look at two steps in the design from that paper.

### Board 4: How Context Changes the Numbers

**Image file:** `transformer-attention-transformation.jpg`

![How Context Changes the Numbers](transformer-attention-transformation.jpg)

**Teaching content:**

First, attention. Which words give us the best clues about “it”? Here, “cat” is a big clue.

Attention weighs those clues and mixes that information into the numbers for “it.”

Second, transformation. The model uses patterns it learned during training to refine those numbers.

The surrounding words help AI update each token’s numbers.

## Return to the examples

Now let’s go back to “light” and “it.” Which words give us the clues in each sentence?

### Board 5: How the Transformer Resolves Meaning

**Image file:** `transformer-resolves-meaning.jpg`

![How the Transformer Resolves Meaning](transformer-resolves-meaning.jpg)

**Teaching content:**

“Please turn on the light.” The words “turn on” tell us “light” means brightness.

“The empty suitcase felt light.” The clue is “empty.” That helps us interpret “light” as “not heavy.”

Now for the pronouns.

“The cat was thirsty, so it drank the milk.” Who was thirsty? The cat. That’s who “it” refers to.

“The milk was fresh, so the cat drank it.” What did the cat drink? The milk. That’s what “it” refers to this time.

Attention and transformation help AI work out which meaning fits.

## Sarcasm and idioms

Attention and transformation also help AI interpret sarcasm and idioms.

## One catch: word order

So far, we’ve looked at which words matter. What if we keep the same words and move them around?

The words alone aren’t enough. Their order matters too.

### Board 6: How a Transformer Keeps Words in Order

**Image file:** `transformer-word-order.jpg`

![How a Transformer Keeps Words in Order](transformer-word-order.jpg)

**Teaching content:**

Compare “Dog bites man” with “Man bites dog.” Same three tokens. Same starting embeddings. Two very different events.

Without position information, the model has the words but can’t tell which came first. Who bit whom?

Position stamps preserve the order. In “Dog bites man,” “dog” is first, “bites” is second, and “man” is third.

Positional encoding tells the Transformer where every token belongs.

## Closing Message

Attention is all you need.

AI uses relationships between words to help interpret your message.
