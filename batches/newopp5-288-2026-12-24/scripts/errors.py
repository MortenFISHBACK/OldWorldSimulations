"""OPPONENT ERROR lines by kind. Usage: python3 -I errors.py <merge dir> (r<N>/<batch>/game-*.log.jsonl)."""
import sys, glob, json, re, collections
M = sys.argv[1]
fk = collections.Counter(); cr = collections.Counter(); hold = 0; games = set(); allg = 0
chal_games = collections.Counter(); chal_fights = collections.Counter(); ex = {}
def norm(s): return re.sub(r'#?\d+(\.\d+)?', 'N', s)
for r in range(1, 97):
    A = 'Mine' if r <= 48 else 'Opponent'
    for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        allg += 1; key = (r, g.split('/')[-1]); fights = set()
        for l in open(g):
            x = json.loads(l)
            if x.get('kind') != 'action': continue
            s = x.get('summary') or ''
            if 'OPPONENT ERROR' not in s: continue
            games.add(key)
            side = 'new' if x['side'] == A else 'Baseline'
            if x['type'] == 'NewOpponentError':
                m = re.match(r'NEW OPPONENT ERROR \[([^\]]+)\] (.*?): could not work out (.*?)(?: - (.*))?$', s)
                k = (side, m.group(1) if m else '?', norm((m.group(3) if m else s))[:90]); fk[k] += 1; ex.setdefault(k, s[:300])
            else:
                why = s.split('OPPONENT ERROR:')[-1].strip()
                kinds = ['a die rolled while the shot was worked out', 'wounds not resolved as one batch', "wounds in more than one batch (the champion's share", 'wounds in more than one batch', 'the game refused']
                kk = next((q for q in kinds if q in why), norm(re.sub(r'could not work out [^(]*', 'could not work out X ', why))[:90])
                k = (side, x['type'] + '/' + x['phase'], kk); cr[k] += 1; ex.setdefault(k, s[:300])
                if 'holds fire' in s: hold += 1
            if 'a challenge stands with no answer given' in s:
                chal_games[key] += 1; fights.add((x['turn'], x['phase']))
        if fights: chal_fights[key] = len(fights)
print(f'games {allg}, with an OPPONENT ERROR line {len(games)}')
print('NewOpponentError rows by kind (side, step, what):'); [print(f'  {v:5d} {k}') for k, v in fk.most_common()]
print('OPPONENT ERROR inside Computer/other rows by kind (side, type/phase, why):'); [print(f'  {v:5d} {k}') for k, v in cr.most_common(25)]
print(f'  of those ending in "holds fire": {hold}')
n = len(chal_games); f = sum(chal_fights.values())
print(f'"a challenge stands with no answer given": {sum(chal_games.values())} lines in {n} games, {f} fights (combat phases), {f/max(1,allg):.2f} a game over all games, {f/max(1,n):.2f} a game where it shows')
print('examples:'); [print('  ', k, '|', v) for k, v in list(ex.items())[:12]]
