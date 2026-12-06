"""ESCAPE BOTH WAYS rows per side (A = on) and CHANGED (hold->flee / flee->hold read from the row), the choice made after a CHANGED row; VP by kind; thinking time; pairs that differ."""
import json,glob,csv,sys,re,collections,statistics as st
M=sys.argv[1]; c=collections.Counter(); vp=collections.Counter(); tt=collections.defaultdict(list); n=0; ex=[]
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']!='yes': continue
      n+=1; a,b=('mine','opponent') if new=='Mine' else ('opponent','mine')
      for k in ('kills','objectives','leaders'): vp[('A',k)]+=int(row[f'vp_{k}_{a}']); vp[('B',k)]+=int(row[f'vp_{k}_{b}'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    turn=collections.Counter(); rows=[json.loads(l) for l in open(f)]
    for i,d in enumerate(rows):
      s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      if s.startswith('ESCAPE BOTH WAYS'):
        c[(side,'rows')]+=1
        if '| CHANGED' in s:
          c[(side,'CHANGED')]+=1
          if len(ex)<6: ex.append(s[:400])
          m=re.search(r'\| CHANGED: .*?instead of (\w+)',s); c[(side,'instead of '+(m.group(1) if m else '?'))]+=1
      if d.get('type')=='ThinkingTime':
        m=re.match(r'THINKING TIME: ([0-9.]+) s',s)
        if m: turn[(side,d.get('turn'))]+=float(m.group(1))
    for (sd,t),v in turn.items(): tt[sd].append(v)
for k in sorted(c): print(k,c[k])
for k in ('kills','objectives','leaders'): print(k,round(vp[('A',k)]/n),round(vp[('B',k)]/n),round((vp[('A',k)]-vp[('B',k)])/n))
for s in 'AB':
  v=sorted(tt[s]); print(s,'thinking s per computer turn: median',round(st.median(v),2),'90th',round(v[int(.9*len(v))],2))
for e in ex: print('EX',e)
