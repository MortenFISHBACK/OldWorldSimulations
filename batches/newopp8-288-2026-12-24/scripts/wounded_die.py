# Of the enemy units the new opponent wounded with shots, war machines, breath and magic: how many were destroyed afterwards.
# Characters = units whose own troop type is Character, hit as the named target (a character inside a unit is hit through the unit).
# Units matched to units.jsonl by order within the game (checked by name); a game that does not match is skipped and counted.
import json,glob,sys,re,collections
M=sys.argv[1]; WHO=sys.argv[2] if len(sys.argv)>2 else 'new'; T=('Shooting','WarMachineShot','SpellEffect','BreathWeapon')
res={k:collections.Counter() for k in ('char','other')}; skipped=0; games=0; cause=collections.Counter(); pts={k:collections.Counter() for k in ('char','other')}
for r in range(1,97):
    new='Mine' if r<=48 else 'Opponent'
    if WHO=='old': new='Opponent' if new=='Mine' else 'Mine'
    for d in glob.glob(f'{M}/r{r}/*/'):
        gs={}
        for f in glob.glob(d+'game-*.log.jsonl'):
            pair=f.split('/')[-1].split('-')[1]
            U=[json.loads(l) for g in glob.glob(f'{d}parts/{pair}-*/units.jsonl') for l in open(g)]
            B=None; hit=collections.defaultdict(lambda:[0,99])
            for l in open(f):
                a=json.loads(l)
                if a.get('kind')=='board': B=a['units']; continue
                if a.get('kind')!='action' or a['side']!=new or a['type'] not in T or not a.get('target_id'): continue
                m=re.search(r'(\d+) wound',a['summary'])
                if not m or int(m.group(1))==0: continue
                h=hit[a['target_id']]; h[0]+=int(m.group(1)); h[1]=min(h[1],a['turn'])
            if B is None or len(B)!=len(U) or any(b['lk']['cn']!=u['unit'] for b,u in zip(B,U)): skipped+=1; continue
            games+=1
            for b,u in zip(B,U):
                if b['id'] not in hit or b['s']==new: continue
                k='char' if b['lk']['tt']=='Character' else 'other'; w,t=hit[b['id']]
                c=res[k]; c['wounded']+=1; c['wounds']+=w; pts[k]['wounded']+=u['points']
                if u['gone']:
                    c['destroyed']+=1; pts[k]['destroyed']+=u['points']; cause[(k,u['goneCause'])]+=1
                    if u['goneRound'] is not None and u['goneRound']<=t+1: c['by next round']+=1
                elif (u['vpGivenUp'] or 0)>0: c['alive, VP given (half or fled)']+=1
print(f'side {WHO}: games read {games}, skipped (units did not match) {skipped}')
for k,name in (('char','characters hit as the target'),('other','other units')):
    c=res[k]; n=c['wounded'] or 1
    print(f"{name}: wounded {c['wounded']} ({c['wounded']/max(games,1):.2f} a game), wounds {c['wounds']}; destroyed by the end {c['destroyed']} ({100*c['destroyed']/n:.0f}%), by the next round {c['by next round']} ({100*c['by next round']/n:.0f}%); alive but VP given {c['alive, VP given (half or fled)']}; points wounded {pts[k]['wounded']}, destroyed {pts[k]['destroyed']}")
print('how the destroyed went:', ', '.join(f'{k[0]} {k[1]} {v}' for k,v in cause.most_common()))
