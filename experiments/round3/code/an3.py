import json,sys,itertools,numpy as np
G='../../round3/grading/'; K=json.load(open('key3.json')); g=[json.load(open(G+f'grades_{i}.json')) for i in(1,2)]
import os; adj=json.load(open(G+'adjudication.json')) if os.path.exists(G+'adjudication.json') else {}
assert set(g[0])==set(g[1])==set(K); D=[a for a in K if g[0][a]['pass']!=g[1][a]['pass']]; print('claude agree',1-len(D)/600,len(D),'unresolved',len([a for a in D if a not in adj]))
F={'claude':{a:(g[0][a]['pass'] if a not in D else adj.get(a,{}).get('pass',False)) for a in K}}
amb=[]
if os.path.exists('neon3.txt'):
    n={}
    for l in open('neon3.txt'):
        i,am,s,b=l.split(); ids=sorted(a for a in K if K[a]['id']==i); assert ids[0]==f'Q{int(s):03d}' and len(b)==15; n.update({a:c=='1' for a,c in zip(ids,b)}); amb+=[i]*(am=='1')
    F['neon']=n; F['both']={a:F['claude'][a] and n[a] for a in K}; x=np.array([F['claude'][a] for a in K]);y=np.array([n[a] for a in K]); po=(x==y).mean(); pe=x.mean()*y.mean()+(1-x.mean())*(1-y.mean()); print('claude-neon agree',po,'kappa',(po-pe)/(1-pe),'C+N-',(x&~y).sum(),'C-N+',(~x&y).sum(),'ambiguous',amb)
C=['source','map','maponly','selfmap','selfsum']; I=sorted({v['id'] for v in K.values()}); rng=np.random.default_rng(0)
P=[('map','source'),('maponly','source'),('maponly','map'),('selfmap','source'),('selfmap','selfsum'),('selfsum','source')]
def go(f,ids,t):
    T={}
    for a,v in K.items(): T.setdefault((v['id'],v['cond']),[]).append(float(f[a]))
    m={c:np.array([np.mean(T[i,c]) for i in ids]) for c in C}; print('\n',t,len(ids),{c:round(100*m[c].mean(),1) for c in C})
    for p,q in P:
        x=m[p]-m[q]; z=x[rng.integers(0,len(x),(20000,len(x)))].mean(1); s=rng.choice([-1,1],(100000,len(x))); pv=((np.abs((s*x).mean(1))>=abs(x.mean())-1e-12).sum()+1)/100001
        print(f'  {p}-{q}: {100*x.mean():+.1f} [{100*np.quantile(z,.025):+.1f},{100*np.quantile(z,.975):+.1f}] p={pv:.4f}')
    return T
for n_,f in F.items():
    T=go(f,I,n_)
    if amb: go(f,[i for i in I if i not in amb],n_+' unambiguous')
if 'neon' in F:
    for i in I: print(i,*[f"{sum(F['claude'][a] for a in K if K[a]['id']==i and K[a]['cond']==c)}/{sum(F['neon'][a] for a in K if K[a]['id']==i and K[a]['cond']==c)}" for c in C])
