# short_moves.py <merge>...: the new opponent's moves that end short of their spot (MOVE SHORT WHY rows, by cause), and StopsShort rows, a game.
import glob,json,re,sys,collections
OUT={(25,'L0210'),(73,'L0210'),(45,'L1819'),(93,'L1819')}
for M in sys.argv[1:]:
    c=collections.Counter(); st=collections.Counter(); n=0
    for f in glob.glob(f'{M}/r*/*/game-*.log.jsonl'):
        r=int(re.search(r'/r(\d+)/',f).group(1)); pair=f.split('game-')[1].split('-')[0]
        if (r,pair) in OUT: continue
        n+=1; new='Mine' if r<=48 else 'Opponent'
        for l in open(f):
            if 'MOVE SHORT WHY' not in l and '"StopsShort"' not in l: continue
            j=json.loads(l); s=j.get('summary') or ''; who='new' if j['side']==new else 'old'
            if j['type']=='StopsShort': st[who]+=1
            elif s.startswith('MOVE SHORT WHY'):
                m=re.search(r'short with move to spare: ([^(;]+)|short: ([^(;]+)|(stops it [^;]*)',s); k=re.sub(r'[\d.]+"','N"',(m.group(1) or m.group(2) or m.group(3)) if m else s[30:90]).strip()[:70]
                c[(who,k)]+=1
    print(f'{M}: {n} games | MOVE SHORT WHY rows: new {sum(v for (w,_),v in c.items() if w=="new")} ({sum(v for (w,_),v in c.items() if w=="new")/n:.1f} a game), old {sum(v for (w,_),v in c.items() if w=="old")} | StopsShort rows new {st["new"]} old {st["old"]}')
    for (w,k),v in c.most_common(8):
        if w=='new': print(f'   {v:5}  {k}')
