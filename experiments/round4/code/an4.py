"""Frozen analysis for round 4 (written before any answer was graded). Sign-flip test on item means, two-sided."""
import json,os,numpy as np
G='../../round4/grading/'; K=json.load(open('key4.json')); C=['source','map','shuffled','selfmap']; I=sorted({v['id'] for v in K.values()})
g=[{},{}]
for i in(0,1):
    for p in(1,2,3,4): g[i].update(json.load(open(G+f'grades_{i+1}_part{p}.json')))
adj=json.load(open(G+'adjudication.json')) if os.path.exists(G+'adjudication.json') else {}
assert set(g[0])==set(g[1])==set(K); D=[a for a in K if g[0][a]['pass']!=g[1][a]['pass']]; miss=[a for a in D if a not in adj]
print('claude agree',round(1-len(D)/len(K),4),'disputed',len(D),'unresolved',len(miss)); json.dump(D,open('disputed.json','w'))
F={'claude':{a:bool(g[0][a]['pass'] if a not in D else adj.get(a,{}).get('pass',False)) for a in K}}; amb=[]
if os.path.exists(G+'neon4.json'):
    N=json.load(open(G+'neon4.json')); n={a:bool(v) for a,v in N['grades'].items()}; amb=N['ambiguous']; assert set(n)==set(K); F['neon']=n
    x=np.array([F['claude'][a] for a in K]); y=np.array([n[a] for a in K]); po=(x==y).mean(); pe=x.mean()*y.mean()+(1-x.mean())*(1-y.mean()); print('claude-neon agree',po,'kappa',(po-pe)/(1-pe),'C+N-',(x&~y).sum(),'C-N+',(~x&y).sum(),'ambiguous',amb)
P=[('map','source'),('map','shuffled'),('map','selfmap'),('shuffled','source'),('selfmap','source'),('selfmap','shuffled')]; out={}
def go(f,ids,t):
    rng=np.random.default_rng(0); T={}
    for a,v in K.items(): T.setdefault((v['id'],v['cond']),[]).append(float(f[a]))
    m={c:np.array([np.mean(T[i,c]) for i in ids]) for c in C}; print('\n'+t,len(ids),{c:round(100*float(m[c].mean()),1) for c in C}); r={}
    s=rng.choice(np.array([-1,1],np.int8),(100000,len(ids))).astype(np.float32); J=rng.integers(0,len(ids),(20000,len(ids)))
    for p,q in P:
        x=m[p]-m[q]; z=x[J].mean(1); pv=((np.abs(s@x.astype(np.float32)/len(x))>=abs(x.mean())-1e-6).sum()+1)/100001
        r[p+'-'+q]=(float(x.mean()),float(pv)); print(f'  {p}-{q}: {100*x.mean():+.1f} [{100*np.quantile(z,.025):+.1f},{100*np.quantile(z,.975):+.1f}] p={pv:.5f}')
    return r
rev={**json.load(open(G+'../review/A/step2_review.json')),**json.load(open(G+'../review/B/step2_review.json'))}
for t,f in F.items():
    out[t]=go(f,I,t)
    for z in('famous','obscure'): go(f,[i for i in I if rev[i]['fame']==z],f'{t} {z}')
    if amb and len(amb)<70: go(f,[i for i in I if i not in amb],t+' unambiguous')
ok=lambda t,k,th:out[t][k][0]>=th and out[t][k][1]<.05
for t in out: print(t,'PRIMARY',ok(t,'map-source',.1) and ok(t,'map-shuffled',.1),'SECONDARY',ok(t,'map-selfmap',1e-9))
if 'neon' in out: print('CONFIRMED',all(ok(t,k,.1) for t in('claude','neon') for k in('map-source','map-shuffled')))
