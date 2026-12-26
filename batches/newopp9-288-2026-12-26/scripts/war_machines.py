# war_machines.py <merge dir>: war machines' shots, per kind and side (new opponent / old), counting only turns the machine was on the
# table and had a target to shoot at. A turn has no target when its only "shot not taken" reasons are: no target in range, no line of
# sight, only targets in combat, it is in combat itself, or it flees. Morten's yardstick: an effective machine fires ~70% of its turns, 4-5 a game.
import sqlite3,glob,json,re,sys,collections,os
M=sys.argv[1]
NOTARGET=('NO TARGET IN RANGE','NO LINE OF SIGHT','ONLY IN COMBAT','IN COMBAT','FLEEING')
agg=collections.defaultdict(lambda: collections.Counter())
for part in sorted(glob.glob(f'{M}/r*/*/parts/*/records.db')):
    r=int(re.search(r'/r(\d+)/',part).group(1)); new='Mine' if r<=48 else 'Opponent'
    pair=os.path.basename(os.path.dirname(part)).split('-')[0]
    logs=glob.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(part))),f'game-{pair}-*.log.jsonl'))
    if not logs: continue
    c=sqlite3.connect(part)
    rec=c.execute('select Id,EndedInRound from GameRecords').fetchone()
    if not rec or rec[1] is None: continue
    units=c.execute("select Side,BoardName,RoundsOnTable from GameRecordUnits where GameRecordId=? and TroopType='War Machines'",(rec[0],)).fetchall()
    if not units: continue
    fired=collections.defaultdict(set); nt=collections.defaultdict(lambda: collections.defaultdict(set))
    for l in open(logs[0]):
        if '"WarMachineShot"' not in l and '"ShotNotTaken"' not in l and '"type":"Shooting"' not in l: continue
        j=json.loads(l)
        if j.get('phase')!='Shooting': continue
        if j['type'] in ('WarMachineShot','Shooting') and j.get('actor'): fired[(j['side'],j['actor'])].add(j['turn'])
        elif j['type']=='ShotNotTaken':
            m=re.match(r'SHOT NOT TAKEN: ([A-Z ,]+): (.+?): ',j['summary'] or '')
            if m: nt[(j['side'],m.group(2))][j['turn']].add(m.group(1))
    for side,name,rounds in units:
        s='Mine' if side==0 else 'Opponent'; who='new' if s==new else 'old'
        kind=re.sub(r' \d+$','',name); k=(kind,who)
        alive=min(rounds or 0, rec[1]); f=len(fired[(s,name)])
        nott=sum(1 for t,rs in nt[(s,name)].items() if t not in fired[(s,name)] and all(x in NOTARGET for x in rs))
        a=agg[k]; a['machines']+=1; a['turns alive']+=alive; a['no target']+=nott; a['fired']+=f
        for t,rs in nt[(s,name)].items():
            if t not in fired[(s,name)]:
                for x in rs:
                    if x not in NOTARGET: a['not fired: '+x]+=1
def show(title,keys):
    a=sum((agg[k] for k in keys),collections.Counter()); w=a['turns alive']-a['no target']
    if not a['machines']: return
    other=', '.join(f"{x[11:].lower()} {n}" for x,n in sorted(a.items()) if x.startswith('not fired: '))
    print(f"{title:32} machines {a['machines']:4}  shots a game {a['fired']/a['machines']:4.1f}  turns on table {a['turns alive']/a['machines']:3.1f}, with a target {w/a['machines']:3.1f}, "
          f"fired {a['fired']/max(w,1):4.0%} of those  | not fired with a target: {other}")
for who in ('new','old'):
    print(f'== {who} opponent'); show('ALL',[k for k in agg if k[1]==who])
    for k in sorted({k[0] for k in agg if k[1]==who}, key=lambda x:-agg[(x,who)]['machines']):
        if agg[(k,who)]['machines']>=6: show(k,[(k,who)])
