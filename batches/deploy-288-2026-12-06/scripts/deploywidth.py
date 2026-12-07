"""Fighters' deployment width and lords starting with fighters, per side (A = deploy-together on).
Fighters = non-character units whose purposes (units.jsonl) include Hammer or Fast Hammer. Lords = characters that are not wizards.
Positions = the log's Deployment rows (unit centres). Width = widest gap across the table between the outermost fighters' centres.
A lord 'starts with the fighters' when it deploys joined to a fighter, or its centre is within 6" of a fighter's centre.
Units are matched from the log's board names to units.jsonl by the longest base name (without brackets or a trailing Mob) that starts the board name."""
import json,glob,sys,collections,statistics as st,math,re
def base(n): return re.sub(r' Mob$','',re.sub(r' \(.*?\)','',n)).strip()
M=sys.argv[1]; UN=collections.Counter(); W=collections.defaultdict(list); L=collections.Counter(); G=collections.Counter(); unmatched=collections.Counter()
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'
  for bd in glob.glob(f'{M}/r{r}/*/'):
    units=[json.loads(l) for l in open(bd+'units.jsonl')]
    games=collections.defaultdict(list)
    for u in units: games[u['game']].append(u)
    for f in glob.glob(bd+'game-*.log.jsonl'):
      dep=[]
      for l in open(f):
        d=json.loads(l)
        if d.get('kind')=='action' and d.get('type')=='Deployment' and d.get('to') and d['to'][0] is not None: dep.append((d['side'],d['actor'],d['to'][0],d['to'][1]))
      def score(us): names={(u['side'],base(u['unit'])) for u in us}; return sum(any(a.startswith(n) for (s2,n) in names if s2==s) for (s,a,x,y) in dep)
      g=max(games.values(),key=score)
      for side in ('Mine','Opponent'):
        sd='A' if side==new else 'B'; us=[u for u in g if u['side']==side]
        def info(name):
          c=[u for u in us if name.startswith(base(u['unit']))]
          return max(c,key=lambda u:len(base(u['unit']))) if c else None
        fighters=[]; lordsep=[]
        for (s,a,x,y) in dep:
          if s!=side: continue
          u=info(a)
          if not u: unmatched[sd]+=1; UN[a]+=1; continue
          p=(u.get('purposes') or '').split('; ')
          if not u['isCharacter'] and ('Hammer' in p or 'Fast Hammer' in p): fighters.append((x,y,base(u['unit'])))
          elif u['isCharacter'] and 'Wizard' not in p: lordsep.append((x,y))
        if len(fighters)>=2: W[sd].append(max(x for x,y,n in fighters)-min(x for x,y,n in fighters))
        fnames={n for x,y,n in fighters}
        lords=[u for u in us if u['isCharacter'] and 'Wizard' not in (u.get('purposes') or '')]
        if not lords or not fighters: continue
        joined=sum(1 for u in lords if u.get('joinedTo') and any(n.startswith(base(u['joinedTo'])) or base(u['joinedTo']).startswith(n) for n in fnames))
        near=sum(1 for (x,y) in lordsep if any(math.hypot(x-fx,y-fy)<=6 for fx,fy,n in fighters))
        L[(sd,'lords')]+=len(lords); L[(sd,'lords joined to a fighter')]+=joined; L[(sd,'lords placed within 6in of a fighter')]+=near
        G[(sd,'armies with lords and fighters')]+=1
        if joined+near>=len(lords): G[(sd,'armies where every lord starts with the fighters')]+=1
for s in 'AB':
  v=W[s]; print(s,'fighters width (inches, outermost centres): armies',len(v),'median',round(st.median(v),1),'mean',round(st.mean(v),1),'quartiles',[round(q,1) for q in st.quantiles(v,n=4)])
for k in sorted(L): print(k,L[k])
for k in sorted(G): print(k,G[k])
print('deployment rows not matched to a unit',dict(unmatched))
print('unmatched names, top',UN.most_common(12))
