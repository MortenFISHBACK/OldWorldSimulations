"""Shots and magic claimed against what came, per side (A = shots-shared-by-points on), ended games only. usage: shotclaims.py <merge dir>
Rows: the PRICE PARTS row of each list move made (job list/other; the last row of a unit in a turn is the move made).
Claimed: side A = the shared shot price (shots_shared_vp); side B = 'shot dead alone' read off the risk as the build's script does (risk - whole-fight charges - lost charge).
Came: unsaved wounds from shots, spells, war machines and breath aimed at the unit (log lines naming it as target, not in a Combat phase)
move turn, read from the replay frames (a multi-wound model counts only when it is removed; joined characters not counted)."""
import json,glob,csv,sys,collections,bisect,re
SHOT={'Shooting','SpellEffect','WarMachineShot','BreathWeapon','ColumnOfFire'}
WN=re.compile(r'(\d+) wound(?:s|\(s\))')
RANK={'Strategy':1,'Movement':2,'Shooting':3,'Combat':4}
WF=re.compile(r'whole d[\d.]+ ~([\d.]+)'); LC=re.compile(r'lost-charge ([\d.]+)')
DBG="--dbg" in sys.argv; M=sys.argv[1]; T=collections.defaultdict(float); N=collections.Counter(); n=0
for r in range(1,97):
  new='Mine' if r<=48 else 'Opponent'; ended=set()
  for f in glob.glob(f'{M}/r{r}/*/games.csv'):
    for row in csv.DictReader(open(f)):
      if row['ended']=='yes': n+=1; ended.add(row['pair'])
  for f in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
    if not any(f'game-{p}-' in f for p in ended): continue
    acts=[]; frames=[]; pts={}
    for l in open(f):
      d=json.loads(l)
      if d.get('kind')=='action': acts.append(d)
      elif d.get('kind')=='frame': frames.append(d)
    ids=[a['id'] for a in acts]
    # player turns: the owner is the side of the latest Strategy/Movement thinking row (ThinkingTime, Candidates, JobSplit, PriceParts)
    seg=[]; cur=0; own=None
    for a in acts:
      if a.get('phase') in ('Strategy','Movement') and a.get('type') in ('ThinkingTime','Candidates','JobSplit','PriceParts') and a.get('side')!=own:
        if own is not None: cur+=1
        own=a.get('side')
      seg.append(cur)
    # model counts after each action index
    cnt={}; start={}; drops=[]  # (action index, unit, models lost)
    for fr in frames:
      i=bisect.bisect_right(ids,fr.get('after') or 0)-1 if fr.get('after') else None
      for u in fr.get('units') or []:
        k=len(u.get('m') or []) if u.get('on',1) else 0
        if u['id'] not in start: start[u['id']]=k
        if u['id'] in cnt and k<cnt[u['id']] and i is not None: drops.append((i,u['id'],cnt[u['id']]-k))
        cnt[u['id']]=k
    rows={}
    firstrow={}
    for q,a in enumerate(acts):
      if a.get('type')=='PriceParts': firstrow.setdefault((a['side'],a['turn']),q)
    nextrow={}
    for (sd_,t_),q in firstrow.items():
      later=[q2 for (s2,t2),q2 in firstrow.items() if s2==sd_ and t2>t_]
      nextrow[(sd_,t_)]=min(later) if later else len(acts)
    for i,a in enumerate(acts):
      if a.get('type')!='PriceParts': continue
      x=json.loads(a['summary'].split(': ',1)[1])
      if x.get('job') not in ('list','other'): continue
      rows[(a['turn'],a['side'],x['u'])]=(i,a['side'],x)
    for (t,s,u),(i,side,x) in rows.items():
      sd='A' if side==new else 'B'
      w=x['what'].get('risk',''); wf=WF.search(w); lc=LC.search(w)
      claim=(x.get('shots_shared_vp') or 0) if sd=='A' else max(0,-x['parts'].get('risk',0)-(float(wf.group(1)) if wf else 0)-(float(lc.group(1)) if lc else 0))
      # enemy's next player turn: from the first enemy-side action after i to the next own-side Strategy/Movement action after that
      ph={}
      nx=nextrow.get((side,t),len(acts))
      wnd=0
      for q in range(i+1,nx):
        a2=acts[q]
        if a2.get('target_id')==u and a2.get('type') in SHOT and a2.get('phase')!='Combat':
          mm=WN.search(a2.get('summary') or '')
          if mm: wnd+=int(mm.group(1))
      lost=min(wnd,start.get(u) or wnd)
      p=None
      came=0.0
      if lost and start.get(u): 
        # points from the row's unit: units.jsonl is per side; use 'stay'/'total' not points, so read points from the unit list below
        came=lost/start[u]
      if DBG and came: print("DBG",side,t,x["name"],"wounds",wnd,"start",start.get(u),"pts",x.get("_pts"),"claim",round(claim,1))
      T[(sd,'claimed')]+=claim; T[(sd,'came_share')]+=0; N[(sd,'rows')]+=1
      T[(sd,'came_frac')]+=came; 
      if claim>=0.5: N[(sd,'rows with a claim')]+=1
      if came>0: N[(sd,'rows that lost models')]+=1
      key=(f,u); T[(sd,'pending')]+=0
      dv=re.search(r'destroyed [\d.]+ x ([\d.]+)',w); x['_pts']=float(dv.group(1)) if dv else 0
      rows[(t,s,u)]=(i,side,x,claim,came)
    # unit points without characters: units.jsonl beside the log holds the round's three games; pick the game whose model counts match
    G=collections.defaultdict(list)
    try:
      for l in open(f.rsplit('/',1)[0]+'/units.jsonl'):
        z=json.loads(l)
        if not z.get('isCharacter'): G[z.get('game')].append(z)
    except FileNotFoundError: pass
    sc=collections.Counter(start.values())
    def score(g): c=collections.Counter(z.get('models') for z in g); return sum((c & sc).values())
    UG=max(G.values(),key=score,default=[])
    def unitpts(side,name,models):
      c=[z for z in UG if z.get('side')==side and z.get('models')==models and z.get('unit','')[:3].lower()==name[:3].lower()]
      return c[0]['points'] if c else None
    for (t,s,u),v in rows.items():
      i,side,x,claim,came=v; sd='A' if side==new else 'B'
      pp=unitpts(side,x['name'],start.get(x['u'])) or 0
      T[(sd,'came')]+=came*pp
      if not pp and came: N[(sd,'came without points')]+=1
print('games (ended)',n)
for s in 'AB':
  print(s,'list-move rows',N[(s,'rows')],'| with a shot claim (0.5+)',N[(s,'rows with a claim')],'| lost models outside fights',N[(s,'rows that lost models')],
        '| claimed %.0f VP a game, came %.0f VP a game'%(T[(s,'claimed')]/n,T[(s,'came')]/n), '| came without points',N[(s,'came without points')])
