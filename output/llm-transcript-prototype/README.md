# What’s an LLM? · Transcript prototype

The prototype uses the actual course page, approved movie and English captions. All work stays in this directory. The production lesson, other players, captions and video are unchanged.

Open [the lesson](lesson.html), [the phone layout](phone.html), or [both](compare.html) in a browser on this Mac. The review links start paused on Model. The usual course experience starts with the transcript closed. The local HTML copies use relative paths to the project, plus the same React and font services as the course.

- Turn on **Show transcript**. The video keeps playing inline. Closing the transcript also keeps the current time.
- Select a line to start there. Manual scrolling switches off auto-scroll. Turn the switch on to follow the current sentence again.
- Use Tab to reach the controls, arrow keys to move through lines, Home or End to jump, and Enter or Space to play. The player’s closed captions remain independent.

## Preview and verify

Run `python3 make.py` here to regenerate the file preview. Run `python3 serve.py` to start the loopback preview using the built course assets. The lesson at `/course/whats-an-llm` uses the normal collapsed state. The review shortcuts are `/lesson.html` and `/phone.html`. The CSS, player and temporary preview setup are separate so the demo start point is never needed in the course.

Run `node review.cjs` with Playwright available and the local preview running. This checks the normal entry in Chrome at five viewport sizes, including mobile emulation, compares all 59 caption cues with the transcript, checks seeking, keyboard navigation, auto-scroll and independent captions, and captures the preview. The browser screenshots are simulations, not physical device tests.
