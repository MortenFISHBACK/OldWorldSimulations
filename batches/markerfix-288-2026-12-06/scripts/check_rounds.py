"""Per-round check for the markers 288: every round's rules-off.txt has the three marker rules @ side B only (Opponent in rounds 1-48,
Mine in 49-96), HOLDERS BY POINTS rows only from side A, new-turn rows (CHARGE NOW JOB, HUNT, SET UP, HIS ANSWER BY POINTS, FIGHT BY SCORING STEPS or HOLDERS BY POINTS) from both sides in every game, 3 games, the build.
Usage: python3 -I check_rounds.py <merge dir with r1..r96> <commit8>"""
import sys, glob, json
M, C = sys.argv[1], sys.argv[2]; ok = 0; bad = []
TAGS = {'MARKER BY POINTS', 'NON-CORE BY POINTS', 'HOLDERS BY POINTS'}
for r in range(1, 97):
    A, B = ('Mine', 'Opponent') if r <= 48 else ('Opponent', 'Mine'); why = []
    ds = glob.glob(f'{M}/r{r}/*/')
    if len(ds) != 1: bad.append((r, 'batch dirs %d' % len(ds))); continue
    d = ds[0]
    if open(d + 'commit.txt').readline().strip() != C: why.append('commit')
    at = {l.strip() for l in open(d + 'rules-off.txt') if '@' in l}
    if at != {f'{t}@{B}' for t in TAGS}: why.append('rules-off @ %s' % sorted(at))
    gs = glob.glob(d + 'game-*.log.jsonl')
    if len(gs) != 3: why.append('games %d' % len(gs))
    for g in gs:
        hb = set(); cn = set()
        for l in open(g):
            if '"OpponentRule"' not in l: continue
            x = json.loads(l); s = x.get('summary') or ''
            if s.startswith('HOLDERS BY POINTS'): hb.add(x['side'])
            # a new-turn row: these rules are read only under the new turn (HOLDERS BY POINTS needs NewTurn.On too)
            if s.startswith(('CHARGE NOW JOB', 'HUNT', 'SET UP', 'HIS ANSWER BY POINTS', 'FIGHT BY SCORING STEPS', 'HOLDERS BY POINTS')): cn.add(x['side'])
        if B in hb: why.append(g.split('/')[-1] + ' HOLDERS rows on side B')
        if cn != {'Mine', 'Opponent'}: why.append(g.split('/')[-1] + ' new-turn rows only from %s' % sorted(cn))
        if A not in hb: why.append(g.split('/')[-1] + ' (note) no HOLDERS rows on side A')
    hard = [w for w in why if '(note)' not in w]
    if hard: bad.append((r, why))
    else:
        ok += 1
        if why: print('round', r, 'passed;', why)
print('rounds passed', ok, 'of 96')
for b in bad: print('FAILED', b)
