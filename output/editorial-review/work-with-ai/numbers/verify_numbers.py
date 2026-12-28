"""Verify delivery copies, both sets of streams and the complete frame clock."""
from build import HERE, K, p, base, times
from work_verify import check
import json,sys

def verify(ids):
 for i in ids:
  result=check(i,HERE,base(i))
  (K/f'proof-{i}.json').write_text(json.dumps(result))
 if all((K/f'proof-{i}.json').is_file() for i in times):
  records=[]
  for i in times:
   record=json.loads((K/f'proof-{i}.json').read_text())
   old=base(i)
   assert record['prior']==p.sha(old)
   assert record['master']==p.sha(HERE/(old.stem+'-master-1080p.mp4'))
   assert record['sha256']==p.sha(HERE/old.name)
   assert record['captions']==p.sha(HERE/old.with_suffix('.en.vtt').name)
   records.append(record)
  (HERE/'manifest.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':verify(list(map(int,sys.argv[1:])) or times)
