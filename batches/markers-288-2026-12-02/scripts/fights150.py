"""Charges the new turn took (CHARGE NOW JOB) priced above a limit: did they come true?
Usage: python3 -I fights150.py <merge dir> [limit=150]
Per charge (side A only; side B writes no CHARGE NOW JOB): the price in its line, whether it made contact that turn,
whether the target was gone (destroyed or fled off) by the end of the third round after the charge, the VP the target gave up by
the end of the game, and the VP the charger gave up by the end of the game (both from records.db, whole game, any cause)."""
import sys, glob, json, re, os, sqlite3, collections
M = sys.argv[1]; LIM = float(sys.argv[2]) if len(sys.argv) > 2 else 150.0
rx = re.compile(r'^(.*?) charges (.*?): CHARGE NOW JOB: charges .*?worth ~(-?[\d.]+) VP')
rows = []
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'; sideA = 0 if A == 'Mine' else 1
    for lg in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        m = re.match(r'game-(L\d+)-\d+-(\d+)\.log\.jsonl', os.path.basename(lg))
        dbs = glob.glob(os.path.join(os.path.dirname(lg), 'parts', f'{m.group(1)}-{m.group(2)}', 'records.db'))
        if not dbs: continue
        c = sqlite3.connect(dbs[0])
        U = {(s, b): (g, gr, vp) for s, b, g, gr, vp in c.execute(
            'select Side, coalesce(BoardName, UnitName), Gone, GoneRound, VictoryPointsGivenUp from GameRecordUnits')}
        taken, contact = [], set()
        for l in open(lg):
            d = json.loads(l)
            if d.get('kind') != 'action' or d.get('side') != A: continue
            s = d.get('summary') or ''
            mm = rx.match(s)
            if mm and float(mm.group(3)) > LIM: taken.append((d['turn'], mm.group(1), mm.group(2), float(mm.group(3))))
            if d.get('type') == 'Charge' and 'made contact' in s:
                mc = re.match(r'^(.*?) charges (.*?):', s)
                if mc: contact.add((d['turn'], mc.group(1), mc.group(2)))
        for t, ch, tg, w in taken:
            tu = U.get((1 - sideA, tg)); cu = U.get((sideA, ch))
            rows.append(dict(round=r, game=os.path.basename(lg), turn=t, charger=ch, target=tg, priced=w,
                             contact=(t, ch, tg) in contact,
                             target_gone_3=bool(tu and tu[0] and tu[1] is not None and tu[1] <= t + 2),
                             target_vp=tu[2] if tu else None, charger_vp=cu[2] if cu else None))
n = len(rows)
print(f'charges priced above {LIM:.0f} VP: {n}')
if n:
    print('made contact', sum(x['contact'] for x in rows))
    print('target gone by the end of the third round', sum(x['target_gone_3'] for x in rows))
    known = [x for x in rows if x['target_vp'] is not None]
    print(f"priced sum {sum(x['priced'] for x in rows):.0f}; target VP given up by game end {sum(x['target_vp'] for x in known)} "
          f"({len(known)} found); charger VP given up by game end {sum(x['charger_vp'] or 0 for x in rows)}")
    print('unmatched target names', n - len(known))
json.dump(rows, open(os.path.join(M, f'fights{int(LIM)}.json'), 'w'))
