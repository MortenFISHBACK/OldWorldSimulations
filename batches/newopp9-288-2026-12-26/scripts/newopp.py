"""New opponent (side A) fallbacks by kind and thinking time. Usage: python3 -I newopp.py <merge dir>"""
import sys, glob, json, re, collections, statistics as st
M = sys.argv[1]
fb = collections.Counter(); why = collections.Counter(); dec = collections.Counter(); cand = collections.Counter(); notread = collections.Counter()
turns = {'A': [], 'B': []}; games = 0
def kind(x, s):
    p = x['phase']
    if 'charge' in s and ('does not charge' in s or 'declares' in s): return 'charge'
    if x['type'] in ('Computer',) and p == 'Shooting':
        return 'war machine/breath' if re.search(r'war machine|breath|template|stone thrower|cannon|bolt thrower|grapeshot', s, re.I) else 'shot'
    if re.search(r'\bcasts?\b|does not cast|spell', s, re.I): return 'spell'
    if re.search(r'hold|flee|stand and shoot|charged by', s, re.I): return 'reaction'
    if p == 'Movement': return 'move'
    return p.lower()
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'
    for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        games += 1; tt = collections.defaultdict(float)
        for l in open(g):
            x = json.loads(l)
            if x.get('kind') != 'action': continue
            s = x.get('summary') or ''; side = 'A' if x['side'] == A else 'B'
            if x['type'] == 'ThinkingTime':
                m = re.match(r'THINKING TIME: ([0-9.]+) s', s)
                if m: tt[(side, x['turn'])] += float(m.group(1))
                continue
            if side != 'A': continue
            if x['type'] == 'Candidates':
                k = s.split(':')[0].replace('CANDIDATES ', ''); cand[k] += 1
                if re.search(r'not read \(|could not read', s): notread[k] += 1
            if x['type'] != 'Computer': continue
            if "worked out on the game's rules" in s: dec['move by the calculation'] += 1
            if 'not by the calculation' in s:
                k = kind(x, s); fb[k] += 1
                w = s.split('not by the calculation:')[-1].strip()[:70]; why[(k, re.sub(r'[0-9.]+', 'N', w))] += 1
            elif 'could not read' in s:
                k = kind(x, s); fb[k + ' (could not read)'] += 1
                w = re.sub(r'#?\d+', 'N', s.split('could not read')[-1].strip())[:80]; why[(k + ' (could not read)', w)] += 1
        for (side, t), v in tt.items(): turns[side].append(v)
print('games', games)
print('FALL BACKS on side A by kind (Computer lines):'); [print(f'  {v:6d} {k}') for k, v in fb.most_common()]
print('  top reasons:'); [print(f'  {v:6d} {k[0]}: {k[1]}') for k, v in why.most_common(30)]
print('side A CANDIDATES rows by kind (rows / with a not-read or could-not-read option):')
[print(f'  {k:10s} {v:6d} / {notread[k]}') for k, v in cand.most_common()]
print('moves by the calculation', dec['move by the calculation'])
for s in 'AB':
    v = turns[s]
    if v: print(f'thinking per game round, side {s}: n {len(v)} mean {st.mean(v):.1f} s median {st.median(v):.1f} s slowest {max(v):.1f} s over 5 s {sum(1 for x in v if x > 5)} over 15 s {sum(1 for x in v if x > 15)}')
