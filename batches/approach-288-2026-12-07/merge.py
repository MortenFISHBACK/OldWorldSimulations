import csv, glob, json, re, statistics as st, math, collections
games = {}  # (pair, newside) -> dict
ch = collections.Counter()
for r in range(1, 97):
    new = 'Mine' if r <= 48 else 'Opponent'; old = 'Opponent' if new == 'Mine' else 'Mine'
    for f in glob.glob(f'r{r}/*/games.csv'):
        for row in csv.DictReader(open(f)):
            if row['ended'] != 'yes': print('not ended, left out', r, row['pair']); continue
            vm, vo = map(int, row['vp_mine_opponent'].split('-'))
            vp = {'Mine': vm, 'Opponent': vo}
            g = dict(pair=row['pair'], margin=vp[new] - vp[old], winner=row['winner'], new=new,
                     med={s: row[f'plan_s_median_{s.lower()}'] for s in ('Mine','Opponent')},
                     mx={s: row[f'plan_s_max_{s.lower()}'] for s in ('Mine','Opponent')},
                     tot={s: row[f'plan_s_total_{s.lower()}'] for s in ('Mine','Opponent')}, minutes=row['minutes'])
            games[(row['pair'], new)] = g
    for f in glob.glob(f'r{r}/*/game-*.log.jsonl'):
        for l in open(f):
            d = json.loads(l)
            if d.get('kind') != 'action' or d['type'] != 'Charge': continue
            who = 'new' if d['side'] == new else 'old'; s = d['summary']
            m = re.search(r"declares a charge against .* - in its (front|flank|rear)", s)
            if m: ch[(who, 'declared')] += 1; ch[(who, m.group(1))] += 1
            if 'made contact' in s: ch[(who, 'contact')] += 1
            if 'fell short' in s: ch[(who, 'fell short')] += 1
print('games', len(games))
pairs = sorted({p for p, _ in games})
both = [p for p in pairs if (p, 'Mine') in games and (p, 'Opponent') in games]
avg = [(games[(p,'Mine')]['margin'] + games[(p,'Opponent')]['margin']) / 2 for p in both]
m = st.mean(avg); se = st.stdev(avg) / math.sqrt(len(avg))
print(f'pairs {len(both)} margin new-old {m:+.0f} ± {se:.0f} (1 SE)')
w = sum(1 for g in games.values() if g['margin'] > 0); l = sum(1 for g in games.values() if g['margin'] < 0); dr = len(games) - w - l
print('new side games won/same/lost by margin sign', w, dr, l)
better = sum(1 for a in avg if a > 0); worse = sum(1 for a in avg if a < 0)
print('pairs better/worse/same', better, worse, len(avg) - better - worse)
def f(x):
    try: return float(x)
    except: return None
for k, name in (('med', 'plan median'), ('mx', 'slowest plan'), ('tot', 'plan seconds a game')):
    nv = [f(g[k][g['new']]) for g in games.values()]; ov = [f(g[k]['Opponent' if g['new']=='Mine' else 'Mine']) for g in games.values()]
    nv = [x for x in nv if x is not None]; ov = [x for x in ov if x is not None]
    print(f'{name}: new median {st.median(nv):.1f} v old {st.median(ov):.1f}  (mean {st.mean(nv):.1f} v {st.mean(ov):.1f})')
print('minutes a game median', st.median(float(g['minutes']) for g in games.values()))
for who in ('new', 'old'):
    print(who, {k[1]: v for k, v in ch.items() if k[0] == who})
