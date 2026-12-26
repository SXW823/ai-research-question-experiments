import numpy as np
acc=lambda z:float(np.mean([max(o,key=o.get)=='C' for o in z]))
pc=lambda z:float(np.mean([np.exp(o['C']-np.logaddexp.reduce(list(o.values()))) for o in z]))
mar=lambda z:float(np.mean([o['C']-np.logaddexp.reduce([v for k,v in o.items() if k!='C']) for o in z]))
def paired(a,b,B=20000,seed=0):
    "item-level sign-flip test (two-sided) and bootstrap CI for mean(a-b)"
    d=np.asarray(a,float)-np.asarray(b,float); g=np.random.default_rng(seed); n=len(d); o=d.mean()
    s=(g.choice([-1,1],(B,n))*d).mean(1); p=(1+np.sum(np.abs(s)>=abs(o)-1e-12))/(B+1)
    bo=d[g.integers(0,n,(B,n))].mean(1); return dict(diff=float(o),ci=[float(x) for x in np.percentile(bo,[2.5,97.5])],p=float(p),n=n)
def verdict(none,cor,perm,rnd,oth):
    r={'none':paired(cor,none),'perm':paired(cor,perm),'rand':paired(cor,rnd),'other':paired(cor,oth)}
    ok=np.asarray(none)>.5; loss=float(np.mean((np.asarray(none)-np.asarray(cor))[ok])) if ok.any() else 0.
    r['loss_on_correct']=loss; r['pass']=bool(r['none']['diff']>=.10 and r['none']['ci'][0]>0 and all(r[k]['diff']>0 and r[k]['p']<.05 for k in('perm','rand','other')) and loss<=.05); return r
if __name__=='__main__':
    g=np.random.default_rng(3); f=lambda x:1/(1+np.exp(-x))
    def sim(gain):
        a=g.normal(.4,1.2,64); q=lambda s:g.binomial(4,f(a*1.0+s))/4
        ctl=lambda k:np.mean([q(0) for _ in range(k)],0); return verdict(q(0),q(gain),ctl(5),ctl(3),ctl(5))['pass']
    print('synthetic pass rate: null',np.mean([sim(0) for _ in range(60)]),'strong effect',np.mean([sim(2.0) for _ in range(60)]))
