# How AI Learns

[Listen to the 2:58 narration](How-AI-Learns.mp3) · [Source comparison](Review.md)

**0:00** Modern AI can explain complex chemistry, write functional code, and help you improve an essay. How did it learn to do those things? Think about learning to shoot a basketball.

**0:11** When your first shot hits the front of the rim, you observe what happened. You give the next shot more power. You try, check the result, and adjust your mechanics. An AI system learns through a very similar loop.

**0:23** Guess, check, and adjust.

**0:26** Given the phrase “peanut butter and blank,” the model makes a guess. In this instance, it guesses “cloud.”

**0:33** Next is the check. The actual training example says “jelly.” So the system compares its guess with that correct word.

**0:40** Finally, the adjust phase. The system tweaks its internal numbers to make “jelly” more likely in this specific situation. Then the loop runs again on the next example.

**0:50** Those adjustments change the model’s internal numbers, called weights.

**0:55** For that loop to work, AI needs a model with internal numbers it can adjust and examples it can learn from.

**1:01** Engineers design the model and give its internal numbers starting values. Teams collect books, websites, conversations, code, images, audio, and video.

**1:11** Training builds different abilities in three main phases. Across all three phases, training follows a basic loop. Guess, check, and adjust.

**1:21** Phase one is pretraining. Learn patterns. Phase two is instruction tuning. Learn to follow instructions. Phase three is preference tuning. Improve responses through feedback.

**1:32** Now, let’s look at the first phase of training called pretraining. That peanut butter prediction is a micro-example of what happens during this initial stage.

**1:41** In pretraining, the model learns from more text than you could read in a thousand lifetimes. Across vast amounts of text and code, it learns broad patterns in language and information. The model can produce fluent text, but it doesn’t reliably follow your instructions yet.

**1:57** This brings us to phase two, instruction tuning. Now people provide questions paired with helpful example answers. The model practices answering those questions, adjusting its weights so its answers become more like those human examples.

**2:11** The model can follow a request, but its answer may still be unclear, incomplete, or unhelpful.

**2:17** Next, the model learns from feedback about which answers people find more helpful. That’s preference tuning.

**2:23** In phase three, the model produces several answers to a question. People compare those answers and select the best one based on clear, useful, and accurate information. Training adjusts the model’s weights to make answers like the selected one more likely.

**2:38** Feedback helps improve the answers, but AI can still give a wrong answer that sounds right.

**2:43** When training ends, the model is ready to use. During a normal chat, it can work with new information you give it, but your conversation does not change those weights.

**2:52** AI learns from examples and feedback. Guess. Check. Adjust. Repeat.
