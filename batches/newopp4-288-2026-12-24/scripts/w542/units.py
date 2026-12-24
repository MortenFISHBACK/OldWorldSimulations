from load import *
import statistics as st
C=collections.defaultdict(lambda: collections.Counter())
N=0
for d,who,r in rounds():
    new='Mine' if who=='mine' else 'Opponent'
    ended={ } 
    gs=list(csv.DictReader(open(d+'/games.csv')))
    okn=sum(1 for g in gs if g['ended']=='yes'); N+=okn
    for l in open(d+'/units.jsonl'):
        u=json.loads(l)
        s='NEW' if u['side']==new else 'BASE'
        c=C[s]
        c['units']+=1; c['pts']+=u['points']
        c['vpGivenUp']+=u['vpGivenUp'] or 0
        c['vpEarned']+=u['vpEarned'] or 0
        c['chDecl']+=u['chargesDeclared']; c['chCont']+=u['chargesInContact']; c['chRecv']+=u['chargesReceived']
        c['won']+=u['combatsWon']; c['lost']+=u['combatsLost']; c['drawn']+=u['combatsDrawn']
        c['wDealt']+=u['woundsDealt']; c['wTaken']+=u['woundsTaken']
        if not u['fought']: c['neverFoughtPts']+=u['points']
        if u['gone']:
            c['gone']+=1; c['gonePts']+=u['points']
            c['cause:'+str(u['goneCause'])]+=u['vpGivenUp'] or 0
            c['n:'+str(u['goneCause'])]+=1
            c['round:%s'%u['goneRound']]+=u['vpGivenUp'] or 0
        elif (u['vpGivenUp'] or 0)>0:
            c['cause:alive(half/flee)']+=u['vpGivenUp']
print('games',N)
keys=sorted(set(C['NEW'])|set(C['BASE']))
for k in keys: print('%-40s %9.1f %9.1f'%(k,C['NEW'][k]/288,C['BASE'][k]/288))
