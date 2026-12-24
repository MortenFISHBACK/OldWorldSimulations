from load import *
C=collections.Counter(); ex=collections.defaultdict(list); N=0
notread=collections.Counter()
for g in games():
    if g['ended']!='yes': continue
    N+=1
    f=g['dir']+'/game-%s-%s-%s.log.jsonl'%(g['pair'],g['scenario'],g['seed'])
    for l in open(f):
        if '"Computer"' not in l: continue
        d=json.loads(l)
        if d['type']!='Computer' or d['side']!=g['new'] or d['phase']!='Movement': continue
        s=d['summary']
        if 'worked out on the game' not in s:
            if 'waits: the dearer' in s: C['waits: dearer units move first']+=1
            continue
        if ' charges ' in s.split(':')[0] or ' holds' in s.split(':')[0] or ' flees' in s.split(':')[0]: continue
        C['moves by calc']+=1
        head=s.split(':')[0]
        act='stays' if 'stays where' in head else 'marches' if 'march' in head else 'moves'
        C['act:'+act]+=1
        why='tie-break' if '(tie-break' in s else 'most VP' if '(the most VP' in s else 'other'
        C['why:'+why]+=1; C[act+'/'+why]+=1
        if why=='other' and len(ex['o'])<5: ex['o'].append(s[:500])
        m=re.search(r'tie-break: ([^;]+);',s)
        if m: C['tb:'+m.group(1)]+=1
        m=re.search(r'(\d+) spot\(s\) with his charge not read in time left out',s)
        if m: C['left-out lines']+=1; C['left-out spots']+=int(m.group(1))
        m=re.search(r'(\d+) spots? read',s)
        if m: C['spots read']+=int(m.group(1))
        if "charge there wins him" in s: C['picked spot where his charge wins him']+=1
        if '+' in s and 'VP by the objectives this turn' in s: C['objective VP this turn in pick']+=1
        m=re.search(r'not read: ([^)]*)\)',s)
        if m:
            for p in m.group(1).split(', '): notread[p[:60]]+=1
print(N)
for k,v in sorted(C.items()): print('%-45s %7d %6.1f'%(k,v,v/N))
print(notread.most_common(12))
for e in ex['o']: print(e)
