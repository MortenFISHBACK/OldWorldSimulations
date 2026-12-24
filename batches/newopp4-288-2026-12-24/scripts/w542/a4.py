import pickle,collections
G=pickle.load(open('big.pkl','rb')); N=len(G)
def who(g,s): return 'NEW' if s==g['new'] else 'BASE'
C=collections.Counter(); n=collections.Counter()
for g in G:
    pts=g['pts']; side=g['side']
    for i,(t,act,ph) in g['gone_at'].items():
        if i not in side or i not in pts: C[('?','unknown unit')]+=1; continue
        w=who(g,side[i])
        # last landed charge involving i up to turn t
        last=None
        for c in g['charges']:
            if not c['contact'] or c['turn']>t: continue
            if c['c']==i: last=('its own charge',c)
            elif c['t']==i: last=('it was charged',c)
        if last and (t-last[1]['turn'])<=2 and ph in('Combat','Movement','Strategy'):
            k=last[0]+(' (in flank/rear)' if last[0]=='it was charged' and last[1]['fac']!='front' else ' (in front)' if last[0]=='it was charged' else '')
            if last[0]=='its own charge': k+=' round %s'%('same' if last[1]['turn']==t else 'later')
        else:
            k='no fight: '+str(ph)
        C[(w,k)]+=pts[i]; n[(w,k)]+=1
ks=sorted(set(k for _,k in C))
tot={'NEW':0,'BASE':0}
print('%-42s %8s %8s %8s'%('points of units lost a game, by how','NEW','BASE','gap'))
for k in ks:
    a,b=C[('NEW',k)]/N,C[('BASE',k)]/N; tot['NEW']+=a; tot['BASE']+=b
    print('%-42s %8.1f %8.1f %8.1f   n %.2f %.2f'%(k,a,b,a-b,n[('NEW',k)]/N,n[('BASE',k)]/N))
print(tot)
