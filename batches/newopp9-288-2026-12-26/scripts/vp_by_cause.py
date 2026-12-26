# vp_by_cause.py <merge A> <merge B>: VP won a game by each side, by how the enemy unit went (units.jsonl goneCause), plus objectives
# (games.csv VP less units' VP), over the games ended in both and outside the crashed pairs; the last line is B less A for the new opponent.
import csv,glob,json,sys,collections,statistics as st,math
OUT={(25,'L0210'),(73,'L0210'),(45,'L1819'),(93,'L1819')}
def load(M):
    out={}
    for r in range(1,97):
        new='Mine' if r<=48 else 'Opponent'
        for d in glob.glob(f'{M}/r{r}/*/'):
            for row in csv.DictReader(open(d+'games.csv')):
                if row['ended']!='yes' or (r,row['pair']) in OUT: continue
                c=collections.Counter(); vm,vo=map(int,row['vp_mine_opponent'].split('-')); tot={'Mine':vm,'Opponent':vo}
                for g in glob.glob(f"{d}parts/{row['pair']}-*/units.jsonl"):
                    for l in open(g):
                        u=json.loads(l)
                        if u['gone'] and u['vpGivenUp']:
                            by='new' if u['side']!=new else 'old'; c[(by,u['goneCause'] or '?')]+=u['vpGivenUp']
                for s,side in (('new',new),('old','Opponent' if new=='Mine' else 'Mine')):
                    c[(s,'objectives and the rest')]=tot[side]-sum(v for (w,_),v in c.items() if w==s and _!='objectives and the rest')
                out[(r,row['pair'])]=c
    return out
A,B=load(sys.argv[1]),load(sys.argv[2]); keys=sorted(set(A)&set(B)); print('games',len(keys))
causes=sorted({c for b in (A,B) for k in keys for (_,c) in b[k]})
def ms(v): return f"{st.mean(v):+5.0f} ±{st.stdev(v)/math.sqrt(len(v)):3.0f}"
print(f"{'how won':26} | {'A new':>6} {'A old':>6} {'A net':>10} | {'B new':>6} {'B old':>6} {'B net':>10} | B net less A net")
for c in causes:
    na=[A[k][('new',c)]-A[k][('old',c)] for k in keys]; nb=[B[k][('new',c)]-B[k][('old',c)] for k in keys]
    print(f"{c:26} | {st.mean([A[k][('new',c)] for k in keys]):6.0f} {st.mean([A[k][('old',c)] for k in keys]):6.0f} {ms(na):>10} | {st.mean([B[k][('new',c)] for k in keys]):6.0f} {st.mean([B[k][('old',c)] for k in keys]):6.0f} {ms(nb):>10} | {ms([y-x for x,y in zip(na,nb)])}")
