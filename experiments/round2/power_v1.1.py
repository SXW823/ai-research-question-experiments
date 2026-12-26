"""R2/R1 power simulation. Logistic item model:
 logit p(item,cond)=mu_cond + a_item(difficulty, sd=S) + b_item,cond (item-specific response to that prompt, sd=G)
 3 generations per cell are Bernoulli draws sharing p (within-item correlation); 'correct' is shared by both contrasts (contrast correlation)
 scorer flips pass/fail with prob err. Test: paired sign-flip on item means, two-sided p<.05 in BOTH contrasts AND both observed gaps >=15pp.
"""
import numpy as np
g=np.random.default_rng(1); f=lambda x:1/(1+np.exp(-x)); Z=g.normal(size=60000)
def mu(t,sd):
    lo,hi=-12,12
    for _ in range(45):
        m=(lo+hi)/2
        if f(m+sd*Z).mean()<t: lo=m
        else: hi=m
    return lo
SG={n:g.choice([-1.,1.],(1000,n)) for n in(12,24,40)}
def cell(base,gc,gi,N,T,S,G,err):
    # base,gc,gi are TRUE pass rates; scorer error is applied on top
    s=np.hypot(S,G); a=S*g.normal(size=(T,N)); o=[]
    for t in(base,base+gi,base+gc):
        p=f(mu(t,s)+a+G*g.normal(size=(T,N))); p=p*(1-err)+(1-p)*err; o.append(g.binomial(3,p)/3)
    return o
def r2(base,gc,gi=0,N=40,T=1500,S=1.5,G=.7,err=.05):
    n,i,c=cell(base,gc,gi,N,T,S,G,err); D=[c-n,c-i]; M=[d.mean(1) for d in D]
    P=[(np.abs(d@SG[N].T/N)>=np.abs(m)[:,None]-1e-12).mean(1) for d,m in zip(D,M)]
    H=[m+2.02*d.std(1,ddof=1)/np.sqrt(N) for d,m in zip(D,M)]
    ps=np.all([(p<.05)&(m>=.15-1e-9) for p,m in zip(P,M)],0); ex=(~ps)&np.any([h<.15 for h in H],0)
    return ps.mean(),ex.mean(),(~ps&~ex).mean()
if __name__=='__main__':
    print('baseline scenario base=.40 S=1.5 G=.7 scorer err 5%: true gain -> pass / rules out 15pp / inconclusive')
    for q in(0,.05,.10,.15,.20,.25,.30): print(q,np.round(r2(.4,q),2))
    print('sensitivity, true gain .20/.25/.30 pass prob')
    for name,k in {'base .2':dict(base=.2),'base .6':dict(base=.6),'difficulty sd .8':dict(S=.8),'difficulty sd 2.5':dict(S=2.5),'item response sd 0':dict(G=0),'item response sd 1.5':dict(G=1.5),'scorer err 0':dict(err=0),'scorer err 10%':dict(err=.1),'irrelevant hurts 10pp':dict(gi=-.1),'irrelevant helps 5pp':dict(gi=.05)}.items():
        b=k.pop('base',.4); print(name,[round(float(r2(b,q,**k)[0]),2) for q in(.2,.25,.3)])
    print('R1: chance that the best family shows min(gap vs none, gap vs irrelevant)>=15pp on dev')
    for nm,F,N in(('3 families x 8',3,8),('2 families x 12',2,12)):
        for q in(0,.10,.25):
            m=[]
            for _ in range(F): n,i,c=cell(.4,q,0,N,4000,1.5,.7,.05); m.append(np.minimum((c-n).mean(1),(c-i).mean(1)))
            b=np.max(m,0); print(nm,'true',q,'enter R2 one model',round((b>=.15).mean(),2),'either of two models(null-indep)',round(1-(1-(b>=.15).mean())**2,2),'mean observed when entering',round(b[b>=.15].mean(),2))
