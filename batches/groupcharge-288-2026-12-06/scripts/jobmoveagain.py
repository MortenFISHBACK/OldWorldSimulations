"""JOB MOVE AGAIN rows per side (A = on), what each chose instead (its HUNT to / its SET UP to / the old list's move / it stays), per job priced;
NOT AS PRICED per side (and for side A after a JOB MOVE AGAIN row for the same unit in the same turn); VP by kind; thinking time per computer turn."""
import json,glob,csv,sys,re,collections,statistics as st
M=sys.argv[1]; c=collections.Counter(); nap=collections.Counter(); vp=collections.Counter(); tt=collections.defaultdict(list); per=collections.Counter(); n=0
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']!='yes': continue
      n+=1; a,b=('mine','opponent') if new=='Mine' else ('opponent','mine')
      for k in ('kills','objectives','leaders'): vp[('A',k)]+=int(row[f'vp_{k}_{a}']); vp[('B',k)]+=int(row[f'vp_{k}_{b}'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    turn=collections.Counter(); again={}; g=0
    for l in open(f):
      d=json.loads(l); s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      if s.startswith('JOB MOVE AGAIN'):
        g+=1; job=re.search(r'spot its (HUNT|SET UP) priced',s); job=job.group(1) if job else '?'
        ch=re.search(r'decides again: (.*?) \|',s); ch=ch.group(1) if ch else '?'
        k='its HUNT to' if ch.startswith('its HUNT to') else 'its SET UP to' if ch.startswith('its SET UP to') else ch
        c[(side,job,k)]+=1; again[(d.get('actor'),d.get('turn'))]=1
      if s.startswith('NOT AS PRICED'):
        nap[side]+=1
        nm=re.match(r'NOT AS PRICED: (.*?) ended',s)
        if nm and (nm.group(1),d.get('turn')) in again: nap[(side,'after again')]+=1
      if d.get('type')=='ThinkingTime':
        m=re.match(r'THINKING TIME: ([0-9.]+) s',s)
        if m: turn[(side,d.get('turn'))]+=float(m.group(1))
    per[g]+=1
    for (sd,t),v in turn.items(): tt[sd].append(v)
print('JOB MOVE AGAIN rows by side, job priced, chose instead:')
for k in sorted(c): print(' ',k,c[k])
print('rows a game (games with N rows):',dict(sorted(per.items())))
print('NOT AS PRICED: A',nap['A'],'B',nap['B'],'| A after a JOB MOVE AGAIN of that unit that turn',nap[('A','after again')])
for k in ('kills','objectives','leaders'): print(k,round(vp[('A',k)]/n),round(vp[('B',k)]/n),round((vp[('A',k)]-vp[('B',k)])/n))
for s in 'AB':
  v=sorted(tt[s]); print(s,'thinking s per computer turn: median',round(st.median(v),2),'90th',round(v[int(.9*len(v))],2),'turns',len(v))
