"""Per round: HUNT / SET UP moves made as the game's own step back or turn first, per side. Side B (fix off) should have none."""
import sys,glob,json,re,collections
M=sys.argv[1]; bad=[]; tot=collections.Counter()
for r in range(1,97):
  A,B=('Mine','Opponent') if r<=48 else ('Opponent','Mine'); c=collections.Counter()
  for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    for l in open(g):
      if '"Computer"' not in l: continue
      x=json.loads(l); s=x.get('summary') or ''
      if re.search(r': (HUNT|SET UP): ',s) and re.match(r'^.*? (steps back, keeping its front|turns 90)',s):
        c['A' if x['side']==A else 'B']+=1
  tot.update(c)
  if c['B']: bad.append((r,dict(c)))
print('manoeuvres made by hunt/set-up: side A',tot['A'],'side B',tot['B']); print('rounds with side B manoeuvres:',bad or 'none')
