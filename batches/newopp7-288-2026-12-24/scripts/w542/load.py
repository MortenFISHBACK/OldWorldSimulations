import json,glob,csv,os,re,collections
def rounds():
    for d in sorted(glob.glob(os.environ.get('MERGE','/home/user/n4merge')+'/r*/*')):
        m=re.search(r'n[34567]-(mine|opp)-\w+-r(\d+)$',d)
        yield d,m.group(1),int(m.group(2))
def games():
    for d,who,r in rounds():
        new='Mine' if who=='mine' else 'Opponent'
        for g in csv.DictReader(open(d+'/games.csv')):
            g['new']=new; g['dir']=d; g['rnd']=r
            yield g
def nb(g,field,side_new=True):
    s=g['new'] if side_new else ('Opponent' if g['new']=='Mine' else 'Mine')
    return float(g[field+'_'+s.lower()] or 0)
