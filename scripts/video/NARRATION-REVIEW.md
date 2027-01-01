# Narration review (owner rule, 2026-09-10)

Read this file completely before reviewing a lesson video. It replaces the r5
grader and every numeric rubric. There are no scores, dimensions, or totals.

Review for a high-school student who may watch instead of reading. Apply the
same teaching standard to original animations, edited NotebookLM recordings
and mixed productions. References to multiple rolls apply only when comparing
recordings. For new videos and substantial revisions, check the complete
[Google AI Studio recording](EDIT-SPEC.md#google-ai-studio-narration)
against the approved script. Flag local issues for same-voice pickups.
The [shared workflow](README.md) defines each production method.

## The one question

For the five section openers (David, 2026-11-11), judge the analogy, all current
guiding questions spoken once in order, and the existing closing lines. Leave
the guiding questions unanswered for later lessons. Showing an uploaded board
is optional; its absence does not fail the roll or require an insert. Immediately
before the questions, introduce the current count for that section.

- In Avoid Traps, say “This section will help you answer two specific questions.”
- In the other four openers, say “This section will help you answer three specific questions.”

Standard lesson videos keep their existing rules.

**Does the narration teach the current lesson accurately, clearly, and
completely?** A student who watches instead of reading must lose no essential
understanding. Everything else about a roll is editing work.

**Selecting the finished video's sources (David, 2026-11-11):** Compare the live
video and new rolls for engaging graphics as well as narration. Narration
completeness or exact wording alone must not determine the chosen video. Choose
the visual spine and narration source independently when needed, preserving
stronger live graphics and their motion while repairing spoken requirements.
Do not carry weaker new artwork or prolonged generic picture reuse into an edit
merely because that roll supplies the required questions and closing words.

## Required inputs

1. The current lesson. **The current lesson in `index.html` is the authority**: the
   essential teaching points are what a student reads there. Read it as an
   editor; it is the grounding source, not presumed infallible. The Markdown
   listed in the registry is the NotebookLM upload source. For an original
   animation, also check the approved script or timed scenes. It may carry more than the page (video-prep nuance such as Support
   Trap's activity detail); teaching taken from it is an accurate addition, not
   an error. If the Markdown lacks something the page teaches, that is a
   materials bug: fix it before the next roll and say so in EDITING NOTES.
2. The complete timestamped transcript of the candidate
   (reviewed English VTT or the `transcript.txt` from `grade_bundle.py`). Listen to the audio wherever the
   wording matters or the transcript is uncertain.
3. For a finished edit, watch the whole file end to end.

A review that skips the lesson or the full transcript is not a review.

## Procedure

1. List the lesson's teaching points in lesson order: the hook or problem, each
   explanation, every worked example and its numbers, the distinctions, the
   hard requirements (full terms such as "Retrieval-Augmented Generation",
   verbatim lines, the two closing lines), and the takeaway. Include essential
   relationships between points: why the next section follows, what changes or
   stays the same, and what a diagram's arrows, branches, or loops mean.
2. Walk the transcript and mark each point:
   - **RICH**: taught with the lesson's own example, reason, or comparison intact,
     in words a student can follow; the beat a teacher would keep.
   - **TAUGHT**: reaches the viewer with enough substance to preserve its meaning.
   - **THIN**: named or shown but not explained; a paragraph reduced to a clause.
   - **MISSING**: not spoken. Displaying a sentence or table is not teaching it.
   - **WRONG**: contradicts the lesson, reverses a distinction, or misstates a number.
   RICH and TAUGHT both pass; the distinction exists so that two rolls can be
   compared beat by beat (owner rule 2026-09-14: presence is not quality).
3. Note additions. An accurate addition that improves clarity is welcome and may
   be a candidate lesson edit. Weaker or distracting outside material is flagged.
4. Read worked examples aloud in your head against the transcript: the narration
   must actually read or explain the sentence, values, or comparison.
   Apply the [conversational narration standard](EDIT-SPEC.md#conversational-narration).
   Illustrative extras such as sample essay topics can appear silently when
   the spoken explanation stands on its own. Flag unnecessary introductions,
   graphic announcements and rushed reveals in the editing notes. Treat
   optional polish separately from missing or incorrect teaching.
5. Check the lesson arc without relying on the boards. Does the narration carry
   the student from the opening problem to the takeaway, with the essential
   connections spoken? Where there is an overview, does it orient the student
   before the detailed teaching, without an unnecessary restart? Record missing
   or unclear essential connections among the teaching points above. A smoother
   optional transition is a suggestion, not a failed teaching point; no flowchart
   or fixed narrative structure is required for every lesson.
6. Apply the [redundancy check](EDIT-SPEC.md#redundancy-and-reinforcement).
   For each proposed cut, identify what students already learned and check
   the surrounding lines together. Keep useful reinforcement and required
   wording. Record optional trims separately from gaps in the teaching.
7. Give the verdict.

## Verdict

Judge the actual candidate, not the version a proposed edit might eventually make.
Use these criteria:

1. **KEEP**: every essential point is RICH or TAUGHT, all hard requirements are met,
   no factual error remains, and no material narration cut or move is needed.
   Harmless compression or an optional opportunity
   to improve an already adequate explanation does not require a repair.
2. **REPAIR**: a specific, feasible edit using identified audio can resolve every failed
   point or hard requirement, or remove material excess/repetition or reposition
   a misplaced beat. Identify exact source words, files, and timestamps. An isolated
   wrong word/phrase can qualify when a coherent correct donor phrase exists.
   A THIN or MISSING essential explanation can qualify only when an identified
   take supplies the complete correct beat and it can be joined coherently.
   An auditioned new recording or synthetic insert can qualify under Edit Spec §9. Check donor wording and audition the joins in context before
   treating it as a verified repair source. A hoped-for donor or rewritten
   on-screen text is not a repair plan. Follow the approved narration-repair scope and plan;
   reuse approval already given for the same work.
3. **REROLL**: an essential point is THIN, MISSING, or WRONG, or a hard requirement
   is missed, and no complete feasible repair using identified audio is available.
   State exactly which narration needs to be generated again. For an original
   animation, regenerate or record the affected passage when practical. A new
   NotebookLM roll is only relevant to a NotebookLM production.

THIN essential teaching never passes merely because its topic is mentioned.
A correct graphic cannot fix wrong or absent spoken teaching. A repaired candidate
must be reviewed again and earn KEEP before shipping. Optional richer donor beats
may be proposed for a KEEP roll without relabeling adequate teaching as a failure.
Visual defects and runtime alone do not determine these narration verdicts.

## Comparing rolls: beat by beat, then a best-of plan (owner rule 2026-09-14)

Presence is not quality. Two rolls of the same lesson are compared per teaching
point, not by their totals: AI Is Different roll 1 covered more points and won,
while roll 2 explained the Kryptonite board far better, and the build shipped
the weak explanation. That is the failure this section prevents.

For every teaching point, rate each roll (RICH / TAUGHT / THIN / MISSING / WRONG)
and quote the sentence each roll actually speaks, with its timestamps. Where the
rolls differ, name the better one. The result is a **best-of plan**: the base roll
that carries the spine (usually the one with the most complete coverage and the
verbatim close), plus the beats to take from the other roll.

Rules for the plan:

- Preserve the lesson arc across grafts. Audition the preceding and following
  sentences together with the donor beat: the assembled narration must retain
  essential bridges and clear references, without repeating an introduction or
  skipping a step merely because each isolated beat is strong.
- A beat is taken from the alternate roll only when it is a whole beat between
  silences (a sentence or a coherent run of sentences), not a phrase.
- The safe place for a mid-video graft is under a course board: the picture is
  ours during a board walk, the rolls share the Notebook voice, and levels are
  matched, so only the audio seam is at risk. Beats that sit under Notebook's own
  drawings are grafted only when the drawing's scene can carry the longer or
  shorter audio without an orphan beat; otherwise note them as "richer in roll N,
  not grafted" so the owner can decide.
- The board leg stretches or shrinks to the grafted audio; its rings follow the
  alternate roll's spoken onsets.
- Complete and slightly overlong still beats concise and incomplete for the base
  narration. Select the best visual sequence independently. List visual defects
  as editing notes and judge their impact on the finished edit.
- The owner reads the quoted pairs and arbitrates ties. He does not need to watch
  both rolls; the table is the comparison.

## Source QA

If the lesson itself contains a material error or contradiction, say so with
the exact lesson line and the correction. Resolve it before producing new audio.
Update the lesson and its materials together when authorized. Taste, wording preference,
and harmless compression are not Source QA failures.

## Not evaluated here

Visual quality, Notebook highlighting, the engine's close, gibberish props,
animation, style, and runtime do not determine the narration verdict. Their final
verification belongs to the ship checklist in `scripts/video/README.md`.

For actual boards include a proposed highlighting and camera plan for
David's review before editing, following `EDIT-SPEC.md` section 1b. Inspect the
current board images and actual narration; identify each board's whole-card or
section-level highlight sequence and full-view or complete-card zoom treatment.
Also identify engaging Notebook graphics and animations to retain, with source
timestamps and their teaching purpose (Edit Spec section 8). Added examples may
stay when they support and do not contradict the lesson. Judge animations in
motion with narration; disclose when only still frames were inspected. Give a
specific reason for each proposed replacement, prefer targeted repairs where
effective, and distinguish content corrections from standard cleanup and optional
polish. An inserted still is not automatically better than an existing animation.
Flag unusual or uncertain choices with a brief reason. If assets or narration
cannot be inspected, state that limitation and leave the affected plan provisional.
Combine this plan with proposed narration changes and selective pauses for one
approval. Keep these production proposals separate from KEEP / REPAIR / REROLL.

## Output

Use the per-roll block below. Include every essential point and any material
problem; there are no numeric scores. Report what was actually heard.

When two or more rolls are reviewed, add one block after the per-roll blocks:

```text
BEST-OF PLAN: <slug>
BASE: <file> (<why>)
  <teaching point> — roll 1 RICH|TAUGHT|THIN|MISSING|WRONG @<m:ss> "<quote>" | roll 2 … @<m:ss> "<quote>" — TAKE roll N (under <board> | Notebook scene | not grafted: <why>)
  ...
GRAFTS: <count>, all under boards | <exceptions>
```

After the narration review and any best-of plan, include one proposed edit plan
for the selected version. Use the animation sequence from Edit Spec §1a or
the applicable board rows from §1b. Include any narration changes and selective pauses (with the required words/timestamps
and gap measurements). Reuse details already reported rather than duplicating
them. Clearly distinguish proposed treatment from already-approved treatment.
If a reroll is needed first, mark timing-dependent choices provisional; finalize
them against the chosen roll before a build.

Per-roll block:

```text
LESSON: <slug>
CANDIDATE: <file> (<m:ss>)
VERDICT: KEEP | REPAIR | REROLL
TEACHING POINTS:
  <point> — RICH|TAUGHT|THIN|MISSING|WRONG — <timestamp or quote>
  ...
HARD REQUIREMENTS:
  <full term or verbatim line> — MET|MISSED — <timestamp or quote>
ERRORS: <timestamp — what was said — what the lesson says> | none
SOURCE_QA: PASS | FAIL — <lesson line and correction>
ADDITIONS: <accurate additions worth keeping or adding to the lesson> | none
REPAIR PLAN: <each failed point — proposed cut/move, identified take or insert, exact words, source/target timestamps, join feasibility, and listening status> | none
EDITING NOTES: <replaceable visual defects, excess to cut, selective pause proposals under Edit Spec section 6> | none
LISTENING: <what was heard rather than read; anything still unheard>
```
