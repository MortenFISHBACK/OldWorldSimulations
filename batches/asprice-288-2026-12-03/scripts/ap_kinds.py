import sys,json,glob,collections,re
M=sys.argv[1]; show='-v' in sys.argv
def kind(txt):
  t=txt.lower()
  if 'steps back' in t: return 'step back'
  if 'turns 90' in t or 'turn first' in t: return 'turn then move'
  if 'model by model' in t: return 'skirmisher model by model'
  if 'wheel' in t: return 'wheel'
  if 'marches' in t: return 'march straight'
  if re.search(r' moves [0-9.]+"',t): return 'move straight'
  return 'no move row found'
def cause(s):
  out=[]
  if 'march test failed' in s or 'no march' in s: out.append('no march / march test failed')
  if 'model by model' in s: out.append('skirmisher model by model')
  if 'with its wheel' in s: out.append('wheel cost over budget')
  if 'difficult terrain' in s: out.append('difficult terrain')
  if 'something in its way' in s: out.append('something in its way')
  if "board's notice" in s or 'notice' in s and not out: out.append("the board's notice")
  return out or ['unknown']
K=collections.Counter(); C=collections.Counter(); ex=collections.defaultdict(list); nw=collections.Counter()
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    rows=[json.loads(l) for l in open(f)]
    for i,d in enumerate(rows):
      s=d.get('summary') or ''
      if not s.startswith('NOT AS PRICED'): continue
      side='A' if d['side']==new else 'B'
      job=re.search(r'its (.*?) priced',s).group(1)
      why=next((p for p in rows[i+1:i+4] if (p.get('summary') or '').startswith('MOVE SHORT WHY')),None)
      aid=why['actor_id'] if why else None
      if why is None: nw[side]+=1
      txt=' | '.join(p['summary'] for p in rows[max(0,i-40):i] if aid and p.get('actor_id')==aid and p.get('turn')==d['turn'] and p['type'] not in ('OpponentRule','Computer','JobSplit'))
      k=kind(txt); K[(side,job,k)]+=1
      if show and len(ex[k])<2: ex[k].append(txt[:200])
      for c in cause(why['summary'] if why else ''): C[(side,c)]+=1
print('NOT AS PRICED by job and move kind (side A fix on, B off)')
for k in sorted({(j,m) for _,j,m in K}): print(f'{k[0]:7} {k[1]:28} A {K[("A",)+k]:5}  B {K[("B",)+k]:5}')
print('totals A',sum(v for k,v in K.items() if k[0]=='A'),'B',sum(v for k,v in K.items() if k[0]=='B'), 'no WHY row: ',dict(nw))
print('MOVE SHORT WHY causes (a row may name two)')
for c in sorted({c for _,c in C}): print(f'{c:30} A {C[("A",c)]:5}  B {C[("B",c)]:5}')
if show:
  for k,v in ex.items(): print(k,v)
