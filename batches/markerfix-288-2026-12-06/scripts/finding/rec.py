import glob, re, os, sqlite3, pickle
M='/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/mfmerge'; R={}
for r in range(1,97):
    for db in glob.glob(f'{M}/r{r}/*/parts/*/records.db'):
        pair,seed=os.path.basename(os.path.dirname(db)).split('-')
        c=sqlite3.connect(db); c.row_factory=sqlite3.Row
        R[(r,pair,seed)]={('Mine' if x['Side']==0 else 'Opponent', x['BoardName'] or x['UnitName']):dict(x) for x in c.execute('select * from GameRecordUnits')}
pickle.dump(R,open('/tmp/claude-0/-home-user/59b8073f-5f5a-5413-82fe-f9f938b34d88/scratchpad/fscr/out/R.pkl','wb'))
