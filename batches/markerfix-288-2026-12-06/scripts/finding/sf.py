import pickle, collections, re, glob, sqlite3, json
ALL=pickle.load(open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/ALL.pkl','rb'))
# SF control lines per game side
SF={}
for r in range(1,97):
    for db in glob.glob(f'/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/mfmerge/r{r}/*/parts/*/records.db'):
        import os
        pair,seed=os.path.basename(os.path.dirname(db)).split('-')
        for (j,) in sqlite3.connect(db).execute('select VictoryPointLinesJson from GameRecords'):
            for x in json.loads(j):
                if x['Reason'].startswith('Special Features'): SF[(r,pair,seed,x['Side'])]=x['Points']
                if x['Reason'].startswith('Domination'): SF[(r,pair,seed,x['Side'],'dom')]=SF.get((r,pair,seed,x['Side'],'dom'),0)+x['Points']
C=collections.Counter()
for kk,g in ALL.items():
    if len(kk)!=3: continue
    A='Mine' if kk[0]<=48 else 'Opponent'
    has=any('special feature' in j[1].lower() or 'Herdstone' in j[1] for J in g['jobs'].values() for j in J.values())
    for s in ('Mine','Opponent'):
        arm='A' if s==A else 'B'
        for T in (4,5,6):
            n=sum(1 for (sd,u),J in g['jobs'].items() if sd==s and T in J and J[T][0]=='hold or contest' and ('special feature' in J[T][1] or 'Herdstone' in J[T][1]))
            C[(arm,T,min(n,3))]+=1
        n6=sum(1 for (sd,u),J in g['jobs'].items() if sd==s and 6 in J and J[6][0]=='hold or contest' and ('special feature' in J[6][1] or 'Herdstone' in J[6][1]))
        got=SF.get(kk+(s,),0)
        C[(arm,'ctrl',min(n6,2),'won' if got else 'not')]+=1
        nh=sum(1 for (sd,u),J in g['jobs'].items() if sd==s and 6 in J and J[6][0]=='hold or contest')
        C[(arm,'T6 hold jobs')]+=nh; C[(arm,'T6 units with a job')]+=sum(1 for (sd,u),J in g['jobs'].items() if sd==s and 6 in J)
        C[(arm,'T5 hold jobs')]+=sum(1 for (sd,u),J in g['jobs'].items() if sd==s and 5 in J and J[5][0]=='hold or contest'); C[(arm,'T5 units with a job')]+=sum(1 for (sd,u),J in g['jobs'].items() if sd==s and 5 in J)
for k in sorted(C,key=str): print(k,C[k])
