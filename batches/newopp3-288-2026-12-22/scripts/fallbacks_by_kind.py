"""Side A (new opponent) fallbacks by kind, with charge refusal reasons. Usage: python3 -I fallbacks_by_kind.py <merge dir>"""
import glob,json,re,collections,sys
M=sys.argv[1]; c=collections.Counter(); why=collections.defaultdict(collections.Counter)
WM=re.compile(r'cannon|catapult|thrower|bolt|mortar|organ|rocket|lantern|engine|breath|abomination|wheel|warp|doom|skull|screaming|hellblaster|helstorm|war machine',re.I)
for r in range(1,97):
  A='Mine' if r<=48 else 'Opponent'
  for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    for l in open(g):
      x=json.loads(l)
      if x.get('kind')!='action' or x.get('side')!=A: continue
      s=x['summary'] or ''; p=x['phase']
      if x['type']=='Charge' and 'declares a charge' in s: c['charges declared']+=1
      if x['type']!='Computer': continue
      if "worked out on the game's rules" in s: c['move by the calculation']+=1
      if 'could not read its moves' in s: c['move: could not read']+=1
      if 'does not charge' in s:
        if 'could not read the charge' in s:
          c['charge: could not read']+=1; t=s.split('could not read the charge on',1)[-1]
          w=t.split(' — ')[-1] if ' — ' in t else t.split('(',1)[-1]
          why['charge: could not read'][re.sub(r'#?\d+','N',w)[:70]]+=1
        elif 'cannot reach' in s: c['charge: said as failed (cannot reach)']+=1
      if 'not by the calculation' in s:
        w=s.split('not by the calculation:')[-1].strip()
        if p=='Shooting': k='shot/war machine'
        elif p=='Movement' and 'cast' not in s and re.search(r'holding|Fire & Flee|redirect|forced flee|Counter Charge|charged by| holds| flees|stand and shoot',w+s,re.I): k='reaction'
        else: k='spell'
        c[k+': not by the calculation']+=1; why[k][re.sub(r'#?\d+','N',w)[:70]]+=1
      elif 'the calculation could not read' in s and p=='Shooting':
        c[('war machine/breath' if WM.search(s.split('could not read')[-1][:80]) else 'shot')+': could not read']+=1
for k,v in sorted(c.items()): print(f'{v:6d}  {k}')
for k,cc in why.items():
  print('==',k); [print(f'   {v:5d} {w}') for w,v in cc.most_common(12)]
