"""BLOCK counts for the block 288 (A = rounds 1-48 Mine, 49-96 Opponent). Usage: python3 -I block.py <merge dir>
Per BLOCK row (actor = the blocker, target = "X's charge on Y ..."): NOT AS PRICED lines naming the blocker's BLOCK row that turn;
what X did in the enemy's next turn: charged Y, charged the blocker, charged another unit, or declared no charge."""
import sys, glob, json, re, collections
M = sys.argv[1]; c = collections.Counter()
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'
    for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        rows = [json.loads(l) for l in open(g)]
        acts = [d for d in rows if d.get('kind') == 'action']
        order = []  # (turn, side) in play order
        for d in acts:
            k = (d.get('turn'), d.get('side'))
            if k[1] in ('Mine', 'Opponent') and (not order or order[-1] != k): order.append(k)
        blocks = []
        for d in acts:
            s = d.get('summary') or ''
            if d.get('type') == 'OpponentRule' and s.startswith('BLOCK:'):
                arm = 'A' if d['side'] == A else 'B'; c[(arm, 'block rows')] += 1
                if '| CHANGED' in s: c[(arm, 'block rows CHANGED')] += 1
                m = re.match(r"(.*?)'s charge on (.*?) \(", d.get('target') or '')
                blocks.append((arm, d['turn'], d['side'], d.get('actor'), m.group(1) if m else None, m.group(2) if m else None))
            if 'NOT AS PRICED' in s and 'BLOCK row' in s:
                c[('A' if d['side'] == A else 'B', 'block NOT AS PRICED')] += 1
        for arm, t, side, blocker, x, y in blocks:
            if x is None: c[(arm, 'charger not read')] += 1; continue
            try: i = order.index((t, side))
            except ValueError: continue
            nxt = next((k for k in order[i + 1:] if k[1] != side), None)
            if nxt is None: c[(arm, 'no enemy turn after')] += 1; continue
            tg = [d.get('target') for d in acts if (d.get('turn'), d.get('side')) == nxt and d.get('type') == 'Charge'
                  and d.get('actor') == x and 'declares a charge against' in (d.get('summary') or '')]
            if not tg: c[(arm, 'his charger: no charge')] += 1
            elif y in tg: c[(arm, 'his charger: still charged the friend')] += 1
            elif blocker in tg: c[(arm, 'his charger: charged the blocker')] += 1
            else: c[(arm, 'his charger: charged another unit')] += 1
for a in 'AB': print(a, {k[1]: v for k, v in sorted(c.items()) if k[0] == a})
