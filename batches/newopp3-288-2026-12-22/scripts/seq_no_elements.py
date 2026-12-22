"""Where "Sequence contains no elements" shows: game reports (findings) and log lines, by side (A = new opponent) and phase.
Usage: python3 -I seq_no_elements.py <merge dir>"""
import glob,json,re,collections,sys
M=sys.argv[1]; f=collections.Counter(); lg=collections.Counter(); games=set(); ex=[]
for r in range(1,97):
  A='Mine' if r<=48 else 'Opponent'
  for t in glob.glob(f'{M}/r{r}/*/game-*.txt'):
    for l in open(t):
      if l.startswith('sim bug') and 'Sequence contains no elements' in l:
        m=re.search(r'at Turn (\d+) (Mine|Opponent) (\w+)',l); side=('A' if m and m.group(2)==A else 'B') if m else '?'
        w=re.search(r'OPPONENT ERROR at ([\w.]+)',l)
        f[(side,m.group(3) if m else '-',w.group(1) if w else ('TIMEOUT' if 'TIMEOUT' in l else 'other'))]+=1
        games.add((r,t.split('game-')[1][:8])); ex.append(f"r{r} {t.split('game-')[1][:10]} {l[:230].strip()}")
  for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    for l in open(g):
      if 'Sequence contains no elements' in l:
        x=json.loads(l); lg[('A' if x.get('side')==A else 'B', x.get('phase'), x.get('type'))]+=1
print('games with it', len(games))
print('in game reports (side, phase, where):'); [print(f'  {v:4d} {k}') for k,v in f.most_common()]
print('in log lines (side, phase, type):'); [print(f'  {v:4d} {k}') for k,v in lg.most_common()]
print('examples:'); [print('  '+e) for e in ex[:12]]
