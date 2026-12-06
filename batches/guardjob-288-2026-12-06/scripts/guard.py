"""Guard job counts per side (A = guard job on): GUARD JOB rows (CHANGED), move lines, units taking it, trains destroyed,
NOT AS PRICED on a GUARD JOB, trains lost with/without the owner's guard row in the two turns before; VP by kind; thinking time."""
import json,glob,csv,sys,re,collections,statistics as st
M=sys.argv[1]; c=collections.Counter(); vp=collections.Counter(); tt=collections.defaultdict(list); n=0
units=collections.Counter(); kept=collections.defaultdict(list); ex=[]
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']!='yes': continue
      n+=1; a,b=('mine','opponent') if new=='Mine' else ('opponent','mine')
      for k in ('kills','objectives','leaders'): vp[('A',k)]+=int(row[f'vp_{k}_{a}']); vp[('B',k)]+=int(row[f'vp_{k}_{b}'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    turn=collections.Counter(); guardturns=collections.defaultdict(set); lost=[]
    for l in open(f):
      d=json.loads(l)
      if d.get('kind')=='objective':
        if d.get('objective')=='BaggageTrainDestroyed':
          dest='A' if d['side']==new else 'B'; owner='B' if dest=='A' else 'A'
          c[(dest,'trains destroyed (by this side)')]+=1; lost.append((owner,d['turn']))
        continue
      s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      if d.get('type')=='OpponentRule' and s.startswith('GUARD JOB'):
        c[(side,'GUARD JOB rows')]+=1; guardturns[side].add(d.get('turn'))
        if '| CHANGED' in s: c[(side,'GUARD JOB CHANGED')]+=1
        units[(side,d.get('actor'))]+=1
        m=re.search(r'~([0-9.]+) VP kept',s); kept[side].append(float(m.group(1))) if m else None
        if len(ex)<4: ex.append(s[:300])
      elif d.get('type')=='Computer' and 'GUARD JOB:' in s and not s.startswith('NOT AS PRICED'): c[(side,'GUARD JOB move lines')]+=1
      if s.startswith('NOT AS PRICED'):
        c[(side,'NOT AS PRICED')]+=1
        if 'GUARD JOB' in s: c[(side,'NOT AS PRICED on a GUARD JOB')]+=1
      if d.get('type')=='ThinkingTime':
        m=re.match(r'THINKING TIME: ([0-9.]+) s',s)
        if m: turn[(side,d.get('turn'))]+=float(m.group(1))
    for owner,t in lost:
      g=any(x in guardturns[owner] for x in (t-2,t-1,t))
      c[(owner,'own train lost, owner had a GUARD JOB row in that or the 2 turns before' if g else 'own train lost, no GUARD JOB row by owner in that or the 2 turns before')]+=1
    for (sd,t),v in turn.items(): tt[sd].append(v)
print('games',n)
for k in sorted(c): print(k,c[k])
for k in ('kills','objectives','leaders'): print(k,round(vp[('A',k)]/n),round(vp[('B',k)]/n),round((vp[('A',k)]-vp[('B',k)])/n))
for s in 'AB':
  v=sorted(tt[s]); print(s,'thinking s per computer turn: median',round(st.median(v),2),'90th',round(v[int(.9*len(v))],2))
  if kept[s]: print(s,'VP kept off per guard row: median',st.median(kept[s]))
print('distinct unit names on guard job: A',len([u for (s,u) in units if s=='A']),'B',len([u for (s,u) in units if s=='B']))
for (s,u),k in units.most_common(12): print('unit',s,u,k)
for e in ex: print('EX',e)
