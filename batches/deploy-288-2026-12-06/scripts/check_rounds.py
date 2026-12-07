"""Per-round check for a one-switch 288: commit, 3 games, the one @ rule on side B only (Opponent rounds 1-48, Mine 49-96),
the rule's rows (TAG) only from side A, new-turn rows from both sides in every game. Usage: python3 -I check_rounds.py <merge dir> <commit8> <RULE NAME> <ROW TAG>"""
import sys, glob, json
M, C, RULE, TAG = sys.argv[1:5]; ok = 0; bad = []
NT = ('CHARGE NOW JOB', 'HUNT', 'SET UP', 'HIS ANSWER BY POINTS', 'FIGHT BY SCORING STEPS')
for r in range(1, 97):
    A, B = ('Mine', 'Opponent') if r <= 48 else ('Opponent', 'Mine'); why = []
    ds = glob.glob(f'{M}/r{r}/*/')
    if len(ds) != 1: bad.append((r, 'batch dirs %d' % len(ds))); continue
    d = ds[0]
    if open(d + 'commit.txt').readline().strip() != C: why.append('commit')
    at = {l.strip() for l in open(d + 'rules-off.txt') if '@' in l}
    if at != {f'{x}@{B}' for x in ('WAR MACHINE SIGHT','MARKER WAY','FIGHTERS TOGETHER','RISK BY REACH','FAST LANE')}: why.append('rules-off @ %s' % sorted(at))
    gs = glob.glob(d + 'game-*.log.jsonl')
    if len(gs) != 3: why.append('games %d' % len(gs))
    for g in gs:
        tg = set(); nt = set()
        for l in open(g):
            if '"OpponentRule"' not in l: continue
            x = json.loads(l); s = x.get('summary') or ''
            if s.startswith(TAG): tg.add(x['side'])
            if s.startswith(NT): nt.add(x['side'])
        if B in tg: why.append(g.split('/')[-1] + ' rule rows on side B')
        if nt != {'Mine', 'Opponent'}: why.append(g.split('/')[-1] + ' new-turn rows only from %s' % sorted(nt))
    if why: bad.append((r, why))
    else: ok += 1
print('rounds passed', ok, 'of 96')
for b in bad: print('FAILED', b)
