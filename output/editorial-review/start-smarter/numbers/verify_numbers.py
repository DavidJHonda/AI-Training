"""Check the entire frame clock, URL outro and streams against each installed cut."""
from build import HERE,base,guide,p
from verify import check
import json,sys
def run(ids):
 for i in ids:
  result=check(i,HERE,base(i))
  (p.K/f'proof-{i}.json').write_text(json.dumps(result))
 if all((p.K/f'proof-{i}.json').exists() for i in guide):
  proofs=[json.loads((p.K/f'proof-{i}.json').read_text()) for i in guide]
  for rec in proofs:
   original=base(rec['id'])
   assert p.sha(original)==rec['prior']
   assert p.sha(HERE/original.name)==rec['sha256']
   assert p.sha(HERE/(original.stem+'-master-1080p.mp4'))==rec['master']
   assert p.sha(HERE/original.with_suffix('.en.vtt').name)==rec['captions']
  (HERE/'manifest.json').write_text(json.dumps(proofs,indent=2)+'\n')
if __name__=='__main__':run(list(map(int,sys.argv[1:])) or guide)
