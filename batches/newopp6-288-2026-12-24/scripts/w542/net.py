# Points won and lost by the charges each side starts, a game: a target or charger gone by the end of the next round, each unit counted once per game.
import pickle,collections
G=pickle.load(open('big.pkl','rb')); N=len(G); C=collections.Counter()
for g in G:
    pts=g['pts']; ga=g['gone_at']; won=collections.defaultdict(set); lost=collections.defaultdict(set)
    for c in g['charges']:
        if not c['contact']: continue
        w='NEW' if c['side']==g['new'] else 'BASE'
        for i,S in ((c['t'],won),(c['c'],lost)):
            x=ga.get(i)
            if x and x[0] in (c['turn'],c['turn']+1) and pts.get(i) is not None: S[w].add(i)
    for w in ('NEW','BASE'):
        C[(w,'won')]+=sum(pts[i] for i in won[w]); C[(w,'lost')]+=sum(pts[i] for i in lost[w])
for w in ('NEW','BASE'): print(w,'won %.0f lost %.0f net %+.0f'%(C[(w,'won')]/N,C[(w,'lost')]/N,(C[(w,'won')]-C[(w,'lost')])/N))
