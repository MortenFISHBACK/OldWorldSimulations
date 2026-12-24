"""VP a game (new opponent - Baseline) for all ended games, games without an overlap, and by error-line terciles. Usage: vp_splits.py <merge dir> <overlaps.tsv>"""
import sys, csv, glob, json, math, statistics as st, collections
M, OV = sys.argv[1:3]
ov = set()
for x in csv.DictReader(open(OV), delimiter='\t'):
    if float(x['depth']) > 0.03: ov.add((int(x['round']), x['game'].split('-')[1]))
G = []
for r in range(1, 97):
    new = 'Mine' if r <= 48 else 'Opponent'; old = 'Opponent' if new == 'Mine' else 'Mine'
    for f in glob.glob(f'{M}/r{r}/*/games.csv'):
        d = f.rsplit('/', 1)[0]
        for row in csv.DictReader(open(f)):
            if row['ended'] != 'yes': continue
            vm, vo = map(int, row['vp_mine_opponent'].split('-')); vp = {'Mine': vm, 'Opponent': vo}
            log = glob.glob(f"{d}/game-{row['pair']}-*.log.jsonl")[0]
            err = 0; turns = 0
            for l in open(log):
                x = json.loads(l)
                if x.get('kind') == 'action':
                    if 'OPPONENT ERROR' in (x.get('summary') or ''): err += 1
                    turns = max(turns, x.get('turn') or 0)
            G.append(dict(r=r, pair=row['pair'], m=vp[new] - vp[old], err=err, ov=(r, row['pair']) in ov, turns=turns, minutes=float(row['minutes'] or 0)))
def rep(name, S):
    v = [g['m'] for g in S]; se = st.stdev(v) / math.sqrt(len(v)) if len(v) > 1 else 0
    print(f'{name:40s} games {len(S):3d}  margin {st.mean(v):+5.0f} ± {se:3.0f}  won {sum(1 for x in v if x > 0):3d}  errors a game {st.mean(g["err"] for g in S):5.1f}  minutes {st.mean(g["minutes"] for g in S):4.1f}')
rep('all ended games', G)
rep('without an overlap', [g for g in G if not g['ov']])
rep('with an overlap', [g for g in G if g['ov']])
s = sorted(G, key=lambda g: g['err']); n = len(s)
for i, name in enumerate(('fewest error lines (third)', 'middle third', 'most error lines (third)')):
    S = s[i * n // 3:(i + 1) * n // 3]; rep(f'{name} {S[0]["err"]}-{S[-1]["err"]}', S)
