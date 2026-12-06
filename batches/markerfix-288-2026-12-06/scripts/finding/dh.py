import json, glob, re, os, collections, pickle
M='/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/mfmerge'; R=pickle.load(open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/R.pkl','rb'))
T=collections.defaultdict(collections.Counter); cases=[]
for r in range(1,97):
    A='Mine' if r<=48 else 'Opponent'
    for lg in glob.glob(f'{M}/r{r}/*/game-*.log.jsonl'):
        m=re.match(r'game-(L\d+)-(\d+)-(\d+)\.log\.jsonl',os.path.basename(lg)); kk=(r,m.group(1),m.group(3))
        side={}; name={}; job={}; newjob={}; lastch={}
        i=0
        for l in open(lg):
            if '"kind":"frame"' in l: continue
            d=json.loads(l); i+=1
            if d['kind']=='board':
                for u in d['units']: side[u['id']]=u['s']; name[u['id']]=u['n']
                continue
            if d['kind']!='action': continue
            t=d['type']; s=d.get('summary') or ''; a=d.get('actor_id')
            if t=='JobSplit' and d['phase']=='Strategy' and a:
                mm=re.search(r'\d+\. ([^|]*?) \[TAKEN\]: worth ([^ ]+) = ([^|]*)',s)
                if mm:
                    body=mm.group(3); ch=re.search(r'charges d[\d.]+ \[([^\]]*)\]',body); g=re.search(r'gain ([+-][\d.]+)',body); rk=re.search(r'risk ([\d.]+)',body)
                    job[a]=dict(i=i,turn=d['turn'],job=mm.group(1),worth=float(mm.group(2)),gain=float(g.group(1)) if g else 0,risk=float(rk.group(1)) if rk else 0,lst={int(x):int(dd) for x,dd in re.findall(r'#(\d+) \w+ \d+% d(\d+)%',ch.group(1))} if ch else {})
                    newjob[a]=None
            elif t=='OpponentRule' and a and s.startswith(('CHARGE NOW JOB','HUNT:','SET UP:','BLOCK:','KEEP AWAY')) and 'no charge' not in s[:40] and 'no hunt' not in s[:60]: newjob[a]=s.split(':')[0]
            elif t=='Charge' and 'declares' in s and a and d.get('target_id'):
                lastch[d['target_id']]=dict(by=a,turn=d['turn'],i=i,job=job.get(d['target_id']),nj=newjob.get(d['target_id']),own=False)
                lastch[a]=dict(by=d['target_id'],turn=d['turn'],i=i,job=job.get(a),nj=newjob.get(a),own=True)
        for uid,sd in side.items():
            x=R.get(kk,{}).get((sd,name[uid]))
            if not x: continue
            arm='A' if sd==A else 'B'; cls='dear' if x['Points']>=210 else 'cheap'
            T[(arm,cls)]['units']+=1
            v=x['VictoryPointsGivenUp']
            if not v: continue
            T[(arm,cls)]['gave up n']+=1; T[(arm,cls)]['gave up vp']+=v
            c=lastch.get(uid)
            if not c or not c['job']: k='no charge involved (shot, magic, panic, other)'
            elif c['own']: k='it charged'
            else:
                j=c['job']; hold=j['job'].startswith('hold or contest')
                if c['nj']: k='was charged after a new-turn job ('+('hold job first' if hold else 'other job')+')'
                elif hold:
                    listed=c['by'] in j['lst']
                    if j['worth']<0: k='HOLDING: charged, row saw risk above the gain'+(' (charger named)' if listed else ' (charger NOT named)')
                    elif listed: k='HOLDING: charged, charger named, gain priced above risk'
                    else: k='HOLDING: charged, charger NOT named in the row'
                    cases.append((arm,cls,kk,sd,name[uid],x['Points'],v,k,j['turn'],j['job'][:50],j['worth'],j['gain'],j['risk'],name.get(c['by']),j['lst'].get(c['by'])))
                else: k='was charged on another job (advance, close in, shoot)'
            T[(arm,cls)][k+' n']+=1; T[(arm,cls)][k+' vp']+=v
keys=sorted(set(k[:-2].rstrip() if k.endswith((' n','vp')) else k for t in T.values() for k in t))
ks=sorted(set(k.rsplit(' ',1)[0] for t in T.values() for k in t if k.endswith((' n',' vp'))))
for cls in ('dear','cheap'):
    print('\n',cls,'units: A',T[('A',cls)]['units'],'B',T[('B',cls)]['units'])
    for k in ks:
        a,b=T[('A',cls)],T[('B',cls)]
        print(f"  {k:75s} A {a[k+' n']:4d} units {a[k+' vp']:6d} VP | B {b[k+' n']:4d} units {b[k+' vp']:6d} VP | diff {(a[k+' vp']-b[k+' vp'])/288:+6.1f} a game")
pickle.dump(cases,open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/holdcases.pkl','wb'))
