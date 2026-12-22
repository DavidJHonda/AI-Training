from visual_repair import *
details={1:('1:35.85–2:23.21','The robot arm measures ingredients and repeats a pancake order. The chef’s pan tosses vegetables. The cooking metaphor remains audible. The chef avatar and face on the robot are gone. The approved playlist comparison, timing and fourth-track error stay in place.'),2:('0:39.58–0:54.84, 1:06.87–1:13.36 and 1:58.27–2:03.51','Track the question under the door and back, with hands, a rulebook and a close-up of the paper. The symbol lookup still carries the explanation. Personal snapshots replace the returning avatar during the human experience comparison.'),3:('0:14.47–0:31.54, 0:36.51–0:45.20 and 2:21.19–2:25.99','Follow the two laptops from similar prompts to matching plan outlines. Keep the same left and right positions for the later comparison. An incoming question replaces the character in the expertise example.')}
p=Path('README.md')
s=p.read_text()
for i in [1,2,3]:
 slug,d,src,stem=project(i);old,base=previous(i)
 out=audit_dir(i);prev=slug+'-animated'+('-v2' if i==1 else '')+'-2026-12-21'
 ch=json.loads((out/'checks.json').read_text());checks=ch[stem.name+'-720p.mp4']
 flags=json.loads((out/'flags.json').read_text());assert all(k=='wipe' for k,_,_ in flags)
 rec=f'''# {names[i]} • Animated v{editions[i]}

Narrow visual revision for review. [Previous review](../{prev}/REVIEW.md) · [Changed scenes](changes.jpg) · [Current movie](../../output/start-smarter-animated/{stem}-720p.mp4).

## Artwork

{details[i][0]} in the finished movie. {details[i][1]}

## Verification

The sound and timing decisions from the previous version stand. The AAC data is byte-identical in both sizes to the previous edition. Both subtitle tracks decode to the same text and times. The {checks['cues']} English cues in the external file are unchanged. Both sizes decode to {checks['frames']} frames at 30 fps. Title bar, nine-frame dissolve and 90 silent frames of the full URL card passed the checks. See [hashes and measurements](checks.json).

Inspected sampled frames in the changed passages and [condensed strips](cuts.jpg) around every declared boundary. Auditioned the changed passages in the review reel. No new audio seams in the complete lesson. No continuous replay of the unchanged sections. [Detector report](transition-guard.md) with original thresholds. The flags below match the prior edition and show intentional stripe wipes.

| Frames | Detector | Manual review |
|---|---|---|
'''
 for _,a,b in flags:rec+=f'| {a}–{b} | Possible stale image | Wipe settles on the next scene, no returning frame |\n'
 rec+='\nUpdated the local review playlist only. No course replacement or publication for this edition.\n'
 (out/'REVIEW.md').write_text(rec)
 lines=s.splitlines()
 for idx,r in enumerate(lines):
  if r.startswith(f'| {i} |'):lines[idx]=r.replace(str(base),str(stem)).replace(prev,out.name)
 s='\n'.join(lines)+'\n'
s=s[:s.index('[AI is Different •')]+'''[Watch only the revised scenes](Start-Smarter-Revised-Scenes.mp4)

The review reel starts with the Chinese Room, then shows the change to the personal experience comparison at 0:42, the kitchen at 0:49, the coworkers at 1:36 and the request for help at 2:07. Only the five current review copies are in this playlist. What Is AI? and What’s an LLM? already use action and neutral icons. Those two installed movies are unchanged.

## Rebuilding on this Mac

Use a new versioned copy for revisions. From this folder, use the shared video environment, Apple command line tools, installed fonts and the shared scripts/video assets. Current visual repairs preserve the previous AAC and captions. Their original graphics, timeline and sound sources must remain available. Each lesson.h uses the source recording clock, with clock.h mapping the edited timeline.

```sh
py=../../.video-venv/bin/python
"$py" visual_repair.py build 1 2 3
"$py" highlights.py
"$py" review.py
```

For Why Learn AI? or Learn with AI, use prepare.py, render.py and qa.py in order with the corresponding ID, then run review.py. The initial project.py import has already been done. Do not repeat it against a changed installation. Inspect the revised frames and transition strips after each export. Each audit applies only to the named files.
'''
p.write_text(s)
