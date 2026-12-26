"""python analyze.py BANK NAME [conds]"""
import json,sys,os,itertools
import numpy as np
bank,name=sys.argv[1:3]; d=f'../../round2/grading/{name}/'; key=json.load(open(f'./key_{name}.json'))
g1,g2=[json.load(open(d+f'grades_{i}.json')) for i in (1,2)]
adj=json.load(open(d+'adjudication.json')) if os.path.exists(d+'adjudication.json') else {}
assert set(g1)==set(g2)==set(key),(len(g1),len(g2),len(key))
dis=[a for a in key if g1[a]['pass']!=g2[a]['pass']]; print('disagree',len(dis),'agreement',1-len(dis)/len(key),'unresolved',len([a for a in dis if a not in adj]))
fin={a:(g1[a]['pass'] if a not in dis else adj.get(a,{}).get('pass')) for a in key}
I=json.load(open(bank)); C=sorted({v['cond'] for v in key.values()})
T={}
for a,v in key.items(): T.setdefault((v['id'],v['cond']),[]).append(np.nan if fin[a] is None else float(fin[a]))
rng=np.random.default_rng(0)
def st(x):
    x=np.array(x); b=x[rng.integers(0,len(x),(20000,len(x)))].mean(1); s=rng.choice([-1,1],(100000,len(x)))
    p=((s*x).mean(1)>=x.mean()-1e-12).mean(); return f'{100*x.mean():+.1f} [{100*np.quantile(b,.025):+.1f},{100*np.quantile(b,.975):+.1f}] p1={p:.4f} p2={min(1,(np.abs((s*x).mean(1))>=abs(x.mean())-1e-12).mean()):.4f}'
for f in sorted({o['fam'] for o in I}):
    ids=[o['id'] for o in I if o['fam']==f]; m={c:np.array([np.nanmean(T[i,c]) for i in ids]) for c in C}
    print('\n',f,{c:round(100*m[c].mean(),1) for c in C})
    for g in (g1,g2): print('  one grader',{c:round(100*np.mean([g[a]['pass'] for a,v in key.items() if v['cond']==c and v['id'] in ids]),1) for c in C},'mech',{c:round(100*np.mean([g[a]['mech'] for a,v in key.items() if v['cond']==c and v['id'] in ids]),1) for c in C})
    for c in C:
        if c!='source' and 'source' in C: print('  source -',c,st(m['source']-m[c]))
    for i in ids: print('  ',i,{c:[int(x) if x==x else '?' for x in T[i,c]] for c in C})
for g in (g1,g2): print('guess hit',np.mean([g[a]['guess']==v['cond'] for a,v in key.items()]))
if dis and not all(a in adj for a in dis): open(d+'disagreements.txt','w').write('\n'.join(dis))
