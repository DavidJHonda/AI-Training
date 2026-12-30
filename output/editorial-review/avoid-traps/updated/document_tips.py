"""Lines from the course narration and the second NotebookLM read, aligned to the original animation."""
def take(label,anchors,*cues):
 return dict(path='Prompts/document-trap-tips-2.mp4',
  sha256='1af53272391ceed940b75684afb7fdc77b77c7a7b74e3df3b27b62d4902d2c96',
  gain=1.16,label=label,anchors=anchors,cues=cues)

passages=[
 take('Introduce four tips',[(.04,108.94),(3.26,117.4)],
  (.24,2.95,'Here are four tips for working with long documents.')),
 take('Tip 1 · Name the section',[(27.05,117.4),(32.4,123.85)],
  (27.32,29.38,'Tip 1. Name the section.'),
  (29.62,32.13,'Use the document’s own headings and keywords.')),
 take('Tip 2 · Ask one thing',[(48.78,123.85),(54.14,129.23)],
  (49.14,51.16,'Tip 2. Ask one thing.'),
  (51.54,53.82,'Give the search one clear question to answer.')),
 take('Tip 3 · Share what matters',[(71.01,129.23),(77.49,135.78)],
  (71.32,73.52,'Tip 3. Share what matters.'),
  (73.78,77.18,'Paste the exact passage or upload only the relevant section.')),
 # Hold the checked quote through the old recap, then wipe to the examples.
 take('Tip 4 · Ask for the quote',[(91.83,135.78),(94.95,138.17),(97.11,141.63),(98.38,143.72),(98.45,144.02),(98.72,149.8)],
  (92.21,94.43,'Tip 4. Ask for the quote.'),
  (94.91,96.99,'Ask AI to quote the exact passage,'),
  (97.04,98.47,'then compare it with the original.')),
 # Use the original "The document trap" and pick up at "goes" in the new read.
 # The last 0.36s of tip 4 and the 0.64s before "The" make a one-second break.
 dict(take('The document trap goes beyond basketball',[(120.381,149.8),(120.70,150.08),(120.97,150.35),(123.45,153.38),(124.17,157.35),(125.41,159),(126.78,160.36),(129.64,165.83)],
  (120.99,123.17,'The document trap goes beyond basketball.'),
  (123.57,126.75,'A lease, an employment contract, or a financial aid letter'),
  (126.83,129.34,'can contain a condition that changes the answer.')),
  leadIn=dict(lesson=30,sha256='9f20607cc29a4e95ccf03b506b6ddd730dffc5045089370acc9e38910180b168',
              start=149.55,quiet=.57,end=151.05,gain=.86,resume=121.921)),
 take('Uploaded doesn’t mean fully read',[(139.32,165.83),(142,168.85)],
  (139.65,141.76,'Uploaded doesn’t mean fully read.')),
 take('Check the original',[(149.24,168.85),(151.86,171.68)],
  (149.35,151.71,'Check the original before you rely on the answer.')),
]
