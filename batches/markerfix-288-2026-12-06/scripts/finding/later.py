import json, glob, re, os, collections, pickle
M='/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/mfmerge'; R=pickle.load(open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/R.pkl','rb'))
C=collections.Counter(); ex=collections.defaultdict(list); U=collections.defaultdict(lambda:[0,0])
OBJ=r"(Marker \d[^)]*?|[A-Za-z']+ baggage train|The special feature|Herdstone|The hill|[Tt]he [a-z ]*quarter)"
for r in range(1,97):
    A='Mine' if r<=48 else 'Opponent'
    for lg in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        m=re.match(r'game-(L\d+)-(\d+)-(\d+)\.log\.jsonl',os.path.basename(lg)); kk=(r,m.group(1),m.group(3)); job={}
        for l in open(lg):
            if '"JobSplit"' not in l: continue
            d=json.loads(l); s=d['summary']
            if d['phase']=='Strategy':
                mm=re.search(r'\d+\. ([^|]*?) \[TAKEN\]',s)
                if mm: job[(d['actor'],d['turn'])]=mm.group(1)
                continue
            if d['phase']!='Movement' or not s.startswith('MOVE SPLIT'): continue
            mm=re.match(r'MOVE SPLIT: (.*?) \[TAKEN\]: worth ([^ ]+) = (.*?) - risk',s)
            if not mm: continue
            x=R.get(kk,{}).get((d['side'],d['actor']))
            if not x: continue
            arm='A' if d['side']==A else 'B'
            cls=('dear' if x['Points']>=210 else 'cheap')+' '+('Core' if x['IsCore'] else 'character' if x['IsCharacter'] else 'not Core')
            body=mm.group(3); j=job.get((d['actor'],d['turn']),''); hold=j.startswith('hold or contest')
            C[(cls,arm,'moves')]+=1
            lm=re.search(r'later \+([\d.]+)[^(]*\(('+OBJ+r') in (\d+) more turn',body)
            nm=re.search(r'now \+([\d.]+)',body)
            if lm and not hold:
                C[(cls,arm,'objective-later pull, job not hold')]+=1; C[(cls,arm,'vp later')]+=float(lm.group(1))
                kind='baggage' if 'baggage' in lm.group(2) else 'marker' if 'Marker' in lm.group(2) else lm.group(2)[:20]
                C[('*',arm,'later: '+kind)]+=1
                U[(kk,d['side'],d['actor'])][0]+=1
                if len(ex[arm])<3: ex[arm].append((kk,d['actor'],d['turn'],j[:50],s[:330]))
            if lm and hold: C[(cls,arm,'objective-later, job hold')]+=1
            if nm and not hold: C[(cls,arm,'objective-now in the move, job not hold')]+=1
for k in sorted(set((k[0],k[2]) for k in C)): print(f"{k[0]:20s} {k[1]:42s} A {C[(k[0],'A',k[1])]:7.0f} B {C[(k[0],'B',k[1])]:7.0f}")
for a in ex: 
    for e in ex[a]: print(a,e)
pickle.dump(dict(U),open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/later.pkl','wb'))
