# NotebookLM generation materials

For new productions and substantial revisions, start with
[Google AI Studio narration](EDIT-SPEC.md#google-ai-studio-narration).
Use this guide for a requested NotebookLM generation or reroll. The [shared video
workflow](README.md) covers original animation, repairs and installation.
The instructions here apply to the raw source. The editor adds approved
branding and the silent outro in post-production. The final spoken words are
the lesson’s closing lines. Keep the website address out of the narration.
Use the same approved wording for the narration and the
[closing graphic](EDIT-SPEC.md#7-the-standard-close).

[Edit Spec](EDIT-SPEC.md) governs production and
[Narration Review](NARRATION-REVIEW.md) governs teaching verdicts.
Do not change the live lesson or finished video merely to prepare a source bundle.

## The narration is the video

**Section opener exception (David, 2026-11-11):** Work With AI, Understand AI,
Avoid Traps, Navigate the Future, and Build Your Skills still upload their boards
as wording references, but showing those boards in the video is optional.
Require all current guiding questions to be spoken exactly once, without answering
them in the opener. Preserve the analogy and exact closing lines. Immediately
before the questions, introduce the current count for that section.

- In Avoid Traps, say “This section will help you answer two specific questions.”
- In the other four openers, say “This section will help you answer three specific questions.”

Do not require board shots or full roadmap explanations to satisfy the
standard-lesson rules below.

Prepare a recording that teaches the current lesson clearly and completely.
Judge its narration under [Narration Review](NARRATION-REVIEW.md). Check whether
a targeted correction can fix a missing line before requesting another roll.
Choose the strongest visuals separately. The editor can replace a weak scene
without losing good narration.

Long board holds are an editing matter, not an upload matter: keep uploading the boards
(the 2026-09-23 Where's the Line? test showed rolls without them lose the required lines and
hold Notebook's own diagrams just as long), and break the holds in the edit plan under
[Edit Spec 8b](EDIT-SPEC.md).

## Prepare the lesson arc

Before finalizing the Markdown and prompt, check how the ideas connect. The Training
and Evaluation Matters rerolls showed the value of writing the transitions as
carefully as the individual teaching points. Apply this pass to each new preparation
or reroll; a flowchart is not required for every lesson.

1. **State the progression in one sentence.** Describe how the lesson takes the
   student from its opening question or problem to its takeaway. Use this to check
   the beat spine; it is a planning note, not an extra spoken introduction.
2. **Write the essential bridges.** Make clear why the next section follows, what
   carries forward, or what changes. Put those sentences in the Markdown, and put
   the most important ones in REQUIRED VERBATIM AUDIO when their wording carries
   the teaching. A heading alone does not supply the connection.
3. **Speak the relationships in diagrams.** Explain what arrows, branches, loops,
   and comparisons mean, rather than only naming their boxes. For a process, walk
   its paths and conditions; for phases, explain what stays the same and what changes.
4. **Give overview and detail different jobs.** Where the lesson has an overview,
   use it to establish the whole structure before teaching the parts. Orient there;
   develop the explanations and examples in the later sections without restarting
   the lesson or repeating the full explanation.
5. **Read the narration without the boards.** The student should still understand
   the progression and essential relationships. Fix gaps in the source before rolling.
6. **Check what each return adds.** Follow the
   [redundancy guidance](EDIT-SPEC.md#redundancy-and-reinforcement).
   Give repeated examples a fresh purpose and let the two required closing
   lines deliver the lesson's single ending.

These connections must express teaching already present in the current lesson's
prose or visuals. They do not authorize new claims or an unapproved lesson restructure.
Keep production directions in the prompt and spoken teaching in the Markdown.

## Prepare a new lesson

Each lesson needs four things before its first roll: one Markdown file in `lessons/`,
the upload JPGs, an editable `gemini-notebook/<slug>/PROMPT.txt`, and an entry in
`gemini-notebook/upload-sets.json`. Keep lesson-specific prep notes beside the prompt.
See the Flattery Trap [recording notes](../../gemini-notebook/flattery-trap/PREP-NOTES.md), [script](../../lessons/flattery-trap-video.md), [prompt](../../gemini-notebook/flattery-trap/PROMPT.txt)
and registry entry for a full narration reroll. Where's the Line? is an example with no face boards.

1. **Read the current page in `index.html`.** List every board the lesson references in
   `course-assets/<lesson>/`, note which show visible faces or photo-realistic people, and
   copy the two closing lines from `CLOSE_BOARDS`. Verify actual filenames; old kits and
   slugs may predate asset renames. Check `LESSON_VIDEOS` for the lesson's current entry.

2. **Write the Markdown** at the registered source path (usually `lessons/<slug>.md`). **The Markdown matches the lesson.** It is
   the live page's teaching, in the page's order, in the page's words, plus the words on
   its boards spoken as sentences. Nothing is added that the page and its boards do not
   teach; a guardrail belongs in the prompt, not in the narration. If the page is wrong,
   report the discrepancy and resolve it with the owner before generating. This file is the narration base, and a solid narration base is
   what makes the video buildable. Structure:
   - Section header, lesson title, then the page's prose paragraphs.
   - Each board is a section: `### Board N: <title>`, then `**Image file:** \`<file>.jpg\``,
     the image link, then `**Teaching content:**` followed by everything on the board written
     out as sentences. **Notebook sometimes does not read the points on a board**, so every
     point on it (title, labels, bullets, captions, numbers, banner) must also be in the
     Markdown as a sentence; a point that exists only in the image may never be spoken.
     Alt text, tables, and banners alone do not ensure Notebook speaks their content.
     Banner lines become plain sentences. Check the board image itself, not its alt text.
   - **A board's Teaching content holds its printed words and the relationships shown
     by its diagram**, expressed as spoken sentences. The page
     prose before and after it stays prose, under a `##` heading. Notebook holds a board
     on screen for as long as the text under it runs, so prose folded into a board section
     becomes a long board hold with no drawings for those beats (Understand AI opener,
     2026-09-22: a 24 s card and a 21 s illustration hold, both our own instruction).
   - Follow the [conversational narration standard](EDIT-SPEC.md#conversational-narration).
     Introduce the idea directly. Mention the board only when it helps
     students locate evidence. Include the full source material in Markdown
     even when illustrative list items can be read silently. In the five openers,
     use only the shared introduction above before the questions.
     Retire the older roadmap introduction and row-by-row walkthrough.
   - A banner line goes in the Markdown like every other board point, but into the
     prompt's verbatim list only when it reads as speech. A fragment such as "Repeat with
     more examples. The patterns build." reads fine on the board and badly aloud; David
     cut that read from Training on 2026-09-22. Closing lines, definitions and full
     sentences earn the verbatim list.
   - No Scene, Takeaway, or post-production labels. No TRY IT, lab, source-record line,
     credits, or URLs. Notebook narrates what it is given.
   - End with `## Closing Message` and the two closing lines, each on its own line.
   - **Speak the answers:** state each worked-example answer, comparison result, and
     essential qualifier in a sentence. For ordinary lessons, answer each question immediately.
     Leave the five openers’ guiding questions unanswered.
   - **Required lines stand alone.** Any sentence the prompt will demand verbatim must be
     either quoted dialogue or a sentence alone on its own line. Lines buried mid-paragraph
     did not land in eight Document Trap rolls; the same lines landed once split out.

3. **Handle face boards.** Allowing illustrated people in generated scenes does **not** permit visible faces in uploaded boards. These are separate rules. Notebook may reject or redraw boards with visible faces, and a
   board that is withheld leaves its teaching on an invented scene. Render a faceless
   upload variant instead: same pixel dimensions as the canonical board, photo panels
   removed, title and text kept. Save it as `gemini-notebook/<slug>/assets/<slug>-<board>-faceless.jpg`, name it in
   the Markdown's Image file line, and record it in the registry as the `covers` of the
   canonical board. The canonical board replaces it in the edit. There is no shared render
   script yet; previous variants were produced per lesson (see the Fake Trap, Document Trap,
   and Context Window work). Never overwrite a canonical asset.

4. **Write the prompt** (`gemini-notebook/<slug>/PROMPT.txt`), under 500 words, self-contained,
   naming its Markdown in the first sentence. Four blocks, in this order:
   - **REQUIRED VERBATIM AUDIO.** The lines Notebook must speak exactly, in quotes: the
     definition, banners, the closing lines, and any sentence whose wording carries the
     teaching, including essential bridges identified in the lesson-arc pass. Keep the
     list short; every line here must satisfy the stand-alone rule above.
   - **TEACH THE COMPLETE LESSON.** A beat spine: every teaching point, in order, in one
     paragraph. Name each move, card, and example the narration must cover, and state the
     guardrails as negatives ("do not imply…", "do not narrate the on-page activity").
     Include the essential connections and distinguish an overview's job from the
     later detailed teaching; coverage alone is not the spine.
   - **VOICE.** Read the Markdown in its own voice; use its sentences, adding only
     connective phrases. List the words the lesson does not use and Notebook tends to reach
     for (stakeholders, leverage, framework, utilize, and the lesson-specific ones). In ordinary raw rolls,
     supply each answer immediately. The editor can time a prediction pause
     in an approved animation. Follow the opener exception above.
   - **BOARDS AND VISUALS.** For ordinary lessons, request complete, uncropped
     boards with their content. An opener can use its boards only as references.
     Course highlighting is added in the edit. Board numbers, filenames, and "Teaching
     content" are production labels, not narration. Drawn scenes between boards; no stock
     photographs, logos, invented facts or statistics, chapter cards, or spoken URLs.
     Include this line verbatim (owner rule 2026-09-26): "No photos or photorealistic imagery. Illustrated, cartoon, and stylized people are allowed." Open with no title card or preview. End on the two closing lines with a
     statement cadence and nothing after them.
     This restriction governs Notebook-generated scenes. Graphics we create for
     the edit follow the separate style rule in [Edit Spec, section 8d](EDIT-SPEC.md#8d-custom-supporting-illustrations-owner-rule-2026-09-29),
     including realistic people and no requirement for course jerseys.

5. **Add the registry entry** in `gemini-notebook/upload-sets.json`: `slug`, `title`, `section`,
   `markdown`, `prompt`, `uploads` in board order ending with the close board, `post_only`
   (each with `asset`, `why`, and `covers` when a faceless variant stands in), `save_as`,
   `kit`, and `notes`. Then run
   `.video-venv/bin/python scripts/video/sync_gemini_notebook.py --lesson <slug>` and
   confirm `--check` reports OK.

6. **Show David the beat spine and any face-board handling before generating.** Preserve
   approval already given for the same plan. Requested runtime is only a guide: prefer
   enough narration to edit over an attractive but incomplete short version.

## The gemini-notebook folder (prep source and upload workspace)

`gemini-notebook/upload-sets.json` is the registry: one entry per registered lesson
naming its canonical Markdown, ordered upload JPGs, post-only boards, prompt, and
raw-video save name. The lesson folder owns its editable `PROMPT.txt`, upload
variants in `assets/`, and any lesson-specific prep notes or alternate kits.
These source files and the registry belong in Git.

`scripts/video/sync_gemini_notebook.py` assembles `gemini-notebook/<slug>/upload/`
from the registry and writes `README.txt` with the upload list, post-only boards,
save name, and prep status. Only `upload/`, this generated per-lesson README, and
the root `MANIFEST.json` are gitignored. Sync never rewrites `PROMPT.txt`, assets,
notes, or alternate kits, and never deletes the entire lesson folder.

Edit source files and registry fields, then run the sync before generating.
`--check` verifies source and upload hashes, the prompt, the exact upload folder
contents, and registry metadata including notes, title, save name, and post-only
boards. No duplicate upload checklists are written into `Prompts/`.

## Current prompts only

Keep a standard lesson prompt only when it was prepared with the current process.
Do not preserve an obsolete prompt as a starting point or keep a failed experiment
in the active upload registry. Move its entry to `needs_preparation` until a
fresh kit is built from the current page,
canonical boards and this guide. Retire files only within approved cleanup scope.
Ignore old manual upload lists.

The registry's `lessons` list contains the standard kits available to sync.
`needs_preparation` lists lessons with no usable prompt; `retired_kits` records
superseded experiments and partial-roll strategies without storing their prompts.
A sync check verifies consistency, not teaching accuracy or approval to generate.
Sync checks the four ordered headings, the under-500-word limit and the
required visual instruction for standard kits. Review teaching accuracy and wording by hand.

Section kits in `scripts/video/kits/` retain useful scene and review history. Their
older “materials ready” labels and upload directions do not override the registry
or this procedure. Do not recreate a retired prompt from historical notes.

AI Brain Break is a separate activity video with a purpose-specific brief, not an
old standard-lesson template. Its prompt remains with its activity source. The
standard four-block checker does not apply to that manual activity kit. Tail of
Hanoi was combined with its core lesson video; its standalone prep has been removed.

## Generate and hand off

Inspect the returned roll for an engine corner mark under Edit Spec §8.
Older notes about a particular account setting are historical observations.

Upload every file in `gemini-notebook/<slug>/upload/` as sources and nothing else: no
checklist, prompt, README, manifest, lesson PDF, or another lesson's frames.
Paste the prompt into the video customization field, not into an uploaded source.
Save the raw roll using the registry’s `save_as` or the next unused suffix and
review the narration before anything else. A roll is judged on whether it teaches the
lesson; weak Notebook highlights, stock photos, a poor close, or the corner mark are
editing work, never grounds by themselves to reroll. A roll with strong narration and
bad pictures is a keeper. A roll with beautiful pictures and a missing teaching point
is not.

On-screen wording may be paraphrased or cropped by Notebook. Required teaching must be
spoken; course boards and the standard closing visual are replaced in post-production.

Pauses are decided during editing under Edit Spec section 6. Propose timestamps,
reasons, existing gaps, target total gaps, and added time. Do not automatically
add one second at every new idea or board.

When several rolls are each strong in different places, assembling the best take of
each beat beats another reroll; Document Trap and Engagement Trap shipped that way. See
[Narration Review](NARRATION-REVIEW.md) for the comparison procedure.

Use the shared workflow for status, shipping, and retention. A prompt's presence
does not establish whether its video is pending or shipped. Do not delete raw
rolls, active candidates, or source bundles automatically. Do not recreate archives.

## Source filename and activity exceptions

Use the registry’s exact path. Work Changes uses the narration adaptation
`lessons/work-changes-video.md` alongside its full reading `lessons/work-changes.md`.
See its [prep notes](../../gemini-notebook/work-changes/PREP.md).
Flattery Trap uses the [video script](../../lessons/flattery-trap-video.md) for a continuous read of the reviewed animation. Keep its [longer reading](../../lessons/flattery-trap.md) out of the recording notebook. See the [Flattery Trap prep notes](../../gemini-notebook/flattery-trap/PREP-NOTES.md).

Fake Trap has been retired. Keep its earlier production sources for reference only.

Opener Markdown filenames are case-sensitive:
`Opener-Work.md`, `Opener-Understand.md`, `Opener-Avoid.md`,
`Opener-Navigate.md`, and `Opener-Build.md` in `lessons/`.
The Build Your Skills opener prompt is `gemini-notebook/build-your-skills-opener/PROMPT.txt`.
`Master Prompt.md` is retired; each prompt stands alone.

`gemini-notebook/ai-brain-break/ai-brain-break-source.md` is deliberately false for the Layers debunking activity.
It is exempt from the ordinary lesson source bundle and lesson closing board.
Use the shared branded outro on new activity videos. Do not
apply this exception to standard lesson videos.

The obsolete batch prompt generator has been removed. Write fresh prompts from the
current lesson and this preparation procedure.
