import numpy as np
g=np.random.default_rng(0); f=lambda x:1/(1+np.exp(-x))
def shift(base,gain,sd=1.5,sg=1.0):
    z=g.normal(0,1,40000); e=g.normal(0,1,40000)
    def solve(t,fn):
        lo,hi=-8,8
        for _ in range(40):
            m=(lo+hi)/2
            if fn(m)<t: lo=m
            else: hi=m
        return lo
    b=solve(base,lambda m:f(m+sd*z).mean()); d=solve(base+gain,lambda m:f(b+m+sd*z+sg*e).mean()) if gain else None
    return b,d
for N in (30,40,60):
  sg=g.choice([-1,1],(1000,N))
  for gain in (0,.15,.20,.25,.30):
    b,d=shift(.4,gain); P=S=0; T=300
    for _ in range(T):
        a=b+1.5*g.normal(size=N); q=lambda x:g.binomial(3,f(x))/3
        n,i,c=q(a),q(a),q(a+(d+g.normal(size=N) if gain else 0)); ok=True; line=True
        for r in(n,i):
            u=c-r; o=u.mean(); line&=o>=.15-1e-9; ok&=(o>0 and (np.abs((sg*u).mean(1))>=o-1e-12).mean()<.05)
        P+=line and ok; S+=ok
    print(N,'true gain',gain,'line+sig both',round(P/T,2),'sig only',round(S/T,2))
