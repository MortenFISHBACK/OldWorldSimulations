"""Per side (A = on), ended games only: 'no charge in its list that its figures can price' lines, charges made (Charge actions),
WAY AS THE LIST lines in the charge candidates, and the OpponentRule rows. usage: waylist.py <merge dir>"""
import json,glob,csv,sys,collections
M=sys.argv[1]; c=collections.Counter(); n=0
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'; ended=set()
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']=='yes': n+=1; ended.add(row['pair'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    if not any(f'game-{p}-' in f for p in ended): continue
    for l in open(f):
      d=json.loads(l)
      if d.get('kind')!='action': continue
      s=d.get('summary') or ''; side='A' if d.get('side')==new else 'B'
      if 'no charge in its list that its figures can price' in s: c[(side,'no charge it can price')]+=1
      if d.get('type')=='Charge': c[(side,'charges')]+=1
      if d.get('type')=='OpponentRule' and s.startswith('WAY AS THE LIST'): c[(side,'rows')]+=1
      elif 'WAY AS THE LIST:' in s: c[(side,'way lines')]+=1
print('games (ended)',n)
for k in sorted(c): print(k,c[k],'a game %.2f'%(c[k]/n))
