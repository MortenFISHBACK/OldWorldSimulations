import json, glob, re, os, collections, pickle
M='/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/mfmerge'
def kind(j):
    j=j.lower()
    for k in ('hold or contest','charge #','close in to charge','advance on','shoot','walk','move onto','move next to','screen','redirect','flee','stay','support','way out','reform','guard','back up'):
        if j.startswith(k) or k in j[:40]: return k
    return 'other:'+j[:25]
ALL={}
for r in range(1,97):
    for bd in glob.glob(f'{M}/r{r}/*/'):
        info={}
        for l in open(bd+'units.jsonl'):
            d=json.loads(l); info.setdefault(d['game'],[]).append(d)
        for lg in glob.glob(bd+'game-*.log.jsonl'):
            m=re.match(r'game-(L\d+)-(\d+)-(\d+)\.log\.jsonl',os.path.basename(lg))
            own={}; jobs=collections.defaultdict(dict); rows=collections.defaultdict(list); holds=collections.defaultdict(list); sc=None; chg=[]
            for l in open(lg):
                if '"kind":"frame"' in l: continue
                d=json.loads(l); k=d.get('kind')
                if k=='board': sc=d['sc']; continue
                if k=='objective':
                    holds[(d['side'],d['unit'])].append((d['turn'],d['turn_side'],d.get('index'),d['points'],d['objective'])); continue
                if k!='action': continue
                t=d['type']; s=d.get('summary') or ''
                if t=='Deployment': own[d['actor_id']]=(d['side'],d['actor'])
                if t=='JobSplit' and d['phase']=='Strategy':
                    mm=re.search(r'\d+\. ([^|]*?) \[TAKEN\]: worth ([+-]?[\d.]+)',s)
                    if mm: jobs[(d['side'],d['actor'])][d['turn']]=(kind(mm.group(1)),mm.group(1)[:80],float(mm.group(2)),d['side'])
                if t=='OpponentRule' and s.startswith(('HOLDERS BY POINTS','MARKER BY POINTS','NON-CORE BY POINTS')):
                    rows[(d['side'],d['actor'])].append((d['turn'],s[:200]))
                if t=='Charge' and 'declares a charge' in s: chg.append((d['turn'],d['side'],d['actor'],d['target'],d['actor_id'],d['target_id']))
            ALL[(r,m.group(1),m.group(3))]=dict(sc=sc,jobs=dict(jobs),rows=dict(rows),holds=dict(holds),chg=chg,own=own)
        # attach unit info by matching game order: units.jsonl has 'game' id; map via scenario+armies is hard; store whole
        ALL[(r,'units')]=info
pickle.dump(ALL,open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/ALL.pkl','wb'))
