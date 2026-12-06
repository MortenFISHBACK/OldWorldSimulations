"""For each MOVE KINDS row (side A): was the same unit's move followed by NOT AS PRICED in the same turn? By kind."""
import json,glob,sys,re,collections
M=sys.argv[1]; tot=collections.Counter(); nm=collections.Counter()
def kind(s):
  for k,p in (('pivot after a move','pivot'),('turn about','turn'),('reform','reform'),('step sideways','sideways'),('redress','redress'),('90-degree wheel without a march','wheel')):
    if p in s.lower(): return k
  return 'other'
for f in glob.glob(f'{M}/r*/*/game-*.log.jsonl'):
  rows=[json.loads(l) for l in open(f)]
  for i,d in enumerate(rows):
    s=d.get('summary') or ''
    if not s.startswith('MOVE KINDS'): continue
    a=d.get('actor'); k=kind(s.split('did not have before',1)[-1]); tot[k]+=1
    for d2 in rows[i+1:i+60]:
      if d2.get('turn')!=d.get('turn') or d2.get('phase')!=d.get('phase'): break
      s2=d2.get('summary') or ''
      if a and s2.startswith(f'NOT AS PRICED: {a} ended'): nm[k]+=1; break
for k in sorted(tot,key=lambda k:-tot[k]): print(f'{k:34} rows {tot[k]:4}  NOT AS PRICED {nm[k]:4}')
print('all',sum(tot.values()),sum(nm.values()))
