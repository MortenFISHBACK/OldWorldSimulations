# VP won by shots, war machines and magic, a game, each side; over the games that ended in every batch given (like for like).
import csv,glob,json,sys,collections,statistics as st,math
def load(M):
    out={}
    for r in range(1,97):
        new='Mine' if r<=48 else 'Opponent'
        for d in glob.glob(f'{M}/r{r}/*/'):
            for row in csv.DictReader(open(d+'games.csv')):
                if row['ended']!='yes': continue
                c=collections.Counter()
                for g in glob.glob(f"{d}parts/{row['pair']}-*/units.jsonl"):
                    for l in open(g):
                        u=json.loads(l)
                        if u['gone'] and u['goneCause'] in ('Shooting','WarMachine','Magic'):
                            by='new' if u['side']!=new else 'old'   # the side that won the VP
                            c[(by,u['goneCause'])]+=u['vpGivenUp'] or 0
                out[(r,row['pair'])]=c
    return out
B=[load(m) for m in sys.argv[1:]]; keys=set(B[0]).intersection(*B[1:])
print(f'games ended in every batch: {len(keys)}')
for m,b in zip(sys.argv[1:],B):
    t={s:[sum(b[k][(s,c)] for c in ('Shooting','WarMachine','Magic')) for k in keys] for s in ('new','old')}
    parts={(s,c):sum(b[k][(s,c)] for k in keys)/len(keys) for s in ('new','old') for c in ('Shooting','WarMachine','Magic')}
    print(m, ' '.join(f"{s}: {st.mean(t[s]):.0f} a game (shots {parts[(s,'Shooting')]:.0f}, machines {parts[(s,'WarMachine')]:.0f}, magic {parts[(s,'Magic')]:.0f})" for s in ('new','old')))
d=[sum(B[-1][k][('new',c)] for c in ('Shooting','WarMachine','Magic'))-sum(B[0][k][('new',c)] for c in ('Shooting','WarMachine','Magic')) for k in keys]
print(f'new opponent, change game by game (last less first): {st.mean(d):+.0f} ± {st.stdev(d)/math.sqrt(len(d)):.0f}')
