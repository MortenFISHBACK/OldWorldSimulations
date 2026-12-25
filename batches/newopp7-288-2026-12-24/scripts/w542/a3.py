import pickle,collections,re,statistics as st
G=pickle.load(open('big.pkl','rb')); N=len(G)
def who(g,s): return 'NEW' if s==g['new'] else 'BASE'
rows=[]
for g in G:
    pts=g['pts']; ga=g['gone_at']
    cl={(t,cn):(w,l) for (t,cn,tn,w,l) in g['claims']}
    for c in g['charges']:
        if who(g,c['side'])!='NEW': continue
        k=cl.get((c['turn'],c['cn']))
        if not k: continue
        w,l=k; tp=pts.get(c['t'],0); cp=pts.get(c['c'],0)
        def same(i):
            x=ga.get(i); return bool(x and x[0]==c['turn'] and x[1]==c['side'])
        def soon(i):
            x=ga.get(i); return bool(x and x[0] in (c['turn'],c['turn']+1))
        rows.append(dict(w=w,l=l,tp=tp,cp=cp,contact=c['contact'],ts=same(c['t']),cs=same(c['c']),tn=soon(c['t']),cn=soon(c['c']),fac=c['fac'],g=g['pair'],names=(c['cn'],c['tn'],c['turn'])))
print(len(rows))
def rep(name,R):
    n=len(R)
    if not n: return
    print('%-34s n %4d (%.2f/game) landed %3d%% | claimed wins %6.1f loses %6.1f | came same turn: won %6.1f lost %6.1f | by next round: won %6.1f lost %6.1f | target %4.0f charger %4.0f pts'%(name,n,n/N,100*sum(r['contact'] for r in R)/n,
      st.mean(r['w'] for r in R),st.mean(r['l'] for r in R),
      st.mean(r['tp']*r['ts'] for r in R),st.mean(r['cp']*r['cs'] for r in R),
      st.mean(r['tp']*r['tn'] for r in R),st.mean(r['cp']*r['cn'] for r in R),st.mean(r['tp'] for r in R),st.mean(r['cp'] for r in R)))
rep('all',rows)
rep('loses figure below 0',[r for r in rows if r['l']<0])
rep('loses figure 0 or above',[r for r in rows if r['l']>=0])
rep('value (wins-loses) > 200',[r for r in rows if r['w']-r['l']>200])
rep('value 50..200',[r for r in rows if 50<r['w']-r['l']<=200])
rep('value <=50',[r for r in rows if r['w']-r['l']<=50])
rep('charger cheaper than half target',[r for r in rows if r['cp']<0.5*r['tp']])
rep('wins fig > target pts',[r for r in rows if r['w']>r['tp']+1 and r['tp']>0])
bad=sorted([r for r in rows if r['l']<-100],key=lambda r:r['l'])[:12]
for r in bad: print(r['g'],r['names'],'wins',r['w'],'loses',r['l'],'target',r['tp'],'charger',r['cp'],'target gone',r['tn'],'charger gone',r['cn'])
