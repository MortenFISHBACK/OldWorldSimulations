"""Rows per side (A = on) for the given tags, CHANGED counts; NOT AS PRICED; VP by kind (ended games); thinking time per computer turn.
usage: rows.py <merge dir> "TAG1" ["TAG2" ...]"""
import json,glob,csv,sys,re,collections,statistics as st
M=sys.argv[1]; TAGS=sys.argv[2:]; c=collections.Counter(); vp=collections.Counter(); tt=collections.defaultdict(list); n=0; ex=collections.defaultdict(list)
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'; ended=set()
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']!='yes': continue
      n+=1; ended.add(row['pair']); a,b=('mine','opponent') if new=='Mine' else ('opponent','mine')
      for k in ('kills','objectives','leaders'): vp[('A',k)]+=int(row[f'vp_{k}_{a}']); vp[('B',k)]+=int(row[f'vp_{k}_{b}'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    if not any(f'game-{p}-' in f for p in ended): continue
    turn=collections.Counter()
    for l in open(f):
      d=json.loads(l)
      if d.get('kind')!='action': continue
      s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      for t in TAGS:
        if d.get('type')=='OpponentRule' and s.startswith(t):
          c[(side,t,'rows')]+=1
          if '| CHANGED' in s:
            c[(side,t,'CHANGED')]+=1
            if len(ex[t])<3: ex[t].append(s[:350])
      if s.startswith('NOT AS PRICED'): c[(side,'NOT AS PRICED')]+=1
      if d.get('type')=='ThinkingTime':
        m=re.match(r'THINKING TIME: ([0-9.]+) s',s)
        if m: turn[(side,d.get('turn'))]+=float(m.group(1))
    for (sd,t),v in turn.items(): tt[sd].append(v)
print('games (ended)',n)
for k in sorted(c): print(k,c[k])
for k in ('kills','objectives','leaders'): print(k,round(vp[('A',k)]/n),round(vp[('B',k)]/n),round((vp[('A',k)]-vp[('B',k)])/n))
for s in 'AB':
  v=sorted(tt[s]); print(s,'thinking s per computer turn: median',round(st.median(v),2),'90th',round(v[int(.9*len(v))],2))
for t in ex:
  for e in ex[t]: print('EX',e)
