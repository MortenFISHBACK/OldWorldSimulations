import pickle,collections,statistics as st
G=pickle.load(open('big.pkl','rb')); N=len(G)
def who(g,s): return 'NEW' if s==g['new'] else 'BASE'
# objectives by round
O=collections.Counter(); OT=collections.Counter()
for g in G:
    for (t,ts,s,o,p) in g['obj']:
        O[(t,who(g,s))]+=p; OT[(o,who(g,s))]+=p
print('objective VP a game by round (NEW, BASE):')
for t in range(1,8): print(t,round(O[(t,'NEW')]/N),round(O[(t,'BASE')]/N))
for o in sorted(set(k[0] for k in OT)): print(o,round(OT[(o,'NEW')]/N),round(OT[(o,'BASE')]/N))
# shots
S=collections.Counter()
for g in G:
    for sd,t,w in g['shots']: S[(who(g,sd),t)]+=1; S[(who(g,sd),t+' wounds')]+=w
for k in sorted(S): print(k,round(S[k]/N,2))
# charges
C=collections.Counter()
for g in G:
    pts=g['pts']; ga=g['gone_at']
    for c in g['charges']:
        w=who(g,c['side']); C[(w,'declared')]+=1; C[(w,'decl '+c['fac'])]+=1
        C[(w,'declared round %d'%c['turn'])]+=1
        if not c['contact']: continue
        C[(w,'contact')]+=1; C[(w,'contact '+c['fac'])]+=1
        tp=pts.get(c['t']); cp=pts.get(c['c'])
        if tp is None or cp is None: C[(w,'pts unknown')]+=1; continue
        C[(w,'known')]+=1; C[(w,'charger pts')]+=cp; C[(w,'target pts')]+=tp
        def gone_soon(i):
            x=ga.get(i)
            return x and (x[0]==c['turn'] or x[0]==c['turn']+1) 
        def gone_same(i):
            x=ga.get(i); return x and x[0]==c['turn'] and x[1]==c['side']
        if gone_same(c['t']): C[(w,'target gone same turn')]+=1; C[(w,'won pts same turn')]+=tp
        if gone_same(c['c']): C[(w,'charger gone same turn')]+=1; C[(w,'lost pts same turn')]+=cp
        if gone_soon(c['t']): C[(w,'target gone by next round')]+=1; C[(w,'won pts by next round')]+=tp
        if gone_soon(c['c']): C[(w,'charger gone by next round')]+=1; C[(w,'lost pts by next round')]+=cp
        C[(w,'cheaper charger' if cp<tp else 'dearer charger')]+=1
for k in sorted(set(k[1] for k in C)): print('%-30s NEW %8.2f  BASE %8.2f'%(k,C[('NEW',k)]/N,C[('BASE',k)]/N))
# combat results by active
R=collections.Counter()
for g in G:
    for t,a,wn in g['results']:
        if a is None: continue
        R[(who(g,a), 'draw' if wn=='draw' else 'active wins' if wn==a else 'active loses')]+=1
for k in sorted(R): print(k,round(R[k]/N,2))
