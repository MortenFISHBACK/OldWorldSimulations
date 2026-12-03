"""Marker counts per side for a 288 (A = rounds 1-48 Mine, 49-96 Opponent). Usage: python3 -I markers.py <merge dir with r1..r96>
- marker holds: objective records with an index (a unit scoring a marker at a turn end), and the points those records name;
- VP from objectives: games.csv vp_objectives_<side>;
- slots left empty: markers on the board x turn ends, held by nobody (no objective record for that marker at that turn end);
- dear units on a marker: units of 210+ points (records.db) that held a marker at least once; how many gave up VP by game end, and how much (whole game, any cause);
- rule rows: HOLDERS BY POINTS, MARKER BY POINTS, NON-CORE BY POINTS (and CHANGED)."""
import sys, glob, json, os, re, csv, sqlite3, collections
M = sys.argv[1]
c = collections.Counter(); empty = 0; slots = 0
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'
    arm = lambda s: 'A' if s == A else 'B'
    for bd in glob.glob(f'{M}/r{r}/*/'):
        for row in csv.DictReader(open(bd + 'games.csv')):
            c[('A', 'vp_objectives')] += int(row['vp_objectives_' + ('mine' if A == 'Mine' else 'opponent')] or 0)
            c[('B', 'vp_objectives')] += int(row['vp_objectives_' + ('opponent' if A == 'Mine' else 'mine')] or 0)
        for lg in glob.glob(bd + 'game-*.log.jsonl'):
            m = re.match(r'game-(L\d+)-\d+-(\d+)\.log\.jsonl', os.path.basename(lg))
            U = {}
            for db in glob.glob(os.path.join(bd, 'parts', f'{m.group(1)}-{m.group(2)}', 'records.db')):
                for s, b, v, p in sqlite3.connect(db).execute('select Side, coalesce(BoardName, UnitName), VictoryPointsGivenUp, Points from GameRecordUnits'):
                    U[('Mine' if s == 0 else 'Opponent', b)] = (v, p)
            nmark = 0; held = set(); turns = set(); holders = set()
            for l in open(lg):
                d = json.loads(l); k = d.get('kind')
                if k == 'board': nmark = len(d.get('markers') or [])
                elif k == 'objective' and d.get('index') is not None:
                    c[(arm(d['side']), 'marker_holds')] += 1; c[(arm(d['side']), 'marker_hold_points')] += d.get('points') or 0
                    held.add((d['turn'], d['turn_side'], d['index'])); holders.add((d['side'], d['unit']))
                elif k == 'action':
                    if d.get('turn') is not None and d.get('side') in ('Mine', 'Opponent'): turns.add((d['turn'], d['side']))
                    s = d.get('summary') or ''
                    if d.get('type') == 'OpponentRule':
                        for tag in ('HOLDERS BY POINTS', 'MARKER BY POINTS', 'NON-CORE BY POINTS'):
                            if s.startswith(tag):
                                c[(arm(d['side']), tag)] += 1
                                if '| CHANGED' in s: c[(arm(d['side']), tag + ' CHANGED')] += 1
            if nmark:
                n = 6 * 2 * nmark; slots += n; empty += n - len(held)
            for side, u in holders:
                v, p = U.get((side, u), (None, None))
                if p is not None and p >= 210:
                    c[(arm(side), 'dear_holders')] += 1
                    if v: c[(arm(side), 'dear_holders_gave_up')] += 1; c[(arm(side), 'dear_holders_vp_given_up')] += v
print('marker slots (markers x 12 turn ends)', slots, 'held by nobody', empty)
for a in 'AB':
    print(a, {k[1]: v for k, v in sorted(c.items()) if k[0] == a})
