# Thinking time a game round per side (own turn + reactions), single waits, and the new opponent's time by decision kind.
import json,glob,sys,collections,re,statistics as st
M=sys.argv[1]; rounds={'A':collections.Counter(),'B':collections.Counter()}; single={'A':[],'B':[]}; kind=collections.Counter(); kn=collections.Counter(); longest={}
for r in range(1,97):
    new='Mine' if r<=48 else 'Opponent'
    for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        g=f.split('/')[-1]
        for l in open(f):
            if 'THINKING TIME' not in l: continue
            d=json.loads(l)
            if d.get('type')!='ThinkingTime': continue
            m=re.match(r'THINKING TIME: ([\d.]+) s: (.*)',d['summary'])
            if not m: continue
            s=float(m.group(1)); side='A' if d['side']==new else 'B'
            rounds[side][(r,g,d['turn'])]+=s
            single[side].append(s)
            if s>longest.get(side,(0,))[0]: longest[side]=(s,r,g,d['turn'],d['phase'],m.group(2))
            if side=='A': k=m.group(2).split(' | ')[0].split(' (')[0].split(':')[0]; kind[k]+=s; kn[k]+=1
for side,name in (('A','new opponent'),('B','Baseline')):
    v=list(rounds[side].values()); w=single[side]
    print(f"side {side} ({name}): game rounds {len(v)}, average {st.mean(v):.1f} s, median {st.median(v):.1f} s, slowest {max(v):.1f} s, over 5 s {sum(x>5 for x in v)}, over 15 s {sum(x>15 for x in v)}, over 30 s {sum(x>30 for x in v)}")
    print(f"   single waits: {len(w)} rows, over 5 s {sum(x>5 for x in w)}, longest {max(w):.1f} s at {longest[side][1:]}")
print('new opponent, by decision kind:')
for k,s in kind.most_common(14): print(f"  {k:22s} {kn[k]:7d} rows {s:9.0f} s {s/kn[k]:6.2f} s a row")
