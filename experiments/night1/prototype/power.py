import numpy as np
# paired item-level sign-flip test, 64 items, each item = mean over 4 option orders
r=np.random.default_rng(0); N=64; S=400; B=1000
sg=r.choice([-1,1],(B,N))
for sd in (1.0,2.0):
  for gain in (0,.10,.15,.20):
    z=r.normal(0,sd,200000); f=lambda x:1/(1+np.exp(-x))
    lo,hi=0,8
    for _ in range(40):
        m=(lo+hi)/2
        if f(z*1.0+m+r.normal(0,1,z.size)).mean()-.5<gain: lo=m
        else: hi=m
    p10=0;sig=0;both=0
    for _ in range(S):
        a=r.normal(0,sd,N); d=lo+r.normal(0,1,N) if gain else r.normal(0,1,N)
        x=r.binomial(4,f(a))/4; y=r.binomial(4,f(a+d))/4; q=y-x; o=q.mean()
        pv=(np.abs((sg*q).mean(1))>=abs(o)-1e-12).mean(); s=pv<.05 and o>0
        sig+=s; p10+=o>=.10; both+=s and o>=.10
    print(f"itemSD={sd} true+{gain:.2f}: P(sig)={sig/S:.2f} P(obs>=10pp)={p10/S:.2f} both={both/S:.2f}")
