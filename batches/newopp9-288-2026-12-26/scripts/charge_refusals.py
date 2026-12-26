"""Charge refusals of side A by kind. Usage: python3 -I charge_refusals.py <merge dir>"""
import glob,json,re,collections,sys
M=sys.argv[1]; c=collections.Counter(); ex={}
K=[('Stomp Attacks from several models','Stomp Attacks from several models'),('Stomp Attacks','Stomp Attacks (other)'),('item re-roll pool','an item re-roll pool'),
   ('does not answer: a unit choice','a unit choice the read does not answer'),('hits the read does not hold','hits the read does not hold'),
   ('no fight found','no fight found after the charge'),('no charge makes contact','no charge makes contact'),('Tree Whack','Tree Whack'),('game refused','the game refused the read'),
   ('a die rolled','a die rolled during the read')]
for r in range(1,97):
  A='Mine' if r<=48 else 'Opponent'
  for g in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    for l in open(g):
      if 'could not read the charge' not in l: continue
      x=json.loads(l)
      if x.get('side')!=A or x.get('type')!='Computer': continue
      s=x['summary']; k=next((n for key,n in K if key in s),'other')
      c[k]+=1; ex.setdefault(k,s[:260])
for k,v in c.most_common(): print(f'{v:5d}  {k}')
print(); [print(k,'|',v) for k,v in ex.items() if k in('other','hits the read does not hold')]
