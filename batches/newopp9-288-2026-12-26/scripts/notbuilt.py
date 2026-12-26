"""Decisions still left to the Baseline on the new opponent's side: 'NEW OPPONENT NOT BUILT:' and 'not by the calculation' lines, by kind. Usage: notbuilt.py <merge dir>"""
import sys, glob, json, re, collections
M = sys.argv[1]; c = collections.Counter(); n = 0; ex = {}
def norm(s): return re.sub(r'#?\d+(\.\d+)?', 'N', s)
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'
    for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        n += 1
        for l in open(g):
            x = json.loads(l)
            if x.get('kind') != 'action' or x['side'] != A: continue
            s = x.get('summary') or ''
            for mark in ('NEW OPPONENT NOT BUILT: ', 'not by the calculation: '):
                if mark in s:
                    why = norm(s.split(mark)[-1])[:70]
                    k = (x['type'], x['phase'], mark.strip(': '), why); c[k] += 1; ex.setdefault(k, s[:220])
print('games', n)
tot = collections.Counter()
for (t, p, m, w), v in c.items(): tot[(t, p)] += v
print('by type and phase:'); [print(f'  {v:6d} {k}  ({v/n:.2f} a game)') for k, v in tot.most_common()]
print('by reason:'); [print(f'  {v:6d} {k}') for k, v in c.most_common(40)]
print('examples:'); [print('  ', v) for v in list(ex.values())[:15]]
