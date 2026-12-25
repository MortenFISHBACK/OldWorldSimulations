from load import *
import statistics as st
C=collections.Counter(); N=0; ex=[]; newp=[]; basew=[]
for g in games():
    if g['ended']!='yes': continue
    N+=1
    f=g['dir']+'/game-%s-%s-%s.log.jsonl'%(g['pair'],g['scenario'],g['seed'])
    jobs={}; cands={}; decl=set(); pts={}
    for l in open(f):
        if not('JOB SPLIT' in l or 'CANDIDATES CHARGE' in l or 'declares a charge' in l): continue
        d=json.loads(l)
        if d['kind']!='action': continue
        s=d['summary']; t=d['type']
        m=re.search(r'destroyed [\d.]+ x ([\d.]+)',s)
        if t=='JobSplit' and m and d['actor_id']: pts[d['actor_id']]=float(m.group(1))
        if d['side']!=g['new']: continue
        if t=='JobSplit' and s.startswith('JOB SPLIT') and d['phase']=='Strategy':
            m=re.search(r'\| 1\. charge #(\d+) [^\[]*\[TAKEN\]: worth ([+-][\d.]+)',s)
            if m: jobs[(d['turn'],d['actor_id'])]=(int(m.group(1)),float(m.group(2)))
        elif t=='Candidates' and s.startswith('CANDIDATES CHARGE'):
            o={}
            for op in s.split(' | ')[1:]:
                mm=re.match(r'\d+\. ([+-][\d.]+) VP: charge #(\d+)[^:]*: (.*)',op)
                if mm: o[int(mm.group(2))]=(float(mm.group(1)),mm.group(3),'[TAKEN]' in op)
            cands[(d['turn'],d['actor_id'])]=o
        elif t=='Charge' and 'declares' in s: decl.add((d['turn'],d['actor_id'],d['target_id']))
    for (turn,u),(tg,w) in jobs.items():
        C['Baseline plan: charge']+=1
        if (turn,u,tg) in decl: C['  new opponent declared the same charge']+=1; continue
        if any(k[0]==turn and k[1]==u for k in decl): C['  new opponent charged another target']+=1; continue
        o=cands.get((turn,u))
        if o is None: C['  no charge row for the unit (not on offer when asked)']+=1; continue
        if tg not in o: C['  target not among its charges on offer']+=1; continue
        v,what,_=o[tg]
        if 'not read' in what: C['  not read']+=1
        elif 'cannot reach' in what: C['  cannot reach']+=1
        elif v<=0:
            C['  priced 0 or below by the new opponent']+=1; C['    target pts']+=pts.get(tg,0); newp.append(v); basew.append(w)
            if len(ex)<8 and pts.get(tg,0)>250: ex.append((g['pair'],turn,d['actor'],what[:80],'new',v,'baseline plan',w,'target pts',pts.get(tg)))
        else: C['  priced above 0 but its move was worth more']+=1
    for (turn,u,tg) in decl:
        if (turn,u) in cands or True:
            j=jobs.get((turn,u))
            C['new opponent charges declared']+=1
            if not j: C['  ...that the Baseline plan did not have as a charge']+=1
            elif j[0]!=tg: C['  ...Baseline plan had another target']+=1
for k,v in C.items(): print('%-60s %6d %6.2f'%(k,v,v/N))
print('declined: new price median',st.median(newp),'Baseline worth median',st.median(basew))
for e in ex: print(e)
