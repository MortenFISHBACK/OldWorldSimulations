import pickle, collections
ALL=pickle.load(open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/ALL.pkl','rb'))
C=collections.Counter(); S=collections.Counter()
for kk,g in ALL.items():
    if len(kk)!=3: continue
    A='Mine' if kk[0]<=48 else 'Opponent'
    for (s,u),H in g['holds'].items():
        for t,ts,idx,pts,ob in H:
            arm='A' if s==A else 'B'
            C[(ob,idx is not None,arm,'n')]+=1; C[(ob,idx is not None,arm,'pts')]+=pts
            S[(g['sc'],ob,arm)]+=pts
for k in sorted(set(k[:2] for k in C)): print(k,'A',C[k+('A','n')],C[k+('A','pts')],'B',C[k+('B','n')],C[k+('B','pts')], 'diff/game %.1f'%((C[k+('A','pts')]-C[k+('B','pts')])/288))
for k in sorted(set(k[:2] for k in S)): print(k,S[k+('A',)],S[k+('B',)],S[k+('A',)]-S[k+('B',)])
