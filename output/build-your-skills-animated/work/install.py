from project import *
import shutil
info=[
"Two identical phones photograph the same sandwich. The rushed shot is blurry. Adjusting the light, framing the shot and holding steady produce a sharper image. A study prompt and checklist show how to apply the same care to AI.",
"A bicycle gives way to an ice skate. Balance carries over from one activity to the next. An essay, a work problem and daily plans illustrate where thinking skills travel.",
"Several chocolate headlines point back to one invented institute. A diagram shows 15 people and 18 measurements per person. One result stands out, even though it could have occurred by chance.",
"A sentence moves from one essay to another. In a photo of math homework, circles reveal a name, school, class, locker code, prescription, shipping label and private message.",
"Two examples show how betting data can guide promotions or help identify people at risk. A side-by-side comparison summarizes what The New York Times reported. The next screen gives DraftKings’ response.",
"Maya’s suggestion stops mid-sentence and the sound wave goes flat. A teammate invites her to finish. The group checks the third example against the assignment and spots the mismatch.",
"A path turns to go around a wall. Four professions show how people find a new angle. A school play promotion goes from posters to audio trailers, borrowing an idea from movies.",
"A defender moves into the path of a basketball play. The replay reveals an opening on the left. Later a new upload button appears in a familiar AI chat.",
"A basketball team moves from practice to a decision about joining a league. A job separates into tasks. For a teacher, an electrician and a graphic designer, the examples distinguish what AI can help with from what people are responsible for."
]
p=root/'index.html'
h=p.read_text().replace("  // Build Your Skills lessons are ready to read. Approved videos use `src` below;\n  // `comingSoon` cards reserve the same position for the remaining productions.\n","")
m=root/'course-assets/manifest.json'
manifest=json.loads(m.read_text())
pairs=[]
files=['index.html','course-assets/manifest.json','local-captions.js']
for i,slug in enumerate(slugs):
 _,d,src,stem=project(i)
 web=Path(str(stem)+'-720p.mp4')
 row=json.loads((audit_dir(i)/'checks.json').read_text())[web.name]
 orig=json.loads((d/'source.json').read_text())
 out=root/orig['file']
 assert digest(web)==row['sha256'] and digest(out)==orig['sha256']
 assert digest(web.with_suffix('.en.vtt'))==row['vtt'] and digest(out.with_suffix('.en.vtt'))==orig['vtt']
 duration='%d:%02d'%divmod(int(row['duration']+.5),60)
 [asset]=[r for r in manifest['video_assets'] if r['new']==orig['file']]
 assert asset['sha256']==orig['sha256']
 if 'duration_seconds' in asset: asset['duration_seconds']=row['duration']
 if 'version' in asset: asset['version']='v1'
 asset.update(sha256=row['sha256'],bytes=web.stat().st_size,approved_candidate_version=1,approved='2026-12-22',source_candidate=str(web.resolve().relative_to(root)))
 [line]=[l for l in h.splitlines() if 'src: "'+orig['file']+'?v=' in l]
 key=line.split(':')[0]
 assert key.strip().isalpha()
 cta=re.search(r', cta: "[^"]+"',line)
 entry=key+': { src: "'+orig['file']+'?v=20261222skills1", duration: "'+duration+'", title: "'+names[i]+'", caption: "We animated this lesson with OpenAI Codex and used narration from NotebookLM.", visuals: "'+info[i]+'"'+(cta[0] if cta else '')+' }'+(',' if line.endswith(',') else '')
 h=h.replace(line,entry)
 for f,g in [(web,out),(web.with_suffix('.en.vtt'),out.with_suffix('.en.vtt'))]:
  files.append(str(g.relative_to(root)))
  if digest(f)!=digest(g):pairs.append((f,g))
assert h.count('  label: "Build Your Skills",\n  sections:')==1
h=h.replace('  label: "Build Your Skills",\n  sections:', '  label: "Build Your Skills",\n  readAlong: true,\n  sections:')
orig_m=json.dumps(json.loads(m.read_text()),indent=2,ensure_ascii=False)
assert orig_m==m.read_text().rstrip()
for f,g in pairs:
 shutil.copyfile(f,g)
 assert digest(f)==digest(g)
p.write_text(h)
m.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+('\n' if m.read_text().endswith('\n') else ''))
Path('work/course-files').write_text('\n'.join(files)+'\n')
print(len(pairs),'changed assets')
