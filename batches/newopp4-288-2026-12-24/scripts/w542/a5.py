from load import *
C=collections.Counter(); N=0
for g in games():
    if g['ended']!='yes': continue
    N+=1
    f=g['dir']+'/game-%s-%s-%s.log.jsonl'%(g['pair'],g['scenario'],g['seed'])
    for l in open(f):
        if '"MissileNotTried"' in l or '"ShotNotTaken"' in l or '"SpellNotCast"' in l or 'holds fire' in l or '"March"' in l or '"RemainingMove"' in l or '"SpellCast"' in l:
            d=json.loads(l)
            if d['kind']!='action': continue
            w='NEW' if d['side']==g['new'] else 'BASE'
            t=d['type']; s=d['summary']
            if t in('MissileNotTried','ShotNotTaken'):
                C[(t+': '+s.split(': ')[1][:28],w)]+=1
            elif t=='Computer' and 'holds fire' in s: C[('holds fire: '+('could not read' if 'could not read' in s else 'other'),w)]+=1
            elif t in('March','RemainingMove'):
                C[(t,w)]+=1
                m=re.search(r'(?:marches|moves) ([\d.]+)"',s)
                if m: C[(t+' inches',w)]+=float(m.group(1))
            elif t=='SpellCast':
                m=re.search(r'attempts ([^(]+) \(',s)
                C[('cast',w)]+=1
for k in sorted(set(k for k,_ in C)): print('%-55s NEW %7.2f BASE %7.2f'%(k,C[(k,'NEW')]/N,C[(k,'BASE')]/N))
