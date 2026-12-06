# HUNT and SET UP priced moves per kind (read off start spot v priced spot and facing, as the fix thread's hn.py), per side; how many NOT AS PRICED.
import json,glob,re,sys,math,collections
M=sys.argv[1]
spot_re=re.compile(r'priced spot \(([-0-9.]+), ([-0-9.]+)\) facing ([-0-9.]+)')
made=re.compile(r'^(.*?) (moves|marches|steps back|turns 90|stays|wheels)')
def nd(a): return (a+180)%360-180
pr=collections.Counter(); nm=collections.Counter()
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    pos={}; snap={}; phase=None; rows=[json.loads(l) for l in open(f)]
    for i,d in enumerate(rows):
      ph=(d.get('turn'),d.get('side'),d.get('phase'))
      if ph!=phase: phase=ph; snap=dict(pos)
      s=d.get('summary') or ''
      tag=None
      if d.get('type')=='Computer':
        if ': HUNT: ' in s: tag='HUNT'
        elif ': SET UP: ' in s or s.startswith('SET UP') or ' SET UP: ' in s: tag='SET UP'
      m=spot_re.search(s) if tag else None
      if m:
        side='A' if d.get('side')==new else 'B'
        sx,sy,sf=map(float,m.groups()); mm=made.match(s); unit=mm.group(1) if mm else s.split(':')[0].rsplit(' ',2)[0]
        start=snap.get(unit)
        if 'model by model' in s: kind='skirmisher'
        elif start is None: kind='start not found'
        else:
          x,y,fc=start; a=math.radians(fc); dx,dy=sx-x,sy-y
          ahead=dx*math.cos(a)+dy*math.sin(a); sd=-dx*math.sin(a)+dy*math.cos(a); t=nd(sf-fc)
          if math.hypot(dx,dy)<0.3 and abs(t)<5: kind='stays'
          elif ahead<-0.3 and abs(t)<20: kind='step back'
          elif ahead<-0.3: kind='behind, facing changed'
          elif abs(abs(t)-90)<15 and abs(sd)>abs(ahead): kind='turn then move to a side'
          elif abs(t)<5: kind='straight ahead'
          else: kind='wheel'
        k=(side,tag,kind); pr[k]+=1
        sp='(%s, %s)'%m.groups()[:2]
        for d2 in rows[i+1:i+10]:
          s2=d2.get('summary') or ''
          if s2.startswith('NOT AS PRICED') and sp in s2 and f'its {tag} priced' in s2: nm[k]+=1; break
      a=d.get('actor')
      if a and d.get('to') and d['to'][0] is not None: pos[a]=tuple(d['to'])
      elif a and d.get('from') and d['from'][0] is not None and a not in pos: pos[a]=tuple(d['from'])
print(f"{'job':7} {'move as priced':26} {'A priced':>8} {'A not made':>10} {'B priced':>8} {'B not made':>10}")
for k in sorted({k[1:] for k in pr}, key=lambda k:(k[0],-(pr[('A',)+k]+pr[('B',)+k]))):
  print(f"{k[0]:7} {k[1]:26} {pr[('A',)+k]:8} {nm[('A',)+k]:10} {pr[('B',)+k]:8} {nm[('B',)+k]:10}")
for sd in 'AB': print(sd,'priced',sum(v for k,v in pr.items() if k[0]==sd),'not made',sum(v for k,v in nm.items() if k[0]==sd))
