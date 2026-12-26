"""Per-round check for the new-opponent 288: commit, 3 games, no @ rule, new-opponent lines ("worked out on the game's rules",
"not by the calculation") only from side A (Mine rounds 1-48, Opponent 49-96), Baseline new-turn rows from side B (the new opponent writes none).
Usage: python3 -I check_newopp.py <merge dir> <commit8>"""
import sys, glob, json
M, C = sys.argv[1:3]; ok = 0; bad = []
NT = ('CHARGE NOW JOB', 'HUNT', 'SET UP', 'HIS ANSWER BY POINTS', 'FIGHT BY SCORING STEPS')
NEW = ("worked out on the game's rules", 'not by the calculation')
for r in range(1, 97):
    A, B = ('Mine', 'Opponent') if r <= 48 else ('Opponent', 'Mine'); why = []
    ds = glob.glob(f'{M}/r{r}/*/')
    if len(ds) != 1: bad.append((r, 'batch dirs %d' % len(ds))); continue
    d = ds[0]
    if not open(d + 'commit.txt').readline().strip().startswith(C): why.append('commit')
    if any('@' in l for l in open(d + 'rules-off.txt')): why.append('an @ rule')
    gs = glob.glob(d + 'game-*.log.jsonl')
    if len(gs) != 3: why.append('games %d' % len(gs))
    for g in gs:
        nw = set(); nt = set()
        for l in open(g):
            x = json.loads(l)
            if x.get('kind') != 'action': continue
            s = x.get('summary') or ''
            if any(k in s for k in NEW): nw.add(x['side'])
            if x['type'] == 'OpponentRule' and s.startswith(NT): nt.add(x['side'])
        if nw != {A}: why.append(g.split('/')[-1] + ' new-opponent lines from %s' % sorted(nw))
        if B not in nt: why.append(g.split('/')[-1] + ' no Baseline new-turn rows from side B')
    if why: bad.append((r, why))
    else: ok += 1
print('rounds passed', ok, 'of 96')
for b in bad: print('FAILED', b)
