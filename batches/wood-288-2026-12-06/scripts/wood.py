"""Per side (A = spots count the wood on): SPOTS COUNT THE WOOD rows (CHANGED); NOT AS PRICED, and those whose next MOVE SHORT WHY row names difficult terrain;
JOB MOVE AGAIN rows and how many of those units still end NOT AS PRICED that turn (and of those, terrain); VP by kind; thinking time per computer turn."""
import json,glob,csv,sys,re,collections,statistics as st
M=sys.argv[1]; c=collections.Counter(); vp=collections.Counter(); tt=collections.defaultdict(list); n=0
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']!='yes': continue
      n+=1; a,b=('mine','opponent') if new=='Mine' else ('opponent','mine')
      for k in ('kills','objectives','leaders'): vp[('A',k)]+=int(row[f'vp_{k}_{a}']); vp[('B',k)]+=int(row[f'vp_{k}_{b}'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    rows=[json.loads(l) for l in open(f)]; again=set(); turn=collections.Counter()
    for i,d in enumerate(rows):
      s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      if s.startswith('SPOTS COUNT THE WOOD'): c[(side,'wood')]+=1; c[(side,'wood CHANGED')]+=('| CHANGED' in s)
      if s.startswith('JOB MOVE AGAIN'): c[(side,'again')]+=1; again.add((d.get('actor'),d.get('turn')))
      if s.startswith('NOT AS PRICED'):
        c[(side,'nap')]+=1
        why=next((p for p in rows[i+1:i+4] if (p.get('summary') or '').startswith('MOVE SHORT WHY')),None)
        terr=bool(why and 'difficult terrain' in why['summary'])
        c[(side,'nap terrain')]+=terr
        nm=re.match(r'NOT AS PRICED: (.*?) ended',s)
        if nm and (nm.group(1),d.get('turn')) in again: c[(side,'again still short')]+=1; c[(side,'again still short terrain')]+=terr
      if d.get('type')=='ThinkingTime':
        m=re.match(r'THINKING TIME: ([0-9.]+) s',s)
        if m: turn[(side,d.get('turn'))]+=float(m.group(1))
    for (sd,t),v in turn.items(): tt[sd].append(v)
for k in ('wood','wood CHANGED','nap','nap terrain','again','again still short','again still short terrain'): print(f'{k:28} A {c[("A",k)]:5}  B {c[("B",k)]:5}')
for k in ('kills','objectives','leaders'): print(k,round(vp[('A',k)]/n),round(vp[('B',k)]/n),round((vp[('A',k)]-vp[('B',k)])/n))
for s in 'AB':
  v=sorted(tt[s]); print(s,'thinking s per computer turn: median',round(st.median(v),2),'90th',round(v[int(.9*len(v))],2))
