# Change in the new opponent's margin, game by game, between two batches with the same pairs, seeds and sides.
import csv,glob,sys,statistics as st,math
def load(M):
    g={}
    for r in range(1,97):
        new='mine' if r<=48 else 'opponent'; old='opponent' if new=='mine' else 'mine'
        for f in glob.glob(f'{M}/r{r}/*/games.csv'):
            for row in csv.DictReader(open(f)):
                if row['ended']!='yes': continue
                vm,vo=map(int,row['vp_mine_opponent'].split('-')); vp={'mine':vm,'opponent':vo}
                k={c:int(row[f'vp_{c}_{new}'])-int(row[f'vp_{c}_{old}']) for c in ('kills','objectives','leaders')}
                g[(r,row['pair'])]=(vp[new]-vp[old],k)
    return g
a,b=load(sys.argv[1]),load(sys.argv[2]); both=sorted(set(a)&set(b))
d=[b[k][0]-a[k][0] for k in both]
print(f'games in both {len(both)}: change {st.mean(d):+.0f} ± {st.stdev(d)/math.sqrt(len(d)):.0f} (1 SE); better {sum(x>0 for x in d)}, worse {sum(x<0 for x in d)}, same {sum(x==0 for x in d)}')
for c in ('kills','objectives','leaders'):
    e=[b[k][1][c]-a[k][1][c] for k in both]; print(f'  {c:10s} change {st.mean(e):+.0f} ± {st.stdev(e)/math.sqrt(len(e)):.0f}')
pr={}
for (r,p) in both: pr.setdefault(p,[]).append(b[(r,p)][0]-a[(r,p)][0])
pv=[st.mean(v) for v in pr.values() if len(v)==2]
print(f'pairs with both games {len(pv)}: change {st.mean(pv):+.0f} ± {st.stdev(pv)/math.sqrt(len(pv)):.0f}')
