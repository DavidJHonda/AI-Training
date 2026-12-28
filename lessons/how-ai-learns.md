## UNDERSTAND AI

# How AI Learns

AI can explain chemistry, write code, and help you improve an essay. How did it learn to do those things?

Think about learning to shoot a basketball. Your shot hits the front of the rim, so you give the next shot a little more power. You try, see what happened, and adjust.

AI learns through a similar loop.

Let’s see how it works when a language model learns to predict the next word.

### Board 1: The Training Loop

**Image file:** `how-ai-learns-guess-check-adjust.jpg`

![The Training Loop](how-ai-learns-guess-check-adjust.jpg)

**Teaching content:**

What comes next after “peanut butter and”? Let’s say the model guesses “cloud.”

How do you check that guess? The word in the training example is “jelly.” The system compares the model’s prediction with that word.

Then comes the adjustment. Training changes the model’s internal numbers so “jelly” becomes more likely in this context.

The loop repeats with more examples. The model learns patterns.

## What AI Needs to Learn

For that loop to work, AI needs a model with internal numbers it can adjust and examples it can learn from.

### Board 2: What AI Needs to Learn

**Image file:** `how-ai-learns-before-starts.jpg`

![What AI Needs to Learn](how-ai-learns-before-starts.jpg)

**Teaching content:**

Engineers give the model’s internal numbers starting values.

These numbers are called weights.

Training adjusts them.

The examples are the training data. They can come from books, websites, conversations, and code. Some models also learn from images, audio, and video.

## What Changes During Training

In our example, “peanut butter and jelly” is part of the training data. Changing the weights changes what the model is likely to predict next.

The same basic loop runs through three phases of training.

In each phase, different examples and feedback help the model learn a new skill.

### Board 3: Three Phases of Training

**Image file:** `how-ai-learns-three-phases.jpg`

![Three Phases of Training](how-ai-learns-three-phases.jpg)

**Teaching content:**

In phase one, pretraining, the model learns patterns from data. In phase two, instruction tuning, it learns to follow instructions. In phase three, preference tuning, it improves its responses through feedback.

## From a Single Prediction to Patterns

Predicting what comes after “peanut butter and” is an example of pretraining.

### Board 4: 1 · Pretraining

**Image file:** `how-ai-learns-pretraining.jpg`

![1 · Pretraining](how-ai-learns-pretraining.jpg)

**Teaching content:**

In phase one, the model learns from more text than you could read in 1,000 lifetimes.

Across vast amounts of text and code, the model learns patterns in language and information. These patterns help it write sentences, explain ideas, and produce code. That gives later training a foundation to build on.

The model can produce fluent text, but it doesn’t reliably follow your instructions yet.

## From Patterns to Instructions

So how does the model go from predicting words to following a request? It practices with examples of helpful answers.

### Board 5: 2 · Instruction Tuning

**Image file:** `how-ai-learns-instruction-tuning.jpg`

![2 · Instruction Tuning](how-ai-learns-instruction-tuning.jpg)

**Teaching content:**

That’s phase two, instruction tuning. People provide questions paired with helpful example answers. The model practices answering those questions, comparing its guesses with the examples. Training adjusts its weights so its answers become more like those examples.

The model can follow a request, but its answer may still be unclear, incomplete, or unhelpful.

## From Instructions to Feedback

Two answers can both follow your instructions. How does the model learn which one is more helpful? People compare them.

### Board 6: 3 · Preference Tuning

**Image file:** `how-ai-learns-preference-tuning.jpg`

![3 · Preference Tuning](how-ai-learns-preference-tuning.jpg)

**Teaching content:**

That’s phase three, preference tuning. People provide a question, and the model produces several answers. People compare the answers and select the one they think is best, looking for clear, useful, and accurate information. Training adjusts the model’s weights to make answers like the selected one more likely.

Feedback helps improve the answers, but AI can still give a wrong answer that sounds right.

## When Training Ends

When training ends, the model is ready to use. During a normal chat, it uses the weights that training produced.

It can work with new information you give it, but your conversation does not change those weights.

## Closing Message

AI learns from examples and feedback.

Guess. Check. Adjust. Repeat.
