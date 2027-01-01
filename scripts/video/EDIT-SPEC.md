# Edit spec: scope and production standards

[README](README.md) is the shared workflow and shipping
checklist; [Narration Review](NARRATION-REVIEW.md) owns teaching verdicts;
[Technical Recipes](TECHNICAL-RECIPES.md) holds implementation details.
This file owns build scope and board/audio treatment.

**Shipping is local by default (owner rule, 2026-09-29).** “Ship it” authorizes
installing, verifying, and committing the approved video locally. GitHub pushes
and Vercel deployment require a separate batch-publishing request. Follow the
[local shipping and batch deployment rules](README.md#local-shipping-and-batch-deployment-owner-rule-2026-09-29).

## 1. Scope: full production or narrow repair

A **full production pass** creates an original video or prepares a roll or unfinished edit for shipping.
Apply the standards below throughout the candidate, preserving compliant spans
rather than rebuilding them unnecessarily.

A **narrow repair** fixes the named issue in an existing video. Keep unaffected
teaching, audio, visuals, and timing unchanged unless the requested fix requires
an identified dependency. A visual-only repair does not authorize new pauses,
audio cleanup, narration changes, or a course-wide redesign.

State the scope in the edit plan. If the request names a specific defect, treat
it as a narrow repair; if it asks for a complete production edit, apply the full
pass. Identify necessary related changes before building. Complete authorized
work and report unrelated defects separately; propose a broader pass instead of
silently expanding the task. Reuse approval already given for the same work.

Every changed span must meet the applicable standards below. A narrow candidate
may retain known pre-existing defects outside scope, but the review must list
them and must not label it ready to ship. All standard videos must satisfy the
whole-file ship checklist before local shipping. Passing that checklist is separate
from the owner's authorization to ship locally or publish a batch.

### Five questions for every video

Use these questions when planning a lesson and again before handing the
video to David for review. Apply them to earlier videos during a course
review as well. Compare the lesson with the strongest recent work, even
when the current cut already meets the technical standards.

1. **Is the central teaching point unmistakable?** Say in one sentence
   what a student should understand afterward. Check that the example
   and the ending both make that point.
2. **Are we demonstrating ideas wherever possible?** Identify an action
   students can watch and the consequence they can see. Keep words where
   students need to study a definition, prompt or exact comparison.
3. **Would a high school student find this interesting to watch?** Point
   to a question, decision or surprise that gives students a reason to
   keep watching. Flag stretches where only the labels change.
4. **Could we teach the same material more effectively in less time?**
   Identify what a cut would save and what a student might lose. Preserve
   essential reasoning, useful practice and time to read.
5. **Knowing what we know today, would we make this video the same way?**
   Name the strongest alternative you considered and explain what would
   improve for the student. Keep the current approach when it works best.

Record the creative recommendation with specific moments to preserve or
change. **Keep** means the video meets today's expectations. **Refresh**
means targeted changes would help. **Reconsider** means a different
teaching approach or story would materially improve the lesson. Keep this
recommendation separate from the narration verdict. For a narrow repair,
flag broader ideas for discussion and stay within the approved scope.

## 1a. Original animated lessons

The approved *What’s an LLM?* cut sets the animation style. Use the original
*Start Smarter* illustrations, expressive type, textured color and timing as
design references. Choose imagery specific to the lesson. For hybrid edits
apply these directions to original animated scenes.

**Let the narration explain. Let the animation make the idea memorable.**
For revisions, start with the published cut and its source project. Identify
what already works before changing a scene. Keep its imagery, questions,
visual metaphors and rhythm unless a specific teaching or production problem
calls for a change. Carry forward agreed fixes individually. Compare the
same spoken passage in both cuts and retain the original treatment whenever
it communicates the idea as well or better.

### Work With AI visual reference

For the remaining *Work With AI* videos, use the
[Where AI Works Best opening cut](../../output/editorial-review/work-with-ai/direct-opening/where-ai-works-best.mp4)
alongside the original *Start Smarter* animations. The reference opens with
“AI does some things better than others.” and runs 2:18. Start each revision
from that lesson’s own published project.

- Watch the first 13 seconds. The main idea lands before the examples.
  Each grade gets its own moment, with expressive type and one familiar object.
- Around 0:18–0:33, two short questions carry the comparison. The button
  loads and the notebook entries change order. Use an equally clear action
  suited to the new lesson. Preserve the texture, contrast and timing without
  repeating the props or imposing one layout.
- Compare an ordinary teaching scene at phone size with this reference.
  Keep the prompt or sentence intact when students need the actual wording.
  Give the narration room to explain the rest.

### Brand and visual variety

- **Keep the course's visual identity while varying the storytelling.**
  Vary the setting, composition, visual metaphor and action. Keep the
  expressive type, textured color, illustrated objects, contrast and
  purposeful motion of *What's an LLM?*. For a more mature treatment,
  refine the drawing, proportions and details within that style. A real
  portrait or historical photograph can help when identity matters.
  Get approval before adopting a photographic or cinematic style for
  an entire lesson.
- **Before a full rebuild**, compare three proposed frames (including an
  ordinary teaching moment) beside approved course scenes at phone size.
  Hide the branding on both. If they no longer look like the same course,
  revise the design before rendering. Check the same spoken passage in
  the earlier cut for clear explanations or effective motion to preserve.
- **Keep the course recognizable.** Use the [slim navy footer](#slim-course-footer),
  typography, core color palette, conversational narration, music-free
  soundtrack and standard silent URL outro. See §§7 and 9 for the outro
  and occasional sound cues.
- **Teach through motion.** Start with a question, object or problem a
  student can picture. A button that changes to “Loaded” and a pencil
  moving the conclusion of a draft can show the difference between testing
  code and judging a lesson. Let each question land. Show one task at a
  time unless the comparison needs both. Reuse a setting when it works.
- **Use documents, dashboards, chat windows and comparison boards when
  students need to examine their contents.** Avoid making them the default
  setting for explanations. A moving highlight, click or checkmark can
  direct attention, but students should also see what changed and why.
  A simple sketch and a choice can carry an example.
- **Check neighboring lessons when planning.** If a headline, cards and
  recap keep appearing in the same order, try demonstrating the idea
  directly. Reuse a familiar layout when it helps students track a change
  or compare examples. Keep effective scenes and respect the scope of a
  narrow repair.

### Slim course footer

Use the slim navy footer as the default for new course videos and branding
revisions. The [Transformer comparison](../../output/editorial-review/branding-visuals.html)
shows the approved **Slim footer** at 2:25. Earlier reference films still guide
motion, illustration and pacing. Preserve the existing branding on unrelated
narrow repairs.

- Place the course mark and “Be Smarter Than the Tool” at left and the lesson
  title at right on navy (#0f2e7a). Use the [shared renderer](TECHNICAL-RECIPES.md#animated-lesson-production).
  The strip is 56 px high at 720p and 84 px at 1080p. Its logo and lettering
  are 80% of the former header size. Keep the teaching text at reading size.
- Use one branding strip at the bottom. Remove the former header and its
  reserved space. Extend the scene to the top edge. Keep the footer still
  through transitions and the narrated close. The silent URL outro replaces
  the entire picture, including the footer.
- An occasional full-screen animation may omit the footer when the extra
  space makes the action or comparison easier to follow. Use the whole frame
  for that scene and restore the footer at the next scene boundary.
- Keep teaching points, labels and captions clear of the footer and player
  controls. The controls may temporarily cover the branding while paused.
  Check desktop and phone playback with captions and controls both on and off.

### Keep the example easy to read

Apply these rules to every original scene, including inserts and revisions.
The [slim course footer](#slim-course-footer) is the only persistent branding.

- Use one scene title when it helps students follow the idea. For a series
  of skills, use [numbered headings](#number-connected-teaching-points).
  A question can take the heading's place as the example unfolds. Leave out secondary headings,
  right-hand category labels and duplicate window bars by default. Keep
  labels that distinguish speakers, steps or sides of a comparison.
  Make the teaching point stand out through scale, contrast and spacing.
  At phone size, check that students can distinguish the skill from the
  example question at a glance, without adding another title bar.
- Give the example the full area above the slim footer. Extend the background
  to the edges. Remove decorative strips and rebalance the example when
  removing labels.
- **Use the space for what students see now.** Center and enlarge a stand-alone
  example within the readable teaching area. When a heading is present,
  vertically center the teaching content in the available space beneath it.
  Keep the heading steady and move the illustration, prompt and callouts
  together. Allow for the footer, captions and controls. When a second element
  arrives, move the first one up smoothly as the new one enters. Rebalance the
  frame when something leaves. Keep comparison points fixed when moving them
  would make the change harder to follow. Check the opening, reveal and settled
  frame at phone size with captions and controls visible. Leave enough room for
  those overlays without leaving the lower half empty for most of a scene.
- Add a takeaway line only for a distinct teaching point. If it competes
  with the demonstration, give the point its own moment. Keep important
  words clear of captions and playback controls.
- Put the student's words and AI's reply in the conversation itself.
  Follow the [prompt timing rule](#teaching-clarity) below. Simplify the
  surrounding frame first.
- Match the layout to the work. A conversation, a marked-up draft and a
  basketball court need different arrangements. Repeat a structure when it
  helps students compare examples.

During review, pause on an ordinary teaching scene from every lesson at
phone size with controls and captions visible. Check that the eye goes
first to the work and that no essential text is covered.

### Number connected teaching points

- **Number the points students should follow as a set.** During planning,
  identify connected steps, moves, reasons, checks and comparison points.
  Start each set at 1 and number it in teaching order, even if the narrator
  doesn't say the numbers. A sequence of actions has an order. For reasons
  and comparisons, the numbers help students find their place without
  implying a ranking.
- **Use one primary numbering sequence at a time.** Reserve yellow circles
  for the main teaching points. Use checkmarks or bullets for supporting
  actions, arrows for process diagrams and repeating loops, and ordinary
  numbers for data, positions and quantities. In *Evaluation Matters*, for
  example, keep **1 Quick review** above the checklist for Read, Understand
  and Validate. Start again at 1 when a new, distinct set begins.
- **Use one number per point.** In an overview, put it beside the point's
  label. Repeat the same number and wording in the individual heading and
  any recap. Keep the number with the heading through changes of example.
  Bring them in and take them out together. A set can start directly with
  its first point. Skip extra overview screens, title bars or spoken counts
  added solely for numbering.
- **Give standalone lists room for their own design.** When questions,
  actions or section names share one screen and stay there, keep a strong
  existing layout. Cards, color and staggered reveals can guide the reader.
  In the *Work With AI* opener at 1:00 and 1:14, keep the colored numbers
  and the question cards. Use the shared yellow circles when students
  follow the same points across separate scenes.
- **Use the circle from *Does AI Think?* at 2:13.** Place a bold, dark
  numeral in a solid yellow circle immediately left of the heading. Center
  the pair as a unit, or align circles in a column for a list. Use the
  [shared drawing instructions](TECHNICAL-RECIPES.md#numbered-headings).
  Keep the examples and animation varied around that consistent cue.
- **Keep the circle meaningful.** Leave single ideas, unrelated examples,
  and the two sides of a comparison unnumbered. Keep quantities, token
  positions, chart labels and other data in their own visual style.
  In *How AI Answers*, number Tokens, Positions, Starting vectors and
  Layers from 1 through 4. The eight positions below the words remain
  plain numbers. “Follow the last token” begins the demonstration.

Apply this to original scenes and revisions within scope. Preserve the
artwork of canonical lesson boards. An editorial highlight ring on a board
has a separate purpose under §5.

### Visual variety across a section

- **Choose a memorable moment for each lesson.** Identify the image or
  action students should remember a week later. In *AI is Different*, the
  marked-up playlist makes unstructured data tangible. In *Document Trap*,
  finding the buried tournament exception can be the moment of discovery.
- **Choose a setting that fits the work.** The entire area below the navy
  bar can become a document, court, photograph, blueprint or chat window.
  Use a checkerboard when it helps organize the scene. Use Post-its for
  ideas students might move, sort or group. Mark up an essay on the page
  and compare chat replies in their original setting.
- **Vary the treatment and pace.** Consider photography, editorial
  illustration, technical diagrams, handwritten annotations, realistic
  interfaces and animated type. Preserve the high-school tone, contrast
  and readability. A quick sequence can show the range of examples.
  A difficult comparison deserves a longer hold. A strong still can
  carry the narration on its own.

**Before section approval**, make one contact sheet with representative
frames from every video in course order. Include ordinary teaching scenes
alongside memorable moments. Skip transitions and the shared outro. Hide
lesson titles on the review copy and compare neighboring rows. Can you
tell the lessons apart by the work students see? Flag repeated staging
that obscures the differences. Keep recurring examples that help students
follow an idea across lessons. Check pacing in playback.

This is a section-level design review. It leaves narration verdicts,
canonical board requirements and narrow repair scope unchanged.

### Teaching clarity

Watch the scene with narration at normal speed. Can a student follow the
idea and remember the image? Reserve a readable pause for wording or evidence
students need to inspect, compare or reuse. Keep captions complete throughout.

- **Explain in complete thoughts.** Use a full sentence for a definition,
  cause, distinction or exception when shortening it would lose meaning.
  Short labels work for categories, steps and parts of a diagram. A clear
  visual can show a relationship on its own.
- **Reveal spoken text in complete thoughts.** For prompts, replies and
  other examples students read along with, show each complete sentence
  as the narrator begins it. For a long sentence, reveal one meaningful
  phrase at a time. Show all lines of a thought together, even when the
  text wraps. Keep earlier lines visible and stationary as the example
  builds. Reserve typing effects for demonstrations where the act of
  typing teaches the skill. Skip letter-by-letter animation, word-by-word
  builds and wipes across the text in other examples.
  In *Thinking & Research*, “Help us divide this project among four people.”
  appears together. In the college prompt, “undergraduate research
  opportunities” appears as a single phrase.
- **Keep the example visible through the explanation.** When the answer
  depends on context, highlight the clues in place. Keep the original
  question or sentence, the relevant clues and the result together long
  enough to compare them, even if the example appeared earlier.
- **Show reusable wording in full.** Give students time to read and copy
  a prompt, sample question or instruction. Make room by removing decoration,
  shortening headings or revealing one example at a time. Preserve legible
  type and keep the answer hidden until the intended reveal.

In *Transformer*, keep “Please turn on the light.” and “The empty suitcase
felt light.” visible as the narrator explains the two meanings. Highlight
“turn on” and “empty” within their sentences, then connect each “light” to
its meaning, “brightness” or “not heavy.” Keep both completed rows visible
for comparison. In the next example, trace each “it” back to “cat” or
“milk” within its own sentence.

### Visual storytelling

**Show real-world examples unfolding.** When the narrator describes an
action, let students see who does what and what changes as a result.
In *Big Upside*, show the phone finding a line on a menu and reading it
aloud. A card labeled “Menu” leaves that work to the narration. Use type
for definitions, distinctions, questions and conclusions. Keep essential
spoken explanations and captions accessible.

During review, mute each demonstration. Can you follow what happened
from the pictures alone? If only the words change, revise the action.
Then restore sound and check the timing. When sound is part of the
example, give it a visible counterpart, such as a highlight on the exact
line being read and a waveform that moves with the voice.

Pick the simplest treatment that makes the idea stick. A single image,
an animated question or a well-timed reveal may be enough. These are
options, with no required sequence or quota of examples.

1. **Demonstrate the change.** Show the starting situation, the action
   and its effect. In *Prompting Matters*, edit a weak prompt in place
   and show which part of the response improves.
2. **Illustrate the relationship.** Use a diagram, comparison or worked
   example when it makes the pattern easier to see. In *Embeddings*, keep
   the two identical cola rows aligned as the citrus scores appear. Let
   students see which value separates the drinks.
3. **Explain what the picture leaves open.** Use clear narration and
   complete on-screen wording for the reasoning, qualifications or
   instructions students need. If a comparison already makes the point
   clear, give students time to study it and leave out redundant text.

When students have enough evidence to predict the answer, occasionally
give them a beat to try. In *Curiosity*, freeze the basketball replay,
ask where the opening is, then trace the defender’s movement and reveal
the gap. Check that highlights, narration and captions preserve the
surprise. Give students time to read the result. Keep course activities
on the page.

### Teaching and production

- **Design for high school.** Use bold, legible type, strong contrast, clear
  illustrations and purposeful motion. Skip smiling objects, stars with faces,
  decorative sparkles, exaggerated bouncing, nursery-rhyme imagery and cute
  sound effects. Familiar phrases can be shown as text when the lesson uses them.
- **Show the action first.** For new animations, default to objects, hands,
  diagrams and the work itself. Leave out cartoon presenters, smiling avatars,
  oversized heads, dot eyes and machines with faces. In the Chinese Room,
  follow the note under the door, show the rulebook lookup and follow the
  reply back. For two coworkers, show their prompts and the plans on their
  screens. If a person is essential to the explanation, use natural proportions
  and restrained expressions. A neutral scan icon can explain face recognition.
  Check every return to the example, including cutaways and recap graphics.
- **Use the [slim course footer](#slim-course-footer).** Check the logo,
  lesson title and clearance for moving elements through every transition.
- **Write for the ear.** Use a conversational voice that respects a capable
  beginner. Preserve the meaning, definitions, qualifications, worked examples
  and required closing words. Align the page, audio, graphics and transcript.
- **Plan the sequence.** For each teaching point record the narration, on-screen
  action, timing and any reveal. Use §1b for actual course boards. An original
  demonstration can explain the same principle with different visuals. It does
  not need a JPG insert, camera zoom, outline or realistic photo just to satisfy
  a board rule. Use §7 for the final takeaway and outro.

## 1b. Review the board plan before the first build (owner rule, 2026-09-16)

For each actual course board in scope, include a brief highlighting and camera plan.
Inspect the current assets and follow the actual narration. Present one row per
board in scope, using its exact title; for a narrow repair, list only affected
boards and preserve previously approved treatment elsewhere.

| Board | Highlighting sequence | Camera | On screen / breaks | Reason or exception |
|---|---|---|---|---|
| <exact title> | <whole card, then named sections as spoken; or whole card throughout; or unmarked> | <full board; or full view then complete-card zoom> | <planned seconds on screen; where it cuts away and to what (rule 8b)> | <brief reason, only where useful> |

- Brief examples supporting one idea normally use a whole-card outline throughout
  that card's explanation. Numbered items alone do not require separate rings.
- When narration meaningfully explains distinct sections, introduce the whole card
  with its outline, then replace that outline with one around the named section
  as it is spoken. Follow sections, not individual sentences. Use one outline at
  a time unless the narration explicitly compares multiple targets.
- Apply the full-board opening and compact/dense rules below. Zoom only when it
  materially improves readability, keeping the complete active card visible,
  including its illustration, title, and bottom section. Tall cards may gain little
  from a zoom. Flag uncertain framing for a preview rather than promising a benefit.
- Identify unusual treatments and their reasons. Do not add pauses to accommodate
  outline changes or camera motion.
- Identify engaging Notebook graphics/animations to retain, with source timestamps
  and the teaching purpose they serve. For each proposed visual repair or
  replacement, identify the specific problem and how the change improves teaching;
  separate content corrections, production-standard cleanup, and optional polish.

Present this with proposed narration changes and selective pauses as ONE edit
plan for David's approval before the first build. Analysis, timing measurements,
and previews needed to make that plan reviewable can proceed. Once approved,
execute the plan without asking again unless a material change becomes necessary.
Existing approval of the same treatment remains valid. The plan is a production
proposal, not a factor in the narration verdict or authorization to ship or publish.

## 2. Every course board is the current page asset

**Section opener exception (David, 2026-11-11):** For the five section openers,
board appearance is optional. Uploads support accurate narration; they do not
require an on-screen insert or a board walk. Keep useful illustrated scenes
instead when they serve the opener. If a course board is used in the finished
edit, use its current canonical asset and apply the relevant treatment below.
The current guiding questions and existing closing lines remain spoken requirements.

Wherever the roll shows a lesson board, the candidate shows the exact current
JPG asset from `course-assets/<lesson>/` as referenced by `index.html`, never
Notebook's rendering of it, however close it looks. The replacement starts at
the source's own visual cut into the board and ends where narration leaves it
(sequential frame decode; never narration timing alone). A face-free upload
variant is never the shipped visual; the illustrated page board replaces it.
Use the existing JPG directly; do not recreate its HTML or reflow its text.
A temporary padded video canvas may fit the asset to 16:9 without changing the
canonical file. Recheck highlight coordinates when an asset changes. Current
assets, rather than superseded copies retained for old videos, govern new inserts.

This applies to actual recreations of course boards, not every Notebook diagram
or animation that teaches the same idea. Independent supporting scenes are judged
under rule 8 and can remain within a board's topic block (rule 8b).

## 3. Open at full view

Introduce a course board in a complete, unmarked view. Use the house side
bars where needed. Bring the board in with the introductory sentence and keep
it whole for at least two seconds. If the first item is named later, stay whole
until then. If the first item arrives earlier, show the complete board first,
bring in its ring on the spoken cue and defer the zoom until the two seconds
have elapsed. Do not add a pause for the camera. Closing boards use §7.

## 4. Compact or dense: decided by text, not structure

Every board has cards. The treatment depends on whether the text is legible in
the full view on the delivered 1280x720 frame.

- **Compact** (all card text reads comfortably at full view): stay at full
  frame for the whole span. Rings pop card to card at spoken onsets. At most a
  restrained whole-board push (4 percent, reached at 30 seconds, never more, and capped so every ring stays inside the frame with a margin). No dives, no pans.
- **Dense** (text needs zoom to read): full view first (rule 3), then dive to
  the complete active card at its spoken onset, pan smoothly to the next
  complete card as narration moves, and pull back to the full view for the
  takeaway or summary. One uniform dive window for all cards on a board.
  Never crop inside a card.

Judge legibility by looking at the full-view frame, not by counting cards.
Record the decision in the manifest (`density`). Calibration from David's calls
(2026-09-11, How AI Answers): the four-card Before the Answer Begins board and the
two prediction tables are dense; the two-card Why the Final Token Matters board and
the four-step strip under the Inference illustration are compact, because their
text reads at full view. AI Chat boards are always compact (Next Level Moves,
2026-09-11): never dive into a conversation; ring each speech bubble in turn at
full view, and the ring traces the bubble's own border, not the text inside it.

## 5. Course-board rings: ours only

- Outline only, drawn after the camera crop, rounded corners. No fills, tints,
  chips, or Notebook washes on course boards. Supporting Notebook scenes may
  retain their own effective emphasis and animation under rule 8.
- **Stroke weight is a fixed on-screen width** (owner rule 2026-09-26): 6 px at
  1080p, which is 4 px in the 1280x720 delivery frame, whatever the camera's zoom
  on the board — full view, dive, or pan. `ken_burns_path.ring_px(out_h)` is the
  single source of truth. Apply this to new builds and approved board changes.
  Leave historical releases alone.
- One ring per point being made. A whole-card ring traces the card's outer
  boundary. Two card layouts, two rules (owner, 2026-09-21): when the cards are
  columns inside one shared white box (Why Hallucinations Happen, Check the
  Claim), the ring runs the full height of that white box, top edge to bottom
  edge, never just the text (Hallucination v10); when the cards are separate
  rounded white cards on the stage (How Skewed Data Distorts the Picture, Three
  Questions That Reveal Bias, How RAG Works), the ring hugs that card's own
  measured edges on all four sides (Training Bias v6). Measure the card's own
  edges, not the stage colour: separate cards cast a soft drop shadow (4–8 px
  at the sides, ~14 px below) that a "not stage colour" test swallows, which
  floated every Training Bias v5 ring a shadow's width outside its card. Take
  the illustration tile's x extent and top for the card's left, right, and top,
  and the last near-white row above the shadow for its bottom. Do not reuse
  another board's rects. Navy refrain boards (Traps Ahead, the
  creeds) ring each line in the creed gold `#f2cf5b`, tight to the text
  (owner rule 2026-09-21, Avoid Traps opener v6). A component ring inside a card sits at least 16 px inside the card,
  clear of dividers and arrows, sharing the card's rails when sections stack.
- Color comes from the card's locked accent token (green `#0f7a4a`, teal
  `#0e8f86`, blue `#1652f0`, editorial purple `#4f2fc4`, amber `#a9760c`, red
  `#c41f28`). Titles, whole-board points, and takeaway banners use `#6e51ff`.
  The banner ring traces the full gold banner edge to edge.
- Rings start at the spoken onset of their target and replace one another
  unless narration explicitly combines points. A board discussed only as a
  whole stays unmarked.
- Mechanism: use the unmarked canonical JPG, record complete component bounds
  in its image coordinates, and let `ken_burns_path.py` draw rings after cropping.
  For a temporary padded canvas, translate bounds by the exact placement offset.
  Never bake rings into the asset. Browser capture is only a fallback for a live
  component that has no canonical image; see the retrofit playbook.

## 6. Pauses: selective breathing room (owner rule, 2026-09-15)

This replaces the automatic one-second pause at every major idea boundary.
Listen at normal speed. Add a pause only when students need time to absorb
an idea, read, compare examples or predict an answer. Preserve transitions
that already feel natural. A new heading, section, or board is a place to review,
not an instruction to add silence.

A substantial conclusion, a demanding example, or a clear change of subject may
benefit from breathing room. Closely connected points usually do not. Do not
routinely pause between a board's introduction and its first item, between its
cards, or before its takeaway. Judge comprehension and flow, not box structure.

Before building, include proposed pause locations in the edit plan for David's
review. For each, give the source timestamp, a brief reason, the existing natural
gap, the proposed total gap, and how much time would be added. Account for the
natural gap already present; never automatically add a full second on top of it.
There is no universal one-second minimum. Once the plan is approved, execute it
without asking again unless the pause plan materially changes.

- Use matched room tone from the source with short crossfades, not digital zero.
  Preserve complete words and natural breaths.
- Hold the relevant preceding visual through the pause; begin the next visual
  with the next spoken idea.
- Measure edited pauses in the final encoded file with `silencedetect` and
  report their actual intervals against the approved plan. Listen through each
  transition to confirm it helps comprehension without dragging or creating an
  audible noise-floor cliff. State any listening that remains undone.

## 7. The standard close

**Match the closing graphic to the narration.** For every new or revised
lesson close, show the approved takeaway word for word, in the order students
hear it. Check the final voice track, graphic and captions against one another.
If the recorded words and the approved lesson copy differ, resolve the wording
before rendering. Wrap lines for phone readability and keep each complete
thought visible long enough to read with captions on. Leave out paraphrases,
extra badges and second summaries. This applies to standard boards and
animated takeaways. The silent URL card follows separately.

For lessons with a standard closing board, use the current canonical closing
JPG referenced by the page. For a video canvas,
`make_close_board.py --lesson <lesson-id>` reads that asset through
`CLOSE_BOARD_ASSETS` and reads its matching closing copy from `CLOSE_BOARDS`; do not retype or
recreate the pill/sticky, change the white background, or alter its proportions.
The closing board has its own 48-frame hold, 150-frame push to 1.2x, and a settled hold
at 30fps. Longer narration adds hold time, not more zoom. Preserve compliant closes
in narrow repairs. Replace Notebook's own ending in full production. AI Brain
Break is exempt from the closing board. An approved animated takeaway can
serve as the lesson close, as in *What’s an LLM?*

**All new course videos end with the same silent outro.** Finish the last
line, allow a brief reading pause, then dissolve to [the full-screen navy
card](assets/course-outro.png) over 0.30 seconds. Hold it still for three full
seconds through the last frame. At 30 fps this is a nine-frame dissolve and a
90-frame hold. Preserve the logo, course title, “AI Predicts. You Decide.”
and BeSmarterThanTheTool.com exactly as approved. Keep the branding strip,
music, speech, sound effects and captions off the outro. Use it only once.
The two closing lines are the last words spoken. They do not include a URL
or sign-off. Omit the outro on raw generation requests and scene previews.
Leave the ending intact on a narrow repair unless the ending is in scope.

## 8. Preserve engaging Notebook graphics and animations (owner rule 2026-09-29)

**Choose visuals for their teaching value.** Keep engaging Gemini Notebook
graphics and animations when they support the narrated point and do not contradict
the lesson. An animation may explain a process, relationship, or change more
effectively than an inserted still. Preserve its useful motion, sequence, and
timing; do not flatten it or replace it merely because we can create a cleaner
graphic, a course board exists, or its example is absent from the lesson text.

Added examples and visual analogies are acceptable when they make the lesson
clearer, remain consistent with its meaning and qualifiers, and do not introduce
misleading claims. Illustrative numbers and charts can express a lesson's point
without being sourced statistics. Do not reject them solely because the values
are unsupported; judge their role and meaning in the narrated scene. Distinguish
that use from a consequential factual claim or a false attribution to a source.
Clarify an example as illustrative only when needed for understanding.

Owner calibration (2026-09-29, Why Learn AI? Version 2): retain the animated
capability chart at 0:44–0:49 and cumulative project/experience chart at 1:46–1:51,
including their numbers. They express improvement and learning through projects;
the owner approved both as effective illustrations. No numerical cleanup or added
disclaimer is required for these spans. This does not approve every numerical
claim elsewhere; assess each in its teaching context.

Review the scene in motion with its narration, including revealed labels, arrows,
numbers, and the final state. Ask what the student will understand from it. If it
teaches the intended point accurately and engagingly, retain it. A still frame
alone cannot establish whether an animation works; disclose any unviewed motion.

When a scene has a specific problem, prefer the smallest effective repair that
preserves its teaching value: correct a label, remove a misleading number, or
retime a reveal before replacing the whole scene. Replace it when it contradicts
or misleads, obscures the point, distracts, or fails an applicable production
standard. Identify that reason separately from optional aesthetic preferences.
Use rule 8d when an existing scene cannot serve the teaching need effectively.

Actual course-board recreations still receive the canonical asset and treatment
(rules 2–5); independent supporting graphics are not board recreations merely
because they explain the same point. Keep useful scenes around and within board
topic blocks under rule 8b. Do not invent course-style boards for the video; a new
supporting image follows the owner’s photographic preference in rule 8d. The
Notebook stock-photo and mark cleanup rules still apply.

Inspect the actual source for a NotebookLM corner mark. Track its presence
per roll. Kept scenes should transition cleanly to unmarked boards. Check the
encoded result and inspect any frames the existing renderer flags. Preserve the
course logo and intentional website credits. Historical observations about a
generation setting do not establish the behavior of a new roll.

## 8b. Use supporting drawings to break up a board run (owner rule 2026-09-12)

A lesson whose boards would otherwise run back to back for minutes is less
engaging than one that breathes. Make Your Move v4 set the pattern: from the
first career board to the close, every board is interleaved with Notebook's own
drawings, and the narration and pauses did not change.

**When (owner call 2026-09-12, widened 2026-09-23):** apply this by default when a
run of boards would otherwise exceed about sixty seconds without a Notebook scene
between them, and, from 2026-09-23, whenever a single board would sit on screen
for more than about twenty seconds. David's note after the Where's the Line? pre-roll
review: the weakness in many shipped videos is boards held too long; a board plus
Notebook's drawings under the same narration engages, a board alone does not. The
hold is fixed here, in the edit plan, never at upload: the 2026-09-23 A/B on Where's
the Line? showed that removing the board images from the upload does not shorten
Notebook's holds (it holds its own diagram for the same topic block) and costs the
narration (1/7 required lines against 7/7). A lesson with short boards and Notebook's
own scenes between them is left alone. (Your Choices was the old example; its two
50-second board runs were broken with donor drawings from two rerolls, 2026-09-26.) The 1b board plan states each
board's planned on-screen time and where it breaks; every candidate's report states
the longest unbroken board run and lists every supporting illustration used and where, so David
can pull any of it back before shipping.

**Where the pictures come from (2026-09-23):** first the roll's own drawings (for
that beat, or re-timed from a beat whose narration was cut); then drawings from
OTHER ROLLS of the same lesson, used as `keep(..., video_src=<roll>, video_from=...,
video_end=...)` (Where's the Line? v2: a roulette table and a betting phone from two
other rolls under the base roll's invented-statistics slides, a keyboard drawing from
a third under a drawn person); then the live video's own drawings when a reroll
replaces it (Layers v3: the live animation under the scale beat). Donor drawings
carry the same bans as the roll's own (no photographs or photorealistic imagery,
logos, misleading numerical claims, recreated course boards;
illustrated people may appear in the source under §8c). Screen the selected
art for the high-school audience under §1a.
Independent examples and animations explaining a board's idea are allowed under
rule 8; matching the topic does not make a scene a recreated board.
When available drawings are weak, repetitive, misleading, or missing, propose a
custom supporting illustration under rule 8d. If no relevant illustration is
planned, say so in the report and let the dense dive-and-pan carry the board;
do not invent decorative filler.

- **Under a board's introduction.** Where Notebook drew a scene for the sentences
  that introduce a board, keep that scene and bring the board in about three
  seconds before its first item rings (the full-view rule still holds). Where the
  intro's own picture was a Notebook rendering of the board, re-time a Notebook
  drawing from elsewhere in the roll under it, typically one drawn for narration
  that was cut (`keep(..., video_from=<source frame>)`).
- **Inside a long board.** After an item's ring has held for a few seconds, cut to
  the drawing Notebook made for that item's narration, and return to the board
  about one second before the next item's title so the cut back lands on a
  still view, not on a moving dive. Use a relevant existing drawing or a custom
  illustration included in the approved edit plan under rule 8d; never invent filler.
- **Never** a Notebook rendering of a course board, with or without its
  highlight, even for a second (rule 2). Check every in-time span against the
  roll's scene cuts: Notebook often cuts from a drawing back to its board render
  mid-sentence.
- **Between boards.** Keep Notebook's hand-off scenes (Curious & Flexible kept
  the Weekly AI Updates sketch rather than jumping board to board).
- Everything still passes rule 10: transition guard at every seam, corner mark
  cleaned on re-timed frames, and the audio untouched.

## 8c. Notebook stock photographs never ship (owner rule 2026-09-13)

Notebook drops stock photographs into its rolls: people, machines, buildings,
old computers. None of them ship, whether or not a watermark is visible and
whether or not a person is in frame. Two earlier rolls surfaced Getty watermarks
mid-span, so the source and license of any Notebook photograph is unknowable
from the frames, and a public course video cannot carry that question.

Notebook source prompts keep this sentence verbatim (owner rule 2026-09-26).
"No photos or photorealistic imagery. Illustrated, cartoon, and stylized people are allowed."
At edit time, apply the high-school audience check in §1a. Keep appropriate
drawings. Replace childlike characters and mascots with the action or example
they represent. Photographs and photorealistic people from Notebook never ship.
The owner’s 2026-09-29 preference for newly generated
supporting images is different: realistic high school students, under rule 8d.
That preference does not authorize unknown-source Notebook stock photographs.

Cover every Notebook photograph span with a suitable supporting image: its own drawing from
elsewhere in the roll (`keep(..., video_from=)`), a drawing from another roll or
the previous live video of the same lesson (`keep(..., video_from=, video_src=)`),
or a custom supporting illustration under rule 8d. A still from the roll's own
next drawn scene may also fit. Match the
narration where a drawing exists for it: Why Learn AI v3 borrowed the live
video's Macintosh, gear-bolt-globe, and Winning the Race drawings under exactly
the lines they were drawn for. The candidate's report lists every photograph
replaced and what covers it. Course boards that contain the course's own
photographs (the career boards, the study boards) are page assets and are not
affected by this rule.

## 8d. Custom supporting illustrations (owner rule 2026-09-29)

The repeatable audit, illustration, timed-state, and contextual-review process is
the **[Learning Illustration Pass](LEARNING-ILLUSTRATION-PASS.md)**. Its playbook
consolidates the established workflow and approved visual references (2026-10-08).
Use those references before creating new scenes to preserve the treatment the
owner has approved. This section continues to govern the underlying style rules.

When Notebook graphics are weak, repetitive, misleading, or missing, propose a
purpose-built illustration that supports the specific narrated idea. First apply
rule 8: preserve effective Notebook graphics and animations, and consider a
targeted repair before a replacement. State the teaching benefit of the new
illustration; visual consistency or polish alone is not a reason to replace an
effective animation. Use canonical assets for actual course boards (rule 2).

These style rules apply to custom editorial inserts. Original animated
demonstrations follow §1a. The prompt restrictions in §8c apply to NotebookLM
source generations.

**Style for custom editorial inserts (owner direction 2026-09-29)**

- **People and settings:** use realistic, photographic-looking high-school-age
  students with natural proportions, expressions, and poses in believable school,
  home, or study settings. Avoid cartoon, anime, exaggerated features, and a
  childish illustration style. Use realistic objects for accompanying scene inserts.
- **Course fit:** take current course imagery as the visual reference for maturity,
  color, lighting, and level of realism. Keep related custom scenes visually
  consistent. Do not default to a sketchbook or cartoon style merely because the
  surrounding Notebook scenes are drawn.
- **Clothing:** ordinary student clothing is appropriate. Video-only supporting
  images do not need Dallas Stars jerseys or the exact characters used on lesson
  pages. Actual course boards still use their canonical assets.
- **Show the intended action:** the picture must make the narrated idea clear.
  For “make something real with AI,” show a student using AI to create a usable
  result, with the AI interaction and resulting work visible. Drawing or crafting
  by hand alone does not communicate that point. Choose the scene for what it
  teaches, not just an attractive person at a laptop.
- **Explanatory graphics:** use clear diagrams, charts, or process visuals when
  those explain the idea better. They need not contain a person or imitate a
  photograph. Keep them readable at the final video size, with minimal text.

Purpose-generated photographic-looking assets are allowed; rule 8c still excludes
unknown-source Notebook photographs. Preserve effective existing Notebook drawings
and animations under rule 8. This style rule governs new custom graphics and is
not a reason to replace useful existing motion.

Keep text minimal, and avoid misleading numerical
claims or diagram relationships. Illustrative values follow rule 8. Each new graphic should help explain
that moment, not merely decorate the break.

Include the illustration's purpose and placement in the edit plan (rule 1b),
reusing approval already given for the same work. Preserve approved narration
and timing for visual-only replacements. Inspect the final encoded result for
accuracy, readability, cropping, and transitions; the source illustration alone
is not sufficient verification. Retain the final asset and its generation/edit
prompts with the build record, and list its output span in the review.

Layers v9 is the reference example: replace repeated stack imagery with a long
number row showing the two tracked values, then a separate illustration of “it”
through successive updates. Both pictures support their narrated beats while
the approved audio and duration stay unchanged. Custom illustrations supplement
the canonical boards; they do not replace or restate them as newly designed boards.

## 9. Narration changes and targeted repairs

### Google AI Studio narration

Use **Google AI Studio for the entire narration** of new videos and
substantial revisions, including the opening, transitions and closing.
A change to the teaching sequence or a rewrite across several sections
counts as substantial. Do not re-record approved videos just to standardize voices.

1. Start with the current lesson and agreed edits. Write the full script
   and get David’s approval before recording. Include essential definitions,
   questions and the exact spoken close. Use the five review questions above.
2. Give David one copy-ready block of spoken words. Keep production notes,
   timestamps, sound effects and the silent outro outside the block. David
   records one continuous take with his established Google AI Studio voice
   and settings. Keep those settings unchanged unless he requests a change.
3. Save the take and matching script. Check the recording against the
   approved words and listen for delivery issues. Time the animation,
   reveals, thinking pauses, sound effects and captions to the actual take.
   Keep effective existing artwork and retime it as needed.
4. For later wording changes, record only the affected passage with the
   same voice and settings. Include a neighboring sentence when it improves
   the join. Audition the result in context and refresh captions and transcript.

Use the NotebookLM preparation and roll comparison procedures for existing
NotebookLM projects or when David requests that workflow. A narrow repair
keeps the approved voice and follows the rules below.

### Conversational narration

Write and edit as a teacher talking to one capable high school student.
Apply these principles across the course, including original animations
and NotebookLM edits.

1. **Direct attention to evidence.** Skip announcements such as “This
   graphic shows…” Keep a cue like “Notice the center column” when it helps
   students find the starting odds before the values change.
2. **Get to the idea.** Ask the question or begin the example directly.
   Keep transitions that explain why the next idea follows, identify a
   speaker or orient the listener. Preserve required wording, including
   the shared section opener introduction and the closing lines.
3. **Ask questions students can think through.** When the two cola scores
   match, ask “If the numbers are identical, how can we tell these drinks
   apart?” Let students consider the evidence before revealing citrus.
   Use questions selectively.
4. **Let students read illustrative details.** In *What Is AI?*, let the
   essay topics appear without reading the whole list. Speak the essential
   teaching, worked examples, qualifications and conclusions so listeners
   can follow the lesson with the screen out of view.
5. **Leave room to think.** Give students time to read a reply, compare
   results or anticipate an answer. Hold the relevant visual and check
   the timing with captions on. Follow §6 for selective pauses.

### Redundancy and reinforcement

Ask **“If we removed this, what would the student lose?”** Keep repetition
that helps students understand, remember or apply the idea. If nothing
meaningful would be lost, propose a cut. Set no target runtime or percentage
reduction.

- Keep a demonstration after a definition, a second example that exposes
  an exception, or a summary that connects ideas. In *Embeddings*, returning
  to the two colas with a citrus score lets students distinguish them.
- When an example returns, give students a new task. In *Transformer*,
  keep the full sentences visible and let students work out what “it”
  refers to before revealing the connections.
- Trim repeated introductions, explanations that merely describe a visible
  action, extra examples that prove the same point and recaps that just
  repeat a list. Preserve essential spoken reasoning, context, reading time
  and repeated safety instructions, especially in *Support Trap*.
- **Give the lesson one ending.** Treat the two required closing lines as
  one takeaway. Remove earlier conclusions that compete with it. Follow
  [the standard close](#7-the-standard-close) for the reading pause and
  silent URL outro. Preserve approved exceptions for activities.

### Editing existing audio

Preserve the approved voice and delivery wherever possible. Try a precise
cut or timing adjustment first. Within the same take, remove a word or
phrase only if the remaining sentence is clear and the join sounds natural.
Use a new recording when it materially improves the lesson. The separate
rules for combining takes still apply.

Leave background music out of new productions. Keep cues
sparse and tied to an action, such as a countdown, typing or a tap. The
narration should remain clear throughout. The outro is silent. A visual-only
repair preserves the approved audio, including any existing score.

For a [Google AI Studio production](#google-ai-studio-narration), use a
matching pickup when an edit needs new speech. For a narrow repair to an
older production, a complete line from a matching take can work. Check
the voice, surrounding words and delivery before using it. Get David’s
agreement before introducing a different narrator.

Record the source, exact wording, timing and purpose of changes. Match pace,
level and tone. Audition each join in context and check the full encoded mix.
Update the graphics, answer timing and captions wherever the new line affects
them. Reuse approval for the same work.

**Best-of grafts for NotebookLM edits (owner rule 2026-09-14).** When the review's best-of plan
names a beat that the alternate roll teaches better, the candidate carries that
beat as an audio graft from the alternate roll, by default under the course board
that beat belongs to: the board leg is sized to the grafted audio and its rings
follow the alternate roll's onsets. David's approval of the plan (quoted pairs,
timestamps, and selected roll) authorizes these grafts. The report lists every
graft with its output timestamps
for listening. A beat that would have to sit under Notebook's own drawing is
grafted only when the scene can carry it without an orphan beat; otherwise it is
reported as richer-but-not-grafted.

## 10. Before handing over

The review record (`video-audit/<slug>-repair-<date>/REVIEW.md`) states the scope,
source identities, changed spans, and whether it is a narrow repair or a full pass.
For a narrow repair, apply the checks below to the changed spans and affected joins;
report broader checks not performed and any known pre-existing defects. A full pass
also completes the whole-file ship checklist.

1. Decoded frame count equals the plan; each leg decodes its span exactly.
2. Run `transition_guard.py` on every declared boundary and inspect the strips.
   A hard cut must land directly on the destination. For a planned wipe or
   dissolve, check the whole transition and both settled frames against the
   plan. Record each flagged interval, the detector result and the visual
   finding separately. A verified intentional transition can pass manual review.
   Investigate unexplained spikes and fix stray frames before shipping. Never
   lower the threshold to hide a warning.
3. Each edited pause measured against the approved selective-pause plan, with
   listening checks and any unverified transitions reported.
4. For boards, check density and full-view openings, then inspect each settled
   highlight at full resolution. Confirm bounds, complete cards and the fixed
   stroke from §5 at each zoom.
5. For animation, inspect the slim footer, examples, timing and answer reveals.
   Check each [connected set](#number-connected-teaching-points) for missing
   numbers, consistent labels and circles that stay beside their headings.
   Check that supporting actions and loops do not start a competing count.
   Check the final words, captions and ending under §7 for all new videos.
6. What was not auditioned. Transcripts and correlations never certify audio;
   the joins David must listen to are listed with timestamps.
7. Record remaining issues, approvals and actual release status under the shared workflow.
