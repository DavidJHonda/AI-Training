"""Full-sentence takes from the same NotebookLM Explainer for the Avoid Traps opener."""
source=dict(path='Prompts/avoid-opener-fresh-2.mp4',
 sha256='eaff1e01d8fa7f5c53eadc68f8a31b0dc51ed3fae02a47013fceec6c3c35674d',
 gain=1.13)
opening=dict(**source,
 anchors=[(.07,20.46),(1.80,22.15),(4.59,25.16)],
 cues=[(.30,1.79,'When AI makes a mistake,'),
       (1.79,4.38,"you don't get a flashing red light or an error code.")])
# Coordinates following the one-frame trim refer to the shortened recording.
bridge=dict(**source,trimSilence=52.38,
 anchors=[(44.73,79.08),(46.40,81.35),(49.99,84.80),(51.93,87.64),
          (52.93,89.12),(55.92,92.30)],
 cues=[(45.00,46.40,'When you’re using AI,'),
       (46.40,49.65,'you are swimming in water that has its own hidden rip currents.'),
       (49.98,51.93,'Your goal is to spot them before you get pulled in.'),
       (52.93,55.60,'This section will help you answer three specific questions.')])
