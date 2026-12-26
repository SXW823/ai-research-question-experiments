import json,numpy as np
d='../../round2/grading/R2/';k=json.load(open('key_R2.json'));g=[json.load(open(d+f'grades_{i}.json')) for i in(1,2)];adj=json.load(open(d+'adjudication.json'))
rng=np.random.default_rng(0)
def run(name,f,drop=()):
    T={}
    for a,v in k.items():
        if v['id'] not in drop: T.setdefault((v['id'],v['cond']),[]).append(float(f(a)))
    ids=sorted({i for i,_ in T}); m={c:np.array([np.mean(T[i,c]) for i in ids]) for c in('none','wrong','source')}; o=f'{name:22s} n={len(ids)} '+' '.join(f'{c} {100*m[c].mean():.1f}' for c in m)
    for c in('none','wrong'):
        x=m['source']-m[c]; b=x[rng.integers(0,len(x),(20000,len(x)))].mean(1); s=rng.choice([-1,1],(100000,len(x))); p=((np.abs((s*x).mean(1))>=abs(x.mean())-1e-12).sum()+1)/100001
        o+=f' | -{c} {100*x.mean():+.1f} [{100*np.quantile(b,.025):+.1f},{100*np.quantile(b,.975):+.1f}] p={p:.5f}'
    print(o)
fin=lambda a:g[0][a]['pass'] if g[0][a]['pass']==g[1][a]['pass'] else adj[a]['pass']
run('main',fin); run('both pass',lambda a:g[0][a]['pass'] and g[1][a]['pass']); run('any pass',lambda a:g[0][a]['pass'] or g[1][a]['pass'])
run('drop near-copy 5',fin,('T02','T05','T15','T16','T25')); run('grader1',lambda a:g[0][a]['pass']); run('grader2',lambda a:g[1][a]['pass'])
for c in('none','wrong','source'):
    A=[a for a in k if k[a]['cond']==c]; M=[a for a in A if g[0][a]['mech'] and g[1][a]['mech']]
    print(c,'mech both',len(M),'pass|mech',sum(fin(a) for a in M),'roles ok|mech',sum(bool(g[0][a]['roles']) and bool(g[1][a]['roles']) for a in M),'guess',{x:sum(g[0][a]['guess']==x for a in A) for x in('none','wrong','source')},{x:sum(g[1][a]['guess']==x for a in A) for x in('none','wrong','source')})
json.dump({a:bool(fin(a)) for a in k},open('final_R2.json','w'))
