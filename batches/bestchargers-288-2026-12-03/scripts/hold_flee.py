"""Charge reactions chosen by each side (computer line "X holds: ...", "X flees: ...", "X stands and shoots: ...", "X fires and flees: ...").
Per reaction: the unit's VP given up by the end of the game (records.db, whole game, any cause) - a rough "what it earned".
Also HOLD BY POINTS rows (and CHANGED). Usage: python3 -I hold_flee.py <merge dir>"""
import sys, glob, json, re, os, sqlite3, collections
M = sys.argv[1]
rx = re.compile(r'^(.*?) (holds|flees|stands and shoots|fires and flees)(?::| at )')
cnt = collections.Counter(); vp = collections.Counter(); pts = collections.Counter(); hb = collections.Counter()
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'
    for lg in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        m = re.match(r'game-(L\d+)-\d+-(\d+)\.log\.jsonl', os.path.basename(lg))
        dbs = glob.glob(os.path.join(os.path.dirname(lg), 'parts', f'{m.group(1)}-{m.group(2)}', 'records.db'))
        U = {}
        if dbs:
            for s, b, v, p in sqlite3.connect(dbs[0]).execute(
                    'select Side, coalesce(BoardName, UnitName), VictoryPointsGivenUp, Points from GameRecordUnits'):
                U[(s, b)] = (v, p)
        for l in open(lg):
            d = json.loads(l)
            if d.get('kind') != 'action': continue
            arm = 'A' if d.get('side') == A else 'B'; s = d.get('summary') or ''
            if d.get('type') == 'OpponentRule' and s.startswith('HOLD BY POINTS'):
                hb[(arm, 'rows')] += 1
                if '| CHANGED' in s: hb[(arm, 'changed')] += 1
            if d.get('type') != 'Computer': continue
            mm = rx.match(s)
            if not mm: continue
            k = (arm, mm.group(2)); cnt[k] += 1
            side = 0 if d['side'] == 'Mine' else 1
            u = U.get((side, mm.group(1)))
            if u: vp[k] += u[0]; pts[k] += u[1]
for arm in 'AB':
    print(arm, 'HOLD BY POINTS rows', hb[(arm, 'rows')], 'CHANGED', hb[(arm, 'changed')])
    for kind in ('holds', 'flees', 'stands and shoots', 'fires and flees'):
        k = (arm, kind)
        print(f'  {kind}: {cnt[k]}  (units worth {pts[k]} pts gave up {vp[k]} VP by game end)')
