"""MOVE KINDS rows per side (A = on), CHANGED/SAME, by job and kind; NOT AS PRICED per side; VP by kind; thinking time per computer turn per side."""
import json,glob,csv,sys,re,collections,statistics as st
M=sys.argv[1]; rows=collections.Counter(); kinds=collections.Counter(); nap=collections.Counter(); vp=collections.Counter(); tt=collections.defaultdict(list); ex=[]
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      a,b=('mine','opponent') if new=='Mine' else ('opponent','mine')
      for k in ('kills','objectives','leaders'): vp[('A',k)]+=int(row[f'vp_{k}_{a}']); vp[('B',k)]+=int(row[f'vp_{k}_{b}'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    turn=collections.Counter()
    for l in open(f):
      d=json.loads(l); s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      if s.startswith('MOVE KINDS'):
        rows[(side,'CHANGED' if 'CHANGED' in s else 'SAME' if 'SAME' in s else 'count only')]+=1
        k=re.search(r'(turn about|turns about|step(?:s)? sideways|reform|redress|pivot|90.degree wheel|wheel)',s,re.I); kinds[(side,k.group(1).lower() if k else 'other')]+=1
        if len(ex)<4: ex.append(s[:220])
      if s.startswith('NOT AS PRICED'): nap[side]+=1
      if d.get('type')=='ThinkingTime':
        m=re.match(r'THINKING TIME: ([0-9.]+) s',s)
        if m: turn[(side,d.get('turn'))]+=float(m.group(1))
    for (side,t),v in turn.items(): tt[side].append(v)
print('MOVE KINDS rows:',dict(rows)); print('by kind:',dict(kinds))
print('NOT AS PRICED: A',nap['A'],'B',nap['B'])
for k in ('kills','objectives','leaders'): print(k,round(vp[('A',k)]/288),round(vp[('B',k)]/288),round((vp[('A',k)]-vp[('B',k)])/288))
for s in 'AB':
  v=sorted(tt[s]); print(s,'thinking s per computer turn: median',round(st.median(v),2),'90th',round(v[int(.9*len(v))],2),'max',round(v[-1],2),'turns',len(v))
for e in ex: print('EX',e)
