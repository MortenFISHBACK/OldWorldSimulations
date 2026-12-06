"""END OBJECTIVES ADD, HOLD ADDS ONLY, WALK IS THE JOB rows per side (A = marker work on); CHANGED where said; NOT AS PRICED per side."""
import sys,glob,json,collections
M=sys.argv[1]; c=collections.Counter()
for r in range(1,97):
  A='Mine' if r<=48 else 'Opponent'
  for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    for l in open(g):
      if 'END OBJECTIVES ADD' not in l and 'HOLD ADDS ONLY' not in l and 'WALK IS THE JOB' not in l and 'NOT AS PRICED' not in l: continue
      x=json.loads(l); s=x.get('summary') or ''; arm='A' if x.get('side')==A else 'B'
      for t in ('END OBJECTIVES ADD','HOLD ADDS ONLY','WALK IS THE JOB','NOT AS PRICED'):
        if s.startswith(t): c[(arm,t)]+=1; c[(arm,t,'CHANGED')]+=('| CHANGED' in s)
for t in ('END OBJECTIVES ADD','HOLD ADDS ONLY','WALK IS THE JOB','NOT AS PRICED'): print(f'{t:20} A {c[("A",t)]:5} (CHANGED {c[("A",t,"CHANGED")]})  B {c[("B",t)]:5}')
