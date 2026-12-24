from load import *
import pickle,statistics as st
G={ (g['pair'],g['rnd']):g for g in pickle.load(open('big.pkl','rb'))}
N=0; C=collections.Counter(); rows=collections.defaultdict(list)
for g in games():
    if g['ended']!='yes': continue
    N+=1; B=G[(g['pair'],g['rnd'])]
    f=g['dir']+'/game-%s-%s-%s.log.jsonl'%(g['pair'],g['scenario'],g['seed'])
    jobs={}
    for l in open(f):
        if 'JOB SPLIT' not in l: continue
        d=json.loads(l); s=d['summary']
        if d['type']=='JobSplit' and s.startswith('JOB SPLIT') and d['phase']=='Strategy':
            w='NEW' if d['side']==g['new'] else 'BASE'
            m=re.search(r'\| 1\. (charge|close in to charge) #(\d+)',s)
            if m:
                C[(w,'plan: '+m.group(1))]+=1
                if m.group(1)=='charge': jobs[(d['turn'],d['actor_id'])]=int(m.group(2))
            m=re.search(r'\| 1\. (\w+)',s); C[(w,'job1: '+m.group(1) if m else 'job1: ?')]+=1
    pts=B['pts']; ga=B['gone_at']
    for c in B['charges']:
        w='NEW' if c['side']==g['new'] else 'BASE'
        j=jobs.get((c['turn'],c['c']))
        k=(w,'planned by the Baseline plan too' if j==c['t'] else 'not in the Baseline plan')
        def soon(i):
            x=ga.get(i); return bool(x and x[0] in (c['turn'],c['turn']+1))
        tp=pts.get(c['t'],0); cp=pts.get(c['c'],0)
        rows[k].append((c['contact'],tp*soon(c['t']) if c['contact'] else 0,cp*soon(c['c']),tp,cp,c['fac']!='front'))
for k in sorted(C): print(k,round(C[k]/N,2))
for k,R in sorted(rows.items()):
    n=len(R)
    print('%-45s n/game %.2f landed %2d%% flank/rear %2d%% target %3.0f charger %3.0f | a charge: won %5.1f lost %5.1f | a game: won %5.1f lost %5.1f'%(k,n/N,100*st.mean(r[0] for r in R),100*st.mean(r[5] for r in R),st.mean(r[3] for r in R),st.mean(r[4] for r in R),st.mean(r[1] for r in R),st.mean(r[2] for r in R),sum(r[1] for r in R)/N,sum(r[2] for r in R)/N))
