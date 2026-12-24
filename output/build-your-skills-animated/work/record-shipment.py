from project import *
commit=sp.check_output(['git','rev-parse','HEAD'],text=True).strip()
assert sp.check_output(['git','rev-parse','HEAD^'],text=True).strip()=='aa45968faeefda9ea9bff59130d2568e749f574b'
for i,s in enumerate(slugs):
 _,d,src,stem=project(i)
 web=Path(str(stem)+'-720p.mp4')
 file=Path('course-assets')/s/(s+'.mp4')
 for f,q in [(web,file),(web.with_suffix('.en.vtt'),file.with_suffix('.en.vtt'))]:
  assert digest(f)==hashlib.sha256(sp.check_output(['git','show',commit+':'+str(q)])).hexdigest()==digest(root/'course-dist'/q)
 p=audit_dir(i)/'REVIEW.md'
 review=p.read_text().replace('For review only. The course still uses the original video.', 'Shipped locally on 2026-12-22. Queued for batch deployment.')
 if '## Local release' not in review:
  p.write_text(review+f"""
## Local release · 2026-12-22

David approved shipping and publishing the Work With AI opener, Build Your Skills opener and seven skills lessons. Commit `{commit}` installs the approved 720p movie and matching English captions, updates the player credit, visual description, duration and cache key, and enables the synchronized transcript. Public deployment and verification are pending.

- Installed [course movie](../../{file}) · SHA-256 `{digest(web)}`
- [English captions](../../{file.with_suffix('.en.vtt')}) · SHA-256 `{digest(web.with_suffix('.en.vtt'))}`
- [Asset manifest](../../course-assets/manifest.json) · [Approved candidate](../../output/build-your-skills-animated/{web})

Narration verdict KEEP. The reviewed files match the course build and local release byte for byte. The previous listening and sampled visual review apply to those exact files. All nine movies played through in an accelerated automated Chrome test. Tested transcript seeking, 382 caption cues, credits, durations and end frames in the built course at 1366 and 390 pixels and from disk at 320 pixels. The 90-frame hold matched the standard URL card. The Work With AI opener now uses the synchronized player. The standard transcript in AI Brain Break was tested separately. No unresolved audio joins.

Passed `python3 scripts/verify-course-assets.py --migration-hashes`, `node scripts/test-video-first-layout.cjs`, `node scripts/build-site.cjs`, `node scripts/test_site_build.cjs`, `node scripts/test_local_captions.cjs`, `node scripts/test_start_smarter_transcripts.cjs` and the local Playwright checks in `output/build-your-skills-animated/work/` using `ship-test.cjs` and `course-play.cjs`.
""")
p=Path('README.md')
s=p.read_text().replace('**Review copies**','**Shipped locally**').replace('The course still serves its existing videos.', f'Installed in the [local course](../../index.html) in `{commit[:8]}` on 2026-12-22. Queued for batch deployment.').replace('The records.py script contains the v1 findings.', 'The records.py script contains the pre-release v1 findings. Preserve local shipping records before rerunning it.')
p.write_text(s)
print('Verified 9 committed movies and captions. Updated local records.')
prior=Path('../avoid-traps-animated/work')
check=(prior/'check-published.py').read_text().replace('aa45968faeefda9ea9bff59130d2568e749f574b',commit).replace('aa45968f',commit[:8]).replace('20261222traps1','20261222skills1').replace('len(set(assets))==8','len(set(assets))==9')
Path('work/check-published.py').write_text(check)
Path('work/log-published.py').write_text((prior/'log-published.py').read_text().replace('==16','==18').replace('all eight movies','all nine movies'))
