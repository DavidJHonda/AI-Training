# Start Smarter Video Kits

> **Historical section notes.** Check the [shared workflow](../README.md)
> before reusing a direction or timing below. Use the [current registry](../../../gemini-notebook/upload-sets.json)
> for source files and the current course for lesson order and installed media.
> Earlier status labels and instructions apply to their recorded builds.

Course order recorded on 2026-11-04: Welcome → What Is AI? → Why Learn AI? → AI is Different → What’s an LLM? → Probability & Prediction → Does AI Think? → Does School Matter? → Learn with AI. AI is Different keeps its existing video and lesson assets.

**2026-10-27 pizza-story move:** Current lesson sources and upload bundles now place Real Text. Wrong Meaning after the Chinese Room in Does AI Think?. Hallucination retains the Stanford example and brief real-source qualification. Both bundles contain five files. The two lesson-owned PREP-NOTES.md files and upload registry supersede the older sequences and counts below. Existing videos await revision.

Prep status is controlled by `gemini-notebook/upload-sets.json`. Any lesson listed in
`needs_preparation` requires a fresh kit; older “materials ready” or upload directions
below describe historical work and do not authorize reuse.

> **Method note (2026-09-21):** per-lesson entries below dated before 2026-09-20 describe the previous preparation method (Scene/Takeaway labels, withheld face boards with "reserved" narration, prompts without a verbatim list, beat spine, or VOICE block). Rebuild a lesson's Markdown and prompt to the "Prepare a new lesson" procedure in `scripts/video/PREPARATION.md`, add it to `gemini-notebook/upload-sets.json`, and run the sync before rolling it. Entries that say they are on the 2026-09-20 recipe are current.

Rebuilt 2026-09-12 under the speak-the-answers method (see `scripts/video/README.md`, "Speak the answers", and `EDIT-SPEC.md`). Welcome has no video by design. Every Markdown was rewritten from the live page with each board's text as prose beneath its image; every upload copy in `lessons/` is byte-for-byte the page asset (three What Is AI boards and the Where AI Already Lives board are served from `lessons/` by the page itself). Each prompt is self-contained and under 500 words. Boards with visible faces are never uploaded; the prompt reserves their narration and the real board is inserted in editing. Per-lesson upload checklists: `gemini-notebook/<slug>/README.txt` (registered lessons) or `UPLOADS.txt` (manual kits).

| Lesson | Markdown | Prompt | Notebook sources | Post-production only (faces) | Status |
|---|---|---|---|---|---|
| Why Learn AI? | `lessons/why-learn-ai.md` | `gemini-notebook/why-learn-ai/PROMPT.txt` | why-learn-ai-press-faceless (gemini-notebook/why-learn-ai/assets/), why-learn-ai-everyday, why-learn-ai-thrive, why-learn-ai-close | why-learn-ai-press (canonical replaces the faceless upload in post) | **prep rebuilt 2026-09-28 with the current lesson-arc pass; registered and synced; no new generation** |
| What Is AI? | `lessons/what-is-ai.md` | `gemini-notebook/what-is-ai/PROMPT.txt` | what-is-ai-ask-the-desk-faceless (gemini-notebook/what-is-ai/assets/), what-is-ai-types, what-is-ai-same-goal, what-is-ai-close | what-is-ai-ask-the-desk (canonical replaces the faceless upload in post) | **prep refreshed 2026-09-28 with the current lesson-arc pass; registered and synced; no new generation** |
| What’s an LLM? | `lessons/whats-an-llm.md` | `gemini-notebook/whats-an-llm/PROMPT.txt` | whats-an-llm-llm, whats-an-llm-patterns, whats-an-llm-one-word-at-a-time, whats-an-llm-close | none | Reroll prep refreshed 2026-10-08; required context/variability narration, four current boards, retired boards deleted. |
| Does AI Think? | `lessons/does-ai-think.md` | `gemini-notebook/does-ai-think/PROMPT.txt` | does-ai-think-chinese-room, does-ai-think-side-by-side-faceless (gemini-notebook/does-ai-think/assets/), does-ai-think-close | does-ai-think-side-by-side (canonical replaces the faceless upload) | **reroll prep refreshed 2026-10-23; three rows, exact uncertainty wording, current lesson arc and highlighting handoff; registered and synced; no new generation** |
| Does School Matter? | `lessons/does-school-matter.md` | **retired; fresh prep required** | does-school-matter-2-future, does-school-matter-3-close | does-school-matter-1-same-tool | materials ready, roll pending |
| Learn With Ai | `lessons/learn-with-ai.md` | **retired; fresh prep required** | learn-with-ai-1-study-tools, learn-with-ai-3-four-moves, learn-with-ai-4-close | learn-with-ai-2-how-it-works | materials ready, roll pending |

Notes:
- What’s an LLM?: “Same Word. Different Odds.” and “One Word at a Time” now have canonical page-board JPGs. Historical note: the odds board was deleted on 2026-10-08 after the introductory rewrite; only One Word at a Time remains in the current kit.
- Does School Matter had no close board copy; one was rendered from the page's CLOSE_BOARDS entry (`make_close_board.py --lesson whybother`).
- Does School Matter materials refreshed 2026-09-14 after a lesson edit: the "Here’s the catch" paragraph now precedes the Same Tool board on the page, so the Markdown and the prompt’s narration order follow it; boards and close copy unchanged (verified byte-identical / re-rendered). Rolls go to `Prompts/does-school-matter-reroll.mp4`.
- Stale September captures (why-learn-ai quote card, what-is-ai movie task, whats-an-llm map/training/patterns/odds/myths, does-ai-think rulebook/compare, what-you-can-control moves, does-school-matter two-skills, learn-with-ai feed-in/habits) were deleted; the page assets in `illustrations/` and `lessons/` are the originals.

### why-learn-ai (2026-09-28, current recipe and lesson-arc pass)

Prepared at David's request following `video-audit/why-learn-ai-flow-review-2026-09-28/REVIEW.md`. The current page and finished video remain unchanged. This entry supersedes the September 12 preparation notes above for this lesson only.

**Progression:** a new tool creates a choice → AI already affects daily life and is improving → students can practice deliberately now → desktop publishing demonstrates making things while learning → three reasons explain how to build useful skills and habits → historical perspective returns to the printing-press close.

The Markdown preserves page order and teaching, with short spoken bridges making the press analogy, deliberate practice, desktop-publishing transfer, and historical connection explicit. The formerly omitted strengths/struggles/practice instruction and project-to-project experience sentence now stand alone and are required verbatim. The improvement point, skill/tool distinction, banners, qualified breadth claim, attributed quotation, and both closing lines are also protected. Board introductions orient briefly; detailed teaching follows once. Page prose stays outside board sections so it can receive relevant drawings. The prompt bans the old roll's unsupported claim that previous inventions only handled narrow tasks.

**Upload five files:** Markdown plus four boards, all staged in `gemini-notebook/why-learn-ai/upload/`. The press uses `gemini-notebook/why-learn-ai/assets/why-learn-ai-press-faceless.jpg`, a 1600 × 1150 text-only rendering from the existing board-layout code, with the title and banner retained and the art panel blank. Regenerate with `.video-venv/bin/python scripts/video/render_why_learn_ai_opener_board.py --upload-variant`. The canonical illustrated `course-assets/why-learn-ai/why-learn-ai-press.jpg` is post-only and replaces this stand-in during editing. The other three uploads are the exact current canonical JPGs. Registry entry: `why-learn-ai`; prompt: `gemini-notebook/why-learn-ai/PROMPT.txt`; raw output: `Prompts/why-learn-ai-reroll.mp4` or the next unused numbered name.

**Editing handoff:** inspect the new narration before building. Preserve its best examples and match current course boards; plan appropriate Notebook drawings to break long board holds. The old 56-second everyday board and 40-second thrive board are a reason to inspect available cutaways, not to withhold boards or shorten teaching. Exact cuts, rings, camera treatment, and any selective pauses depend on the new roll. The September 28 review's provisional production table is the starting point, not an approved timed build. Illustrated people are allowed in generated scenes; visible faces remain excluded from uploaded boards.

### what-is-ai (2026-09-28, current recipe and lesson-arc pass)

Prepared at David's request after `video-audit/what-is-ai-live-review-2026-09-28/REVIEW.md`. This supersedes the September 25 prep entry. The verified live v8 (`20260926ship5`, 2:51.87) already repairs the definition, comparison takeaway and close. Current lesson and finished video remain unchanged; no new generation has been made.

**Progression:** a history project needs ideas → a desk cannot help, a friend and AI can → define AI and explain its limits → different jobs introduce recommendation and generation → the same superhero theme demonstrates picking versus creating → focus the course on generation. The two-kinds overview explains the mechanisms and everyday examples; the superhero comparison applies them without restarting the lesson.

The Markdown preserves the page's order and words and makes all board teaching explicit. Board content and surrounding prose remain separate. The prompt is 464 words with four required blocks and ten stand-alone verbatim passages: the prior eight plus the friend comparison and different-jobs bridge. It explicitly requires all ten history ideas, including the Industrial Revolution, all six generative examples, the prompt definition, and all three Maya/Leo dialogue lines. It prohibits stage directions, board-production commentary, invented examples and guaranteed-originality claims. The source still says “make something that didn’t exist” where the current board does; the old blanket “creates, not makes” instruction has been removed because it contradicted that source sentence.

**Upload five files:** Markdown plus four JPGs in `gemini-notebook/what-is-ai/upload/`. The first board uses `gemini-notebook/what-is-ai/assets/what-is-ai-ask-the-desk-faceless.jpg`, rendered at the canonical 1600 × 1150 dimensions without loading photographic artwork. Unlike the previous blank-panel variant, it retains both history-project questions, all ten topic names, the definition banner, and the desk outcome expressed in the lesson. Regenerate with `.video-venv/bin/python scripts/video/render_what_is_ai_opener_review.py --upload-variant`. The illustrated canonical desk board is post-only. The other three JPGs are exact canonical copies. Illustrated people are allowed in generated scenes; visible faces are still excluded from uploaded boards.

Paste `gemini-notebook/what-is-ai/PROMPT.txt` into the customization field, not the source uploads. Save the new raw roll as `Prompts/what-is-ai-reroll.mp4`, or the next unused numbered filename. The checklist and staged folder are generated from the `what-is-ai` registry entry.

**Editing handoff:** review the complete new narration first and compare useful beats with live v8 and the two existing raw rolls. Do not judge the new roll by visual flaws alone. Plan full unmarked board openings, complete active-card framing (including illustrations), whole-card introductions followed by section rings at spoken onsets, fixed 4 px strokes at 720p, and appropriate drawn cutaways for long holds. Avoid donor board restatements, Notebook highlight washes, and garbled props. Preview the tall cards' complete-card framing for readability. Timings, cutaways and any selective pauses remain dependent on the new roll; the September 28 evaluation is a proposed treatment, not an approved timed build.

### does-ai-think (2026-10-23, reroll preparation)

Prepared at David’s request following the current-video evaluation and v11 repair candidate. This supersedes the September 29 prep entry. Current preparation details and the review handoff are in `gemini-notebook/does-ai-think/PREP-NOTES.md`.

**Progression:** human-like replies raise the question of understanding → the Chinese Room separates an outside impression from the person’s understanding → the analogy’s limit explains learned patterns rather than literal rules → three paired comparisons make the differences concrete → useful output does not prove human-like understanding → exact two-line close.

The Markdown retains current wording and order. Its uncertainty sentences now stand alone for verbatim delivery. The four-block prompt requires exactly three rows—Experience and meaning, Word choice, Uncertainty—and protects “can notice,” the analogy’s limit, both takeaways, and the closing lines. The retired five-row structure and beauty discussion must not return. Examples, qualifiers, and both sides of each comparison remain spoken teaching; the activities are excluded.

**Upload four files:** Markdown, canonical Chinese Room, face-free comparison, and canonical close, staged in `gemini-notebook/does-ai-think/upload/`. The comparison stand-in is 1600 × 1311, matching the canonical canvas and text positions with its photo panels omitted. Regenerate with `.video-venv/bin/python scripts/video/render_does_ai_think_unified_comparison.py --upload-variant`. The canonical comparison replaces it in editing. Paste `gemini-notebook/does-ai-think/PROMPT.txt` into video customization and use only the four current sources. Save as `Prompts/does-ai-think-reroll.mp4`, or the next unused numbered name.

**Editing handoff:** review the complete new narration first. Keep the established highlighting interaction: clean whole-board openings, the Chinese Room step walk, complete comparison-row highlights, and takeaway emphasis with fixed 4 px outlines at 720p. Match timings to the new narration and use relevant scenes to break long holds. The installed v10 and uninstalled v11 candidate remain unchanged; this refresh generates or installs no video.

## What’s an LLM? — introductory rewrite, 2026-10-08

Current sources: `lessons/whats-an-llm.md` and `gemini-notebook/whats-an-llm/PROMPT.txt`. Upload three teaching boards (LLM, patterns, one-word-at-a-time) and the close; all are face-free canonical boards. The registry supersedes historical kit rows above. Retain both on-page story activities. Training mechanics and numerical probability comparisons are taught later. Raw generations and dated edit records retain their historical filenames.

Reroll preparation was refreshed after the shortened candidate omitted the simple context comparison and variability explanation. See `gemini-notebook/whats-an-llm/PREP-NOTES.md` for the current teaching requirements. The prompt makes the context principle and same-start/different-answers explanation required spoken lines. The retired training, odds, and learn-once boards were deleted at the owner’s request; only the four current boards belong in this kit.

2026-10-22: In Your Hands is no longer a standalone lesson. Its comparison board and closing now finish Loudest Voices. Three Moves Worth Your Energy, the TRY IT, and Prompetition were removed from the course.
