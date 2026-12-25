#!/usr/bin/env python3
"""First-time overlaps: a unit that ends inside another one (or off the table, or in terrain it may not enter).

    python3 -I overlaps.py <folder holding game-*.log.jsonl, searched downwards> > overlaps.tsv

Reads the game's own PlacementOverlap log rows. A pair is counted ONCE a game, at its first row. The "mover" is the last of
the two whose logged place changed before that row: usually the one that made the overlap, but a character inside a unit, a
unit moved by a fight, or a re-formed unit can hide the real cause, so read the moves before calling a side guilty.
Which side the new opponent plays is not in the row: join on the round's own list of who played what (columns game, moverSide).
Depth is in inches: 0.03 and less is a rounding sliver.
"""
import json, pathlib, re, sys

ROW = re.compile(r': (.*?) stands ([\d.]+)" (.*?) \(a warn')
print('round\tgame\tturn\tturnSide\tphase\tlogId\tdepth\tunit\tother\tmover\tmoverSide\tmoveType\tmoveLogId')
for f in sorted(pathlib.Path(sys.argv[1]).rglob('game-*.log.jsonl')):
    with open(f, encoding='utf-8') as lines:
        rows = [json.loads(l) for l in lines]
    seen = set()
    for i, r in enumerate(rows):
        m = ROW.search(r.get('summary') or '') if r.get('type') == 'PlacementOverlap' else None
        if not m or (m[1], m[3]) in seen or (m[3].removeprefix('inside '), 'inside ' + m[1]) in seen:
            continue
        seen.add((m[1], m[3]))
        pair = (m[1], m[3].removeprefix('inside '))
        last = next((q for q in reversed(rows[:i]) if q.get('actor') in pair
                     and (q.get('to') or [None])[0] is not None and q.get('from') != q.get('to')), {})
        rnd = next((p for p in f.parts if p.startswith('round-')), '')
        print('\t'.join(str(x) for x in (rnd, f.name, r.get('turn'), r.get('side'), r.get('phase'), r.get('id'), m[2], m[1], m[3],
                                         last.get('actor', ''), last.get('side', ''), last.get('type', ''), last.get('id', ''))))
