from load import *
import pickle
OUT=[]
for g in games():
    if g['ended']!='yes': continue
    f=g['dir']+'/game-%s-%s-%s.log.jsonl'%(g['pair'],g['scenario'],g['seed'])
    new=g['new']; R=dict(pair=g['pair'],rnd=g['rnd'],sc=g['scenario'],new=new,margin=None)
    vm,vo=map(int,g['vp_mine_opponent'].split('-')); R['margin']=(vm-vo) if new=='Mine' else (vo-vm)
    side={}; pts={}; name={}; active=None; turn=0
    on={}; gone_at={}  # id -> (turn,active,phase)
    charges=[]; obj=[]; results=[]; shots=[]; cand=[]; claims=[]; phase=None
    lastact=(0,None,None); amap={}
    for l in open(f):
        d=json.loads(l)
        k=d['kind']
        if k=='frame':
            for u in d['units']:
                i=u['id']
                if u['on']==1: on[i]=1
                elif on.get(i)==1:
                    on[i]=0; gone_at.setdefault(i,d['after'])
            continue
        if k=='objective':
            obj.append((d['turn'],d['turn_side'],d['side'],d['objective'],d['points'])); continue
        if k!='action': continue
        t=d['type']; s=d['summary']; sd=d['side']
        for m in re.finditer(r'#(\d+) ([^#|]*?) \((\d+) pts',s):
            pts[int(m.group(1))]=int(m.group(3))
        if t in('JobSplit','PriceParts') and d['actor_id']:
            m=re.search(r'destroyed [\d.]+ x ([\d.]+)',s)
            if m: pts[d['actor_id']]=float(m.group(1)); side.setdefault(d['actor_id'],sd)
        if t=='Deployment' and d['actor_id']: side[d['actor_id']]=sd; name[d['actor_id']]=d['actor']
        if t=='Computer' and s.startswith('Ends its Strategy phase'): active=sd
        if t in('March','RemainingMove') and d['actor_id'] and d['actor_id'] not in side: side[d['actor_id']]=sd
        turn=d['turn']; lastact=(turn,active,d['phase']); amap[d['id']]=lastact
        if t=='Charge':
            if 'declares a charge' in s:
                fac='flank' if 'in its flank' in s else 'rear' if 'in its rear' in s else 'front'
                charges.append(dict(turn=turn,side=sd,c=d['actor_id'],t=d['target_id'],fac=fac,contact=False,cn=d['actor'],tn=d['target']))
                side[d['actor_id']]=sd
            elif 'made contact' in s:
                for c in reversed(charges):
                    if c['c']==d['actor_id'] and c['turn']==turn: c['contact']=True; break
        elif t=='CombatResult':
            m=re.search(r'(Mine|Opponent) wins',s)
            results.append((turn,active,m.group(1) if m else 'draw'))
        elif t in('Shooting','WarMachineShot'):
            m=re.search(r'(\d+) wound\(s\)',s); shots.append((sd,t,int(m.group(1)) if m else 0))
        elif t=='SpellCast':
            shots.append((sd,'cast ok' if 'cast successfully' in s else 'cast fail',0))
        elif t=='Candidates' and sd==new and s.startswith('CANDIDATES CHARGE'):
            cand.append((turn,s))
        elif t=='Computer' and sd==new and d['phase']=='Movement':
            m=re.match(r'(.+?) charges (.+?): worked out on the game.s rules[^:]*:(?: the Charge roll lands [\d, ]+ in 100,)? wins (-?[\d.]+) VP, loses (-?[\d.]+) VP',s)
            if m: claims.append((turn,m.group(1),m.group(2),float(m.group(3)),float(m.group(4))))
    gone_at={i:amap.get(a,(99,None,None)) for i,a in gone_at.items()}
    R.update(side=side,pts=pts,name=name,gone_at=gone_at,charges=charges,obj=obj,results=results,shots=shots,cand=cand,claims=claims)
    OUT.append(R)
pickle.dump(OUT,open('big.pkl','wb'))
print(len(OUT))
