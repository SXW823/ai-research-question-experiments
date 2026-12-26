"""python neonan.py neon_all.json : agreement with Claude's final grades and the main tests recomputed from Neon alone"""
import json,sys,numpy as np
N=json.load(open(sys.argv[1])); K=json.load(open('key_neon.json')); per=json.load(open('per_item.json')); rng=np.random.default_rng(0)
G={}; 
for i,d in N.items():
    for a,v in d['grades'].items(): assert K[a]['id']==i; G[i,K[a]['cond'],K[a]['k']]=v['pass']
ids=[i for i in per if i in N]; C=['none','wrong','list','source','map']; print(len(ids),'items',len(G),'answers')
cl={(i,c,k):per[i][c][k] for i in ids for c in C for k in range(3)}
a=np.array([cl[x] for x in G]); b=np.array([G[x] for x in G]); po=(a==b).mean(); pe=a.mean()*b.mean()+(1-a.mean())*(1-b.mean()); print('agreement',po,'kappa',(po-pe)/(1-pe))
for c in C:
    s=[x for x in G if x[1]==c]; print(c,'claude',round(100*np.mean([cl[x] for x in s]),1),'neon',round(100*np.mean([G[x] for x in s]),1),'agree',round(100*np.mean([cl[x]==G[x] for x in s]),1),'C+N-',sum(cl[x] and not G[x] for x in s),'C-N+',sum(G[x] and not cl[x] for x in s))
def st(F,I,p,q,t):
    x=np.array([np.mean([F[i,p,k] for k in range(3)])-np.mean([F[i,q,k] for k in range(3)]) for i in I]); z=x[rng.integers(0,len(x),(20000,len(x)))].mean(1); s=rng.choice([-1,1],(100000,len(x))); pv=((np.abs((s*x).mean(1))>=abs(x.mean())-1e-12).sum()+1)/100001
    print(f'{t} n={len(I)} {p}-{q}: {100*x.mean():+.1f} [{100*np.quantile(z,.025):+.1f},{100*np.quantile(z,.975):+.1f}] p={pv:.4f}')
am=[i for i in ids if N[i].get('ambiguous')]; print('ambiguous',len(am)); ok=[i for i in ids if i not in am]
both={x:cl[x] and G[x] for x in G}
for F,t in((G,'neon'),(both,'both pass'),(cl,'claude')):
    for I,u in((ids,'all'),(ok,'unambiguous')):
        if len(I)>5:
            for p,q in(('source','none'),('source','wrong'),('list','none'),('map','source')): st(F,I,p,q,t+'/'+u)
for i in am: print(i,N[i].get('ambiguity'))
