# Still-tied batch: HUNT STILL TIED rows (CHANGED / SAME). Extra counts for the new-turn 288s (step 1 and step 2, 2026-12-02). Step 2 adds HIS ANSWER (CHANGED) and MARKER LEFT rows. Step 3: HUNT rows (a hunt made), came off = the hunter declares a charge on that target in its next own turn; charged other = it charged someone else then; baggage = a HUNT whose line or target names the baggage; HUNT STRUCK FIRST rows. Usage: python3 -I extra.py <merge dir with r1..r96> [out.json]
# Per game and side (A = new turn, B = simple pricing):
#  charges declared, contacts (Charge action lines); charges declared by units of 300+ points (points from records.db GameRecordUnits);
#  CHARGE NOW JOB rows; "set up twice running without charging": a unit whose JOB SPLIT taken option is "close in to charge" in two
#  consecutive own turns and that declares no charge in either of them (counted once per unit per game);
#  big picks: any JobSplit line (job or move split, as the review's count-big-picks-288.py) taken worth above twice the unit's own points (as game-532-review big-figures.md).
import sys,glob,json,re,os,sqlite3,collections,csv
M=sys.argv[1]; res=[]
def pts_for(dirp):
    recs=collections.defaultdict(dict)
    for db in glob.glob(dirp+'/records.db')+glob.glob(dirp+'/parts/*/records.db'):
        try:
            c=sqlite3.connect(db)
            for gid,side,bn,un,p in c.execute('select GameRecordId,Side,BoardName,UnitName,Points from GameRecordUnits'):
                recs[(db,gid)][(side,bn or un)]=p
            c.close()
        except Exception as e: pass
    return recs
for r in range(1,97):
    A='Mine' if r<=48 else 'Opponent'
    for bd in glob.glob(f'{M}/r{r}/*/'):
        recs=pts_for(bd.rstrip('/'))
        for lg in glob.glob(bd+'game-*.log.jsonl'):
            g={'Mine':collections.Counter(),'Opponent':collections.Counter()}
            taken=collections.defaultdict(dict); charged=collections.defaultdict(set); chargedat=collections.defaultdict(set); hunts=[]; setups=[]; actors=set(); big=[]
            lines=[json.loads(l) for l in open(lg)]
            for d in lines:
                t=d.get('type'); s=d.get('summary',''); side=d.get('side')
                if side not in g: continue
                if t=='Charge':
                    if re.search(r'declares a charge against',s): g[side]['declared']+=1; charged[(side,d['actor'])].add(d['turn']); g[side]['_decl_actors_'+d['actor']]+=1; chargedat[(side,d['actor'],d['turn'])].add(d.get('target'))
                    if 'made contact' in s: g[side]['contact']+=1
                elif t=='OpponentRule' and s.startswith('CHARGE NOW JOB'): g[side]['charge_now_rows']+=1
                elif t=='OpponentRule' and s.startswith('HIS ANSWER'):
                    g[side]['his_answer_rows']+=1
                    if '| CHANGED' in s: g[side]['his_answer_changed']+=1
                elif t=='OpponentRule' and s.startswith('MARKER LEFT'): g[side]['marker_left_rows']+=1
                elif t=='OpponentRule' and s.startswith('HUNT STRUCK FIRST'): g[side]['hunt_struck_first_rows']+=1
                elif t=='OpponentRule' and s.startswith('FIGHT BY SCORING STEPS'):
                    g[side]['fight_steps_rows']+=1
                    if '| CHANGED' in s: g[side]['fight_steps_changed']+=1
                elif t=='OpponentRule' and s.startswith('HUNT STILL TIED'):
                    g[side]['still_tied_rows']+=1
                    if '| CHANGED' in s: g[side]['still_tied_changed']+=1
                    if '| SAME' in s: g[side]['still_tied_same']+=1
                elif t=='OpponentRule' and s.startswith('CHARGER NEXT TURN'):
                    g[side]['charger_next_rows']+=1
                    if '| CHANGED' in s: g[side]['charger_next_changed']+=1
                elif t=='OpponentRule' and s.startswith('SET UP:'):
                    g[side]['setup_rows']+=1; setups.append((side,d['actor'],d.get('target'),d['turn']))
                elif t=='OpponentRule' and s.startswith('HUNT:'):
                    g[side]['hunts']+=1
                    if 'baggage' in (s+' '+str(d.get('target'))).lower(): g[side]['hunts_baggage']+=1
                    hunts.append((side,d['actor'],d.get('target'),d['turn']))
                elif t=='JobSplit':
                    i=s.find('[TAKEN]')
                    if i<0: continue
                    seg=s[s.rfind(' | ',0,i)+3:i]
                    if s.startswith('JOB SPLIT'): taken[(side,d['actor'])][d['turn']]=seg
                    mm=re.search(r'\[TAKEN\]: worth ([+-][\d.]+)',s)
                    if mm: big.append((side,d['actor'],float(mm.group(1))))
                    actors.add((0 if side=='Mine' else 1,d['actor']))
            best=max(recs,key=lambda k:len(actors & set(recs[k]))) if recs else None
            P=recs[best] if best else {}
            for side in g:
                sd=0 if side=='Mine' else 1
                for k in [k for k in g[side] if k.startswith('_decl_actors_')]:
                    u=k[len('_decl_actors_'):]; p=P.get((sd,u))
                    if p is not None and p>=300: g[side]['declared_300plus']+=g[side][k]
                    if p is None: g[side]['declared_unknown_pts']+=g[side][k]
                    del g[side][k]
            for (side,u),tt in taken.items():
                turns=sorted(tt)
                for a,b in zip(turns,turns[1:]):
                    if b==a+1 and 'close in to charge' in tt[a] and 'close in to charge' in tt[b] and not (charged[(side,u)] & {a,b}):
                        g[side]['setup_twice_no_charge']+=1; break
            for side,u,tg,tu in setups:
                if chargedat[(side,u,tu+1)]:
                    g[side]['setup_charged_next']+=1
                    if tg in chargedat[(side,u,tu+1)]: g[side]['setup_charged_that_target']+=1
            for side,u,tg,tu in hunts:
                if tg in chargedat[(side,u,tu+1)]: g[side]['hunts_came_off']+=1
                elif chargedat[(side,u,tu+1)]: g[side]['hunts_charged_other']+=1
            for side,u,w in big:
                p=P.get((0 if side=='Mine' else 1,u))
                if p and w>2*p: g[side]['big_picks']+=1
            for side in g:
                res.append(dict(round=r,game=os.path.basename(lg),seat=side,arm='A' if side==A else 'B',**g[side]))
if len(sys.argv)>2: json.dump(res,open(sys.argv[2],'w'))
keys=['declared','contact','declared_300plus','declared_unknown_pts','charge_now_rows','his_answer_rows','his_answer_changed','marker_left_rows','hunts','hunts_came_off','hunts_charged_other','hunts_baggage','hunt_struck_first_rows','fight_steps_rows','fight_steps_changed','charger_next_rows','charger_next_changed','still_tied_rows','still_tied_changed','still_tied_same','setup_rows','setup_charged_next','setup_charged_that_target','setup_twice_no_charge','big_picks']
games=len(res)//2
print('games',games)
for arm in 'AB':
    rows=[x for x in res if x['arm']==arm]
    print(arm,{k:(sum(x.get(k,0) for x in rows), round(sum(x.get(k,0) for x in rows)/max(1,len(rows)),2)) for k in keys})
