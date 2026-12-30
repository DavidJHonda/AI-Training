"""Two complete NotebookLM passages, mapped to the original course clock."""
def read(label,anchors,*cues,gain=1.):
 return dict(path='Prompts/trust-trap-lines-1.mp4',
  sha256='d7dc12fab4bc1cae8f35b24fc60abc704b447225b83de986f91fa2652090fb22',
  gain=gain,label=label,anchors=anchors,cues=cues)
passages=[
 read('Name AI in the opening question',[(1.35,5.98),(5.58,9.87)],
  (1.49,5.39,'How much should you trust AI when you’re the one making a high-stakes decision?'),gain=.91),
 read('Definition and two reasons',[(16.15,70.85),(21.91,76.16),(24.73,80.23),(26.48,84.0775)],
  (16.46,19.25,'The trust trap is giving a human-sounding answer'),
  (19.25,21.42,'the trust you would give someone who knows you.'),
  (22.27,24.68,'So why do we trust AI so much?'),
  (25.03,26.17,'There are two reasons.'))
]
