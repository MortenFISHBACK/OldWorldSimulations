import pickle,collections,re,statistics as st
G=pickle.load(open('big.pkl','rb')); N=len(G)
C=collections.Counter(); ex=collections.defaultdict(list)
neg=[];pos_declined=[]
for g in G:
    pts=g['pts']
    for turn,s in g['cand']:
        C['rows']+=1
        opts=s.split(' | ')[1:]
        taken=[o for o in opts if '[TAKEN]' in o]
        tk=taken[0] if taken else ''
        ch=[o for o in opts if re.match(r'\d+\. [+-][\d.]+ VP: charge',o)]
        if not ch: C['rows with no charge option']+=1; continue
        C['rows with a charge option']+=1
        if 'charge #' in tk and 'no charge' not in tk: C['charge taken']+=1
        else:
            C['no charge taken']+=1
            vals=[]
            for o in ch:
                m=re.match(r'\d+\. ([+-][\d.]+) VP: charge #(\d+)',o)
                v=float(m.group(1)); tid=int(m.group(2)); tp=pts.get(tid,0)
                if 'not read' in o: C['declined option: not read']+=1; C['declined not read target pts']+=tp; continue
                vals.append(v)
                if v>0: C['declined option priced above 0 (lost to its best move)']+=1; C['declined >0 target pts']+=tp; pos_declined.append(v)
                else:
                    C['declined option priced 0 or below']+=1; C['declined <=0 target pts']+=tp; neg.append(v)
                    m2=re.search(r'wins (-?[\d.]+), loses (-?[\d.]+)',o)
                    if m2:
                        w,l=float(m2.group(1)),float(m2.group(2))
                        if w<0: C['declined with NEGATIVE wins figure']+=1
                        if len(ex['neg'])<6 and tp>300: ex['neg'].append(o[:200])
            if vals and max(vals)<=0: C['rows: every read charge priced <=0']+=1
        m=re.search(r'no charge: its best move \(([-\d.]+) VP\)',s)
        if m: C['rows where no-charge carries a best move price']+=1; C['...and that price is not 0']+= (float(m.group(1))!=0)
for k,v in sorted(C.items()): print('%-60s %7d %7.2f'%(k,v,v/N))
print('declined<=0 median',st.median(neg),'quartiles',st.quantiles(neg,n=4))
for e in ex['neg']: print(e)
# claims
A=B=0;n=0;negw=0;negl=0
for g in G:
    for (t,cn,tn,w,l) in g['claims']:
        n+=1;A+=w;B+=l; negw+=w<0; negl+=l<0
print('claims',n,n/N,'wins/game',A/N,'loses/game',B/N,'neg wins',negw,'neg loses',negl)
