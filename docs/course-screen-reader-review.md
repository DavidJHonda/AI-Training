# Course screen-reader review

## Verification

The course navigation supplies 57 destinations in seven sections. The ordered keyboard walkthrough starts as a returning student at Welcome, expands and collapses each available reading, opens group disclosures, and takes each next-destination button through For Groups and back to Welcome. On each navigation the destination H1 receives focus. The site title in the banner stays visible, leaving the lesson as the page’s only H1.

**Browser accessibility tree.** Headless Chrome 159.0.8154.112 on macOS, at 1440 × 900 and 390 × 900. The ordered runs used reduced motion. The narrow run used desktop Chrome with touch emulation. Both runs inspected the main landmark with the reading expanded, heading outline, board subtrees, names of controls and media, and the order and number of closing messages. The course exposes 138 instances of the shared illustrated reading board, plus the specialized prediction and temperature boards and live demonstrations. The responsive board suites also exercise breakpoint changes, coarse-pointer landscape, small text layouts and print.

**Keyboard.** The walkthrough uses Tab for reading and onward navigation, Enter or Space for activation, and arrow keys for representative composite controls. The linked group pages open in new tabs through their published course entries. Each layout exercised 50 distinct group destinations and ten PDF open or download actions. The group destinations comprise 41 discussions, eight standalone activities and the study-prompt builder. Lab checks cover the course instructions, controls and completion state. External AI conversations, classroom votes and public review submission are outside this browser run. The tests use disposable student storage. The local course server now handles MP4 byte ranges so Chrome can seek to caption cues. Separate entry and phone runs covered new enrollment, guest and returning routes, Escape and focus, unfinished Finals, retries and the certificate flow. Test submissions were intercepted.

**Regression checks.** The final Chrome walkthrough passed at both widths after the Safari fixes. Each run covered 57 destinations, 60 distinct group and PDF links, and 53 videos with captions. The responsive reading, activity, review and layout suites also passed during the review.

**VoiceOver on Mac.** The separate [spoken review](#voiceover-observations) records actual VoiceOver caption-panel output and selected audio checks. The keyboard observations in the lesson table are from the Chrome run. A physical iPhone and iOS Safari still need a spoken check.

## Critical Thinking

The player and transcript disclosure both identify “What Critical Thinkers Ask.” Opening the transcript leaves keyboard focus on the disclosure. Its visual note explains the 15 participants, 18 measurements per person and highlighted result. Closing the transcript leaves focus on that same control.

The browser heading outline reaches **What Critical Thinkers Ask** at level 2. Continuous browser reading order gives these adjacent pairs, with each card title at level 3.

| Card | Next text in the accessibility tree |
| --- | --- |
| The Question | What am I trying to understand or decide? |
| The Evidence | What am I basing this on? What am I assuming? |
| The Alternatives | What else could explain this? What else could I try? |

The reading ends with “Knowledge + Critical Thinking” and “AI answers. You decide what to trust.” The latter occurs once after the Alternatives question in each layout. The lesson then offers Challenge the Claim and the What’s Missing? group activity.

The keyboard check chose an incorrect answer, retried, and completed all four claims. On the first claim, choosing “There could be a hidden factor causing both” exposes “Hot weather is one possible explanation.” and the explanation in that question’s status region. Focus stays on the pressed choice. The final takeaway appears, and the next-lesson control moves focus to **Honesty & Privacy**. The spoken review below distinguishes the live activity from the continuous board reading.

## Shared changes

- Desktop illustrations now use the same structured teaching text as the narrow layout. Board headings, card headings and their own copy stay together. Ordered flows, comparisons, equations, map keys and numerical examples retain their relationships. The visual desktop artwork, phone artwork and print boards keep their respective layouts.
- The visual board and its historical transcript no longer compete with the structured text in the accessibility tree. Decorative crops and repeated credits are quiet. The reading close has one accessible rendering, including on lessons with an identical takeaway earlier on the board.
- Reading disclosures, section and activity headings, named group exercises, next destinations, named video players and PDF actions make the course navigable by task. Returning focus to the next lesson title works across section boundaries. Opening the companion story player moves focus to the player.
- Shared quiz choices expose the question, selection and feedback. Step buttons describe their instructions and completion state. Redaction buttons persist as the prompt changes. Changing stages in the multiplier, matching clubs and the Final now gives focus a destination.
- Picture choices include observable details before students answer, including after the group game randomizes the two sides. The runner can wait for a jump at each obstacle. The 2048 demo describes all four rows, empty cells and score after a move.

## Lesson record

Every row received the desktop and phone-width browser checks above. The last column identifies a specific interaction or route. A lab step count records local course controls exercised.

### Start Smarter

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Welcome | Toolkit, mechanics and course roadmap | Opened the course path to What Is AI? |
| What Is AI? | Desk/AI comparison, AI types and everyday uses | Toggled eight setup steps and opened the photograph game |
| Why Learn AI? | Press analogy and future skills | Selected a goal in Multiply Your Effort |
| AI is Different | Password branches, recipe and playlist formats | Opened the transcript and AI Replaces School notes, then toggled seven messy-notes steps |
| What’s an LLM? | Patterns and prediction in the growing answer | Toggled six story steps and opened One Word at a Time |
| Does AI Think? | Chinese Room, text versus meaning, human thinking | Toggled six steps and opened the illustrated puzzle |
| Does School Matter? | Tool advantages and school skills | Selected a response in Spot the Mistake |
| Learn with AI | Notebook tools, workflow and four moves | Toggled ten steps, opened the study prompt builder and tested opening and downloading Start Smarter |

### Work With AI

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Opener | Same tool, different results | Followed the section opener into Where AI Works Best |
| Where AI Works Best | AI uses, example by example | Classified a task as a good fit |
| Your Home Base | Three apps compared and home base selection | Chose an app and opened Find Your Match |
| Questions Matter | Value of questions and four qualities, with paired examples | Toggled four steps and opened Make the Question Better |
| Prompting Matters | Four moves for better prompts, across two boards | Toggled five rubric steps |
| Context Matters | Context window, retained messages and dropped messages | Used the runner’s obstacle pause and jump, then toggled seven steps |
| Evaluation Matters | Quick review, closer look and decision | Selected Good to go and inspected the resulting activity |
| Beyond the First Answer | Thought partner, learning and iteration examples | Toggled four Think It Through steps |
| When You Need More | Model, reasoning and research decisions | Chose a model for a task |

### Understand AI

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Opener | Under the Hood and Understand AI | Followed the opener into Probability & Prediction |
| Probability & Prediction | Probability, outcomes, clues and next predictions | Chose Higher in Guess My Number |
| How AI Learns | Before training, its phases and loop | Chose a kitchen helper response |
| Tokens | Token splits, IDs and the send sequence | Chose a token count |
| Embeddings | IDs, ratings and embeddings | Entered 15 scores and moved focus to Mystery clubs |
| Transformer | Context, numbers and word order | Selected Beside in Be the Transformer |
| Layers | Layer updates and the connection from IT to CAT | Opened the AI Brain Break transcript. Show Questions moved focus to “Which claims are true?” Each of seven answers kept focus and exposed its pressed state |
| Vector Space | Context positions and staged city and drink maps | Advanced map reveals, used the 2048 move control and toggled seven steps |
| How AI Answers | Before an answer and the same token in different contexts | Selected a concept in the matching game |
| Why Answers Vary | Sampling sequence and temperature odds for each candidate | Chose a token to build a response |

### Avoid Traps

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Opener | Read the Water and Avoid Traps | Followed the opener into Hallucination |
| Hallucination | Example claim, causes and what to check | Chose a response and inspected the resulting quiz |
| Training Bias | Types of bias and what to do when it is suspected | Toggled four Broaden the Picture steps |
| Document Trap | Incomplete answer paired with document tips | Classified a document-handling decision |
| Trust Trap | Competing answers and the sense of talking to somebody | Chose who makes the call |
| Flattery Trap | Praise versus feedback and how to request better feedback | Toggled five feedback steps |
| Support Trap | Responses, limits and getting help | Chose a support response |
| Fake Trap | Clip provenance, reasons for fakes and three checks | Selected a described photograph and revealed its source |

### Navigate the Future

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Opener | Navigate the Future | Followed the opener into Loudest Voices |
| Loudest Voices | Experts’ predictions and decisions in the student’s hands | Selected a decision |
| Pace of Change | 2023/2026 comparison, growth and future ideas | Entered three guesses and locked them in |
| Big Downside | Safety layers, voice cloning and the cyberattack example | Classified a downside |
| Big Upside | Scientific scale, cancer, reading and flood warnings | Toggled five Find One More Upside steps |
| Where Will AI Land? | Beyond the Plan and the Hanoi rat story | Opened the Hanoi transcript before playback. Play moved focus to the story player. Answered a claim |
| AI Agents | Agent examples and stages | Selected an agent step |
| Work Changes | First assignment and two ways work changes | Toggled ten review-analysis steps |
| Where AI Lives | Compute requirements and community tradeoffs | Selected a question about local jobs |

### Build Your Skills

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Opener | Build Your Skills | Followed the opener into Critical Thinking |
| Critical Thinking | Paired headline reactions, equation and three question cards | Completed four claims, checked feedback and opened What’s Missing? |
| Honesty & Privacy | School rules, permissible help and selective sharing | Redacted a phrase using the persistent button |
| Where’s the Line? | DraftKings example and responsible choices | Classified a scenario and opened the group vote |
| People Skills | Human skills and four ways to practice | Toggled nine practice steps |
| Creative Thinking | Creative professions and four techniques | Toggled five problem-solving steps |
| Curiosity | Reasons for curiosity and how to practice it | Toggled four curiosity steps |
| What’s Next? | Career changes and next moves | Toggled six action steps |

### Finish Smarter

| Destination | Reading or board focus | Keyboard check |
| --- | --- | --- |
| Five Big Ideas | Five Big Ideas to Take With You | Activated the named PDF download and continued to the Final |
| The Final | Quiz instructions, questions and score review | Answered 25 questions, submitted and opened the per-question explanations |
| What Do You Think? | Rating and review form | Changed the selected rating by arrow key |
| Resources | Toolkit and learning links | Opened the six named toolkit PDFs and revisited all six linked lessons |
| For Groups | Directory grouped by section | Followed group links and took Back to Start to Welcome |

## Keyboard focus and feedback in linked activities

- **Be the Last Person Standing** exposes separate A and B photo descriptions. A choice reveals which photograph was real and moves focus to Next. The final round moves focus to the finish heading.
- **Spot What’s Wrong?, What Happened Next?, Find Your Match and Make the Question Better** move focus to the revealed detail or answer heading. Next advances the round. Each finish heading received focus.
- **What’s Missing?** moves focus to “A Few Things We Still Need to Know” after the reveal and to the finish heading after the final scenario.
- **Where Do You Stand?** accepts the group’s vote counts, moves focus to the results, then advances through the scenarios to the finish heading.
- **One Word at a Time** accepts each word from the keyboard and moves focus to the comparison heading. **Teach Us Something Ridiculous** builds a readable prompt from the two labeled inputs.

## Linked media and documents

**Video.** All 51 lesson videos and both companions (AI Brain Break and The Hanoi Rat Story) now offer English captions and a keyboard-operated transcript that works without starting playback. Each transcript uses the same plain-text WebVTT file as its player and is collapsed initially. Enter expands it and Space collapses it. Browser focus stays on the summary. On a load failure the status gives a retry instruction. The Hanoi transcript is available even before the player replaces the poster.

The recordings total about 2 hours 54 minutes. Local speech recognition (faster-whisper base.en, with a second small.en transcription for 15 videos) supplied the initial text. Selected names, terms, numbers and other errors were corrected against the course material. Sampled frames from all 53 videos informed 22 short visual notes, including the probability tree, token percentages, context arrows and the Hanoi reward loop. The notes are separate from the caption text.

At both widths Chrome played and paused each video with the keyboard. The test enabled the caption track programmatically, read all 2,573 cues, sought into the first cue of each video and checked that it became active. It compared the cue text with the transcript and checked timing within the movie, no overlaps, up to two lines of 42 characters, about a second minimum and at most 24 characters per second.

**PDFs.** The eight linked files cover 16 pages. All have titles, English language metadata, a logical tag tree and headings. Start Smarter has seven bookmarks and 26 figure descriptions. AI Replaces School has a searchable, tagged transcription of its handwritten pages, including crossed-out wording. Five Big Ideas puts the title before the described illustration and takeaway text. The guides for Evaluation Matters, Where AI Works Best, Prompting Matters, Share Only What AI Needs and Using AI in School have tagged sections and links. The guide builder adds tags on regeneration.

For PDF links the browser check opens the new tab and independently fetches the full file. Headless Chrome canceled some initial large PDF transfers. The independent fetches and direct downloads were checked for a PDF header, an end marker and a structure tree. This does not verify reading inside the viewer.

The PDF check verified page structure, marked content, expected descriptions and link associations, along with matching size and hash entries where listed in the manifest. Poppler rendered all 16 pages identically to the originals at an 850-pixel maximum dimension. These checks do not establish PDF/UA or WCAG conformance.

**Remaining asset review.** Listen against the recordings to check accuracy, synchronization, speaker changes and meaningful sounds. Prioritize names, numbers, support resources and deliberately false Brain Break claims. Review the visuals in real time to decide where a timed audio description is needed. The captions remain labeled as automatic. Test each packet in a screen reader and PDF viewer for reading order, heading navigation, image descriptions, handwriting, link access and return to the course.

## VoiceOver observations

The MacBook Air ran macOS VoiceOver with Samantha in US English, using Safari at desktop width. I transcribed the caption panel with local text recognition and checked selected passages against recorded system audio. Quotes are excerpts. I normalized punctuation, capitalization and obvious character-recognition errors such as “Al” for “AI.” A caption alone does not establish how a number or symbol sounded. Keyboard focus comes from the focused element in the browser. VoiceOver’s current item is inferred only where it was announced.

**Scope.** Control–Option–Command–H, the rotor and Read All did not reach VoiceOver through the app-directed keyboard controls. For continuous reading, I opened temporary, script-free test pages containing the original rendered board markup and styles, including the separate mobile and desktop representations. Safari’s automatic page reading spoke the boards in sequence. This checks speech within a board and its attached close. It cannot verify jumping to that heading in the full course or the transition from the preceding lesson text. The live activity checks used the local course with external submissions blocked. AppleScript control stayed disabled. After the walkthrough I restored the VoiceOver welcome dialog setting and verified that VoiceOver and the Accessibility Keyboard were off.

### Critical Thinking

- In the live lesson VoiceOver announced “heading level 1, Critical Thinking.” At the disclosure I heard “Read the lesson, collapsed, button, main.” Space changed it to “Collapse the lesson, expanded, button.” Keyboard focus stayed on the button.
- Automatic reading started with “heading level 2, What Critical Thinkers Ask.” Each of “The Question,” “The Evidence” and “The Alternatives” was announced as heading level 3, followed directly by the exact questions in the table above. VoiceOver split the two-sentence questions at the sentence boundaries. I heard “Knowledge plus Critical Thinking. AI answers. You decide what to trust.” once in the continuous passage. The next board in the second test began with “heading level 3, Where This Course Takes You.”
- In the live activity, Tab reached “There could be a hidden factor causing both, toggle button” and VoiceOver read the ice cream and drowning claim as group context. Space kept focus on the choice and changed its value to on. I heard “Correct. Hot weather is one possible explanation.” On the second claim I heard “Correct. What does ‘recommend’ mean?” I completed all four questions. Moving on quickly interrupted longer speech. The appearance of an explanation on screen alone was not counted as spoken feedback.
- From the last answer Tab reached the remaining choices and “Group Exercise, What’s Missing? Optional, collapsed, summary.” The final control announced “Mark as complete Next up: Honesty & Privacy” and Space moved focus to “heading level 1, Honesty & Privacy.”
- The previous control spoke “left arrow” and identified the destination only as “Opener.” The sticky controls were reachable even above the viewport and said only “Previous lesson” and “Next lesson.” I hid the offscreen bar from navigation, named destinations including the section for openers, and removed decorative arrows from the spoken navigation. I also made the activity takeaway a level-three heading so a reader can find it after the answers.
- On retest the player announced “Play, button, What Critical Thinkers Ask, video playback,” then the named transcript summary. Opening it produced “Loading transcript.” Space closed it in place. With time for the live status after each choice, the remaining claims produced “Correct. Follow the evidence” and “Correct. A connection isn’t the whole explanation.” Tab reached “Previous Lesson Build Your Skills opener, button,” then “Mark as complete Next up: Honesty & Privacy, button.” Space focused the new H1.

### Continuous board readings in Safari

These are short panel excerpts in reading order. The heading numbers identify the structure VoiceOver announced. These readings used automatic speech on the extracted boards, without moving keyboard focus from the web area.

| Destination | VoiceOver observation |
| --- | --- |
| Welcome | “Where This Course Takes You,” “list 7 items,” then the level-four headings and explanations. “Start Smarter” led to “Understand what AI is, why it matters, and what you can control.” The last item led into “Start with the tool. Finish with what you can do.” |
| AI is Different | “User enters password,” “IF the password matches,” “Alternative outcomes, group,” then “THEN” with “open the app” and “ELSE” with “show message” and the error text. A first fix using hidden inline symbols made Safari skip both actions. Moving the symbols to CSS restored both actions in the audio and kept the symbols silent. |
| Prompting Matters | “Share Your Situation” and the two-item Include list preceded “Weak,” “What should my essay opening do?” and “Better,” followed by the senior’s Common App example. “Give It the Material” started its own list and pair. |
| Context Matters | “Five sources feed the Context Window, group.” The three headings had lists of two, two and one items. “The Context Window” led to “The information available for this answer.” |
| Evaluation Matters | “Make Your Move,” then “Use It” and “The answer is right and good enough for what you need.” “Fix It” and “Walk Away” each had their own instructions. “The tool answers. You evaluate.” followed the last one. |
| Probability & Prediction | The original spoke “Heads plus heads, region” and “Heads plus heads” again, then “empty math” and extra equals signs. Removed the redundant region names and replaced the visual fractions in speech with the division instruction. On replay each of the four pairs came with its own outcome. “Before new evidence, 1 out of 4 = 25%.” On the second board I heard “Tails plus heads. Ruled out” and “After the clue, one out of two equals fifty percent.” |
| Tokens | The chips sounded like “unbelievable” a second time. After the fix I heard “heading level 4, unbelievable,” “Token one, U N,” then “Token two, B E L I E.” The third chunk had its own token number too. “I heart AI” led to “Token one, I. Token two, space then heart. Token three, space then A I.” The URL included “Token two, colon slash slash.” Added words for spaces and punctuation and an explicit mapping from each chunk to its ID. |
| Embeddings | In “From Taste Ratings to AI Embeddings,” “Dimensions per row” led to “Your Taste Test,” “Six, then seven,” “AI,” “Typically thousands.” Each comparison kept its labels. |
| Transformer | VoiceOver originally repeated the word sequences and ran the chips together. The replay said “Dog bites man. Man bites dog.” once each. “Without Position Information” led to “Three unordered words. Bites, dog, man.” “Position Stamps Preserve Order” led to “First, dog. Second, bites. Third, man.” |
| Layers | “The tired cat sat on the mat during the May rainstorm. It soon fell asleep.” now has clear word boundaries. “List 5 items” ran from “Start” to “Result.” Layer 1 included “The numbers begin to capture the connection between ‘it’ and ‘cat’.” The heading spelled the pronoun “I T.” After the fix I heard “How AI connects the word ‘it’ to ‘cat’.” |
| Vector Space | The diagram used to repeat the heading and takeaway. With a shorter description I heard “point one two, minus point three four,” the updated pair, then the path to a position near “cat.” “It remains a separate token, image.” On replay, “How context changes the position of the word it” and “The new position of it reflects its connection to cat in this sentence” replaced the spelling “I T.” The close ended “Similar meanings usually sit close together.” |
| How AI Answers | “Before the Answer Begins,” the dog question, then “list 4 items” with “Tokens,” “Positions,” “Starting Vectors” and “Through Layers,” each followed by an explanation. “Same Token, Different Context” paired the dog question with one explanation and the dinner question with another. The close included “The whole run is called inference.” |
| Why Answers Vary | “The Probabilities,” “Unchanged across all five picks,” “list 6 items,” then “Five Random Picks,” “list 5 items.” Low, starting and high temperatures had separate headings. Spot was 36%, 22% and 16% respectively. The blank announced “next token not selected, empty group.” I replaced that span with prose. A separate comma was spoken after a percentage, so each pair now uses one text string. On replay I heard “You could name him. Blank. The next token has not been selected,” and “Spot, twenty-two percent. Max, seventeen percent” through “All other tokens, thirty-two percent.” |
| Avoid Traps opener | “Read the Water” led to the students, the calm channel and the rip current. The sign no longer repeated the heading. “The safest move is to notice the current before it pulls you in.” |
| Document Trap | “An Incomplete Answer,” then “A retrieval machine selects a few pages from a long basketball rulebook while the six-foul tournament exception is left out, image.” The takeaway followed once. |
| Mind Trap and Fake Trap | “Your Mom” and “The Chatbot” led to their own answers. VoiceOver ran “another ranking” into “The Truth.” It also joined “Everything looks right” to “Your call.” A new paragraph for each label produced separate announcements on replay. “Everything looks right.” “Your call.” “I’d believe it.” |
| Pace of Change | “Answering,” “Images,” “Context Window,” and “Doing” were each level four. Each had “2023,” its example, “2026,” then its own comparison. |
| AI Agents | “How an Agent Works,” “list 4 items,” then the stages. “Look at the result. Done, or not?” led to “If the task is unfinished, return from Check to Plan.” The last line of the close was “You make it better.” |
| Honesty & Privacy | “Photographed homework with six numbered privacy exposures, image,” then “list 6 items.” I heard “One. One your name. Two. Two your school and class.” Hiding the numerals in spans caused the list to disappear from automatic speech. CSS numbering restored all six labels in order, from “One. Your name” through “Six. A private notification.” The key ended with “You meant to share the homework. The whole photo became the prompt.” |
| Where’s the Line? | “Targeted Promotions” and “Customer Protection” each led to the corresponding example and “What they did.” VoiceOver identified the description list after the example. |
| Five Big Ideas | The first option announced “word, selected, group” then “word” again. The price example spoke “fifty-two dollars, list item. Fifty-two dollars. Forty-eight dollars.” It did not explain the strikeout. The final three illustration descriptions preceded their headings. Moved them after the headings in reading order and made the selection and price correction explicit. On replay I heard “word, selected,” “The incorrect price, fifty-two dollars, is crossed out. The correct final price is forty-eight dollars.” The level-three headings preceded their illustrations and “Now you’re smarter than the tool” closed the poster. |

### Live Safari activities

Tab skipped ordinary links in Safari on this Mac. Option-Tab reached them. I used course section and lesson controls, Space or Return for keyboard activation and Safari accessibility actions for direct selections. Control state and focus were checked separately from the speech.

| Destination | Announcements and focus |
| --- | --- |
| What’s Missing? | Option-Tab reached “Start What’s Missing? (opens in a new tab).” Return produced “Opened link in new tab.” Space on Show moved to “heading level 3, A Few Things We Still Need to Know.” It first repeated the title as a region. Removed matching region names from containers of programmatically focused headings in the eight standalone activities. On replay the title was announced once. Next focused “heading level 2, Pizza for Everyone,” then “Round 2 of 3.” Closing the tab returned to “visited, link, Start What’s Missing?” |
| Honesty & Privacy | “My name is Jake Thompson, toggle button.” Space kept focus there and switched it on. “Do not share. Remove it. Your real name links every other detail in this prompt back to you.” Choosing the actual request produced “Safe to share. Keep it. That’s the question you’re asking.” |
| Where’s the Line? | “Crosses the line, toggle button, Your call on Another Bet, group.” Space kept focus on the pressed choice and announced “Something to consider. Customers can choose whether to accept an offer.” |
| AI is Different and shared labs | “Mark step 1 complete 1. Skim the notes, toggle button” initially doubled the number and gave no clear confirmation. After the fix I heard “Mark step 1 incomplete Skim the notes, selected, toggle button,” “Step 1 marked incomplete,” then “Step 1 complete.” Space kept focus on the same button. “Open Notes: AI Replaces School (PDF, opens in a new tab)” led to “Opened link in new tab.” Closing returned to the visited link. Tab reached the second step. |
| Why Learn AI? | After “Learn guitar AI multiplier X2,” the countdown first dropped focus to web content. Focus now moves to “heading level 3, Round 1. Get ready,” then “Your effort. Press Space repeatedly. 12 seconds, button.” Four taps produced “Round 2: AI has your back. Round 1 score: 4 points. Each tap now counts 2 times.” Five more taps led to “heading level 3, The results. Round 1: 4 points. Round 2: 10 points.” Try another goal returned focus to the first goal. |
| Context Matters | Space gave “checked, Pause at each obstacle and wait for my jump, checkbox.” On the playable game I heard “Running,” “Obstacle ahead. Score 16. Press Space or Up to jump,” then “Jumping.” Focus stayed on the game. |
| Probability & Prediction | Higher initially gave no new guess. The controls now identify the comparison number. Focus stayed on Higher and I heard “Guess 2 is 148. About 1.0% sure.” Correct moved focus to “heading level 3, Correct. 148 in 2 guesses.” Play again focused “Guess 1 is 100. About 0.5% sure.” The chart summarizes the most likely range. |
| Embeddings | “Lego Club, Tech, edit text.” After 15 entries, Space on Hide the names and match focused “Mystery clubs, group.” Tab announced “Lego Club, toggle button, Mystery Club A Tech 2 … Tasty 9 … Career Edge 3, group.” BBQ Club stayed focused and I heard “Match. BBQ Club matches. You rated BBQ Club 9 for Tasty and 2 for Build Things.” |
| How AI Learns | VoiceOver first gave “Choose A” and the group question alone. On replay I heard “Choose A. Put cheese between two slices of bread. Add mayo or mustard if you like. Toggle button. How do I make a cheese sandwich? Group.” Selection stayed on A. “Choice saved. You can change it before moving on.” Next question focused “heading level 3, How do I make a yogurt parfait?” |
| Tokens | Choosing 2 gave “Not quite” and retrying with 6 gave “Correct.” The panel had joined pieces directly to unlabeled ID numbers. The first revision put “Smarter splits into S M plus arter” before the ID list but repeated “six tokens.” Removed the redundant count in the status and labeled the ID of every token. On replay I heard “Not quite. Six tokens. Smarter splits into S M plus arter” with a single count. I moved on before the full ID list finished. |
| Embeddings guided demo | “See It, button, From drink ratings to an extra dimension, region.” Space kept focus on See It and announced “Here are your ratings for Coffee … Add Coke to the table,” then “Compare Coke and Coffee.” The last step focused Replay. Replay returned to See It. |
| Layers | “Video transcript – AI Brain Break, collapsed, summary,” then “Loading transcript.” Space closed it in place. Show Questions focused “heading level 3, Which claims are true?” True announced the arcade-coins claim as group context. False first produced “Correct. Right. Right.” On replay I heard “Correct. No coins, no robot. A token is a piece of your text.” All seven False choices retained focus and selected state. Moving quickly interrupted later explanations. |
| Transformer | Entering the word choices initially gave only “Beside, toggle button.” I heard “Not quite” run into “Look at where she is sitting.” Tab then hit each dimmed word. On replay I heard “Which word tells you what bank means? Beside the river, she sat on the bank, group.” The explanation paused after “Not quite.” Tab reached “The” in the next sentence. |
| Vector Space | “See It, button, Add a position to the map, region,” then “Mountain View has the coordinates 37° N, 122° W.” The other map announced “Pepsi’s coordinates are Sweet–9, Bitter–1, Fizz–10” and the four remaining dimensions. In 2048, Left produced “Moved left. Score 0. Row 1: 2, empty, empty, empty” through row 4. The arrow key retained game focus. Move tiles left returned focus to the game. |
| How AI Answers | Start Response gave “You is now the last token.” Timed additions originally dropped focus to web content and Tab skipped Continue. Using a temporarily unavailable but focusable button kept focus on Continue. Space advanced again without another Tab. Replay focused Start Response. Choosing the probability description for Layers gave “Not quite. Look for repeated steps that update the numbers.” Correcting it focused Probability and announced “Layers matched. Choose another concept.” |
| Why Answers Vary | “The, 40 percent, button, Possible next tokens, group.” Each choice focused the first option of the next set. Undo returned to “Machines, 50 percent.” The completed name was initially missing on arrival at restart. With the answer attached as a description the final focus produced “Build another name The League of Curious Machines, button.” The reading uses a static temperature comparison. |
| Fake Trap | Image A described “A tabby with a white chest and a round collar tag.” Image B described “A pale, fluffy cat … against a beige cushion.” Space retained focus on B, now selected and dimmed. “Image B is the real photograph. Image A is AI-generated. Real photograph: a pet cat at home. AI-generated image: created for this exercise.” |
| Pace of Change | Submitting blanks focused End of 2027 and announced “Enter a whole number, such as 1,000.” The animation queued intermediate counts behind the current state. After changing it to announce stops, the same button produced “Playing. Press Space to pause,” “End of December 2027. 8 cheeseburgers. Continue to 2029,” “End of April 2030. 1,024 cheeseburgers. Paused. Press Space to resume,” and “End of December 2031. 32,768 cheeseburgers. Finished. Play again.” Restart focused End of 2027. |
| Where Will AI Land? | “Play The Hanoi Rat Story (optional video, 4 minutes 28 seconds), button.” Space moved focus to “The Hanoi Rat Story, video playback.” I paused playback. More opened “Subtitles, submenu,” then Languages announced “check mark English (auto-generated) Captions.” Return closed the menu at the player. Tab through its controls reached “Video transcript – The Hanoi Rat Story, collapsed, summary.” Space expanded it. |
| For Groups and What Is AI? discussion | Opening the discussion produced “Opened link in new tab,” “All group activities,” “Discussion Questions,” “Start Smarter,” “heading level 1, What Is AI?” and the discussion introduction. The activities filter announced “9 of 50 activities and discussions shown.” The following group checks used those links and local example data. |
| Be the Last Person Standing | “Round 1 of 15. Storefront.” The picture A button described “A bright red and yellow sign … above glass windows.” Space focused “Next Picture, button” and announced “Picture B is real. Sit down if you’re on Side A. Real photograph: a restaurant storefront.” Next focused “Sculpture, picture A.” |
| One Word at a Time | “What’s the next word? Type one word and press Enter.” Return kept focus in the input. “Added ‘books’. Next person’s turn.” The second story used “keys.” Compare focused “heading level 2, Same opening. Two stories.” |
| Spot What’s Wrong? | Enlarge announced “A dog stands on a porch. Three paws touch the boards on the near side” before the reveal. Reveal Detail moved focus to “heading level 3, What to Notice.” Tab reached Hide Detail. |
| Teach Us Something Ridiculous | Tab moved from subject to situation to “Prompt to copy, clickable, text entry area. Teach us Gravity using Penguins running a park.” The next control was Copy Prompt. No external prompt was sent. |
| Find Your Match and Make the Question Better | Focus moved to “heading level 2, Best Match is ChatGPT: The Anything Box” with the selection instructions, and “heading level 2, Best Improvement: Open-Minded” with the reason. Next focused the new scenarios. |
| What Happened Next? | Reveal focused “heading level 2, Late pickups increase., Story reveal, region.” Next Story focused “heading level 2, The Glue That Wouldn’t Hold Tightly.” |
| Where Do You Stand? | Space on Count Votes focused “Crosses the line vote count, incrementable number field, Three positions, group.” With sample counts of 2, 3 and 1, Show Results first spoke only the heading. I attached the summary to that heading as a description and removed the competing live update. Edit Counts returned to the first field. Moving immediately interrupted the next reading. With time to finish, VoiceOver said “heading level 3, Group results Crosses the line: 2 votes, 33%. Doesn’t cross it: 3 votes, 50%. It depends: 1 vote, 17%. Total votes: 6.” Next Scenario focused “heading level 2, Another Bet.” |
| The Final | Start focused “heading level 2, Answered 0 of 25.” Submitting immediately gave “You have 25 unanswered questions., and 3 more items, alert, Keep answering, button.” Space returned to “True, radio button, 1 of 2, AI answers your question by looking it up in a giant database of facts., radio group.” Right Arrow gave “False, selected, radio button, 2 of 2.” With arbitrary answers in the isolated local test, Submit focused “heading level 2, 48%, 12 of 25 correct, 2 items.” |
| The Final review | Review missed questions focused “heading level 2, Missed questions, explained.” Changing “All questions (25), toggle button, Questions to review, group” initially gave no audible change. After making the heading a polite live region, the filter retained focus and I heard “Every question, explained.” Tab reached “Review lesson: What’s an LLM?, button.” |
| What Do You Think? | Right Arrow initially announced “2 out of 5, selected, radio button, 2 of 5,” followed by a second “2 out of 5.” Removing the extra status gave “3 out of 5, selected, radio button, 3 of 5” once. Focus followed the selection. Tab reached the text area. No public review was submitted. |
| Resources | From “Revisit Evaluation Matters, button,” Option-Tab reached “link, Open PDF: Evaluation Matters (opens in a new tab).” Return gave “Opened link in new tab.” Command-W returned to “visited, link, Open PDF: Evaluation Matters (opens in a new tab), main.” Shift-Tab then Space focused “heading level 1, Evaluation Matters.” |
| For Groups to Welcome | I replaced the generic next-lesson name on the return control. Tab reached “Back to Start: Welcome, button.” Space focused “heading level 1, Welcome.” |

**Continuous reading of graded answers.** In a separate test, Safari automatically read two rendered review cards with incorrect answers. The first began “heading level 3, AI answers your question by looking it up in a giant database of facts.” I heard “Missed,” “True,” “Your answer. Incorrect,” “False,” “Correct answer,” then “There’s no database inside. The model writes each answer fresh, predicting one likely next word at a time based on patterns it learned.” After “Review lesson: What’s an LLM?, button,” the next item was “heading level 3, An answer that sounds human proves AI understands the way a person does.” Its explanation included “Sounding like a person doesn’t prove it understands the way you do,” followed by “Review lesson: Does AI Think?, button.”

## Remaining spoken checks

- **Live heading navigation and continuous reading.** On the full Critical Thinking page, expand the lesson, use VoiceOver heading navigation to find “What Critical Thinkers Ask,” and use Read All through the three cards and close. Check the transition into Challenge the Claim. The separate board reading confirmed the three pairs and a single close. The live controls and activity were checked separately. The uninterrupted route still needs verification with native VoiceOver commands. Repeat on the other board layouts, especially at boundaries with adjacent text or media.
- **Phone.** Check iOS Safari with VoiceOver on an iPhone, including the reading toggle, menus, diagram keys, the AI Agents return from Check to Plan and onward navigation. The 390-pixel Chrome run used a desktop browser. All recorded VoiceOver observations used desktop Safari.
- **Other paths and variants.** Check new-student and guest validation, returning-student dialogs, unfinished attempts, retries and certificates. Listen through the complete prompt comparison, later Layers explanations, all token IDs, alternate lab prompts and feedback branches, later game rounds and the 2048 win and game-over states. Repeat any lesson-specific variations in card order, wording, feedback or focus beyond the examples above.
- **Linked material.** The live examples cover the nine group activities, a discussion and a Resources PDF. Check the remaining individual discussion and asset links with VoiceOver. The separate media and document review above covers what remains inside those assets.

**Editorial decision.** In *Spot What’s Wrong?*, the Skateboard answer identifies an older woman riding among teenagers as the anomaly. The neutral description makes the same scene available to a nonvisual participant. The course team should decide whether to replace the puzzle or change the question, since age alone does not establish a visual inconsistency.

## Reproducing the checks

Serve the repository with `python3 scripts/serve-site.py --port 8796`. The default walkthrough URL uses this port. Set `BASE_URL` only for a different server with HTTP byte-range support. With Playwright available to Node and local Chrome installed, run `node scripts/test_course_screen_reader.cjs`. The navigation source determines the lesson order. The test fails with the width and lesson ID at the first regression. The `scripts/test_phone_reading_wave*.cjs` and `scripts/test_phone_reading_remaining.cjs` suites cover detailed board copy, relationships and breakpoint behavior. The Critical Thinking card-to-question and single-close assertions live in `scripts/test_phone_reading_wave.cjs`.

The additional keyboard and layout checks include `scripts/test_pre_course_phone.cjs`, `scripts/test_phone_usability.cjs`, `scripts/test-video-first-layout.cjs`, `scripts/test_quiz_feedback.cjs`, `scripts/test_final_attempt_persistence.cjs`, `scripts/test_embedding_dimension.cjs`, `scripts/test_how_ai_answers.cjs`, `scripts/test_temperature_demo.cjs`, `scripts/test_vector_space_maps.cjs`, `scripts/test_why_answers_vary_boards.cjs`, `scripts/test_doubling_game.cjs`, `scripts/test_how_ai_learns_kitchen_helper.cjs` and `scripts/test_course_reviews.cjs`.

Run `.video-venv/bin/python scripts/tag_packets.py --check` with pypdf and ReportLab installed. After rebuilding untagged packets, run the script without `--check` to add structure and refresh the manifest. The tagging rules and `scripts/packet-descriptions.json` are specific to these designs. Recheck the descriptions and page order after artwork or layout changes. Edit each video’s adjacent `.en.vtt` file to correct both captions and transcript. Keep the cues plain text and update the visual notes in `index.html` if the video changes.
